#!/usr/bin/env python3
"""Static anti-AI-slop auditor for writing, design-system CSS/JSX, web UI, and mobile code."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

BANNED_WORDS = (
    "delve",
    "delves",
    "delving",
    "tapestry",
    "testament",
    "vibrant",
    "pivotal",
    "crucial",
    "intricate",
    "intricacies",
    "meticulous",
    "meticulously",
    "bolster",
    "bolstered",
    "garner",
    "garnered",
    "underscore",
    "underscores",
    "interplay",
    "multifaceted",
    "foster",
    "fostering",
    "leverage",
    "utilize",
    "commence",
    "facilitate",
    "encompass",
    "encompassing",
    "paramount",
    "groundbreaking",
    "cutting-edge",
    "game-changing",
    "game-changer",
    "transformative",
    "revolutionise",
    "revolutionize",
    "revolutionary",
    "seamless",
    "seamlessly",
    "endeavour",
    "endeavor",
    "aforementioned",
    "harnessing",
    "spearheading",
    "showcasing",
    "highlighting",
    "emphasizing",
    "enhancing",
    "unprecedented",
    "remarkable",
    "stunning",
    "profound",
    "synergy",
    "synergies",
    "pain points",
    "thought leader",
    "thought leadership",
    "it goes without saying",
    "rest assured",
)

BANNED_PHRASES = (
    r"in today['’]s \w+ \w+",
    r"it['’]s worth noting that",
    r"it['’]s important to note that",
    r"let['’]s dive in",
    r"let['’]s dive deeper",
    r"let['’]s delve into",
    r"at its core",
    r"in the realm of",
    r"when it comes to",
    r"not just .+?,\s*but\b",
    r"it['’]s not just about .+?—\s*it['’]s about",
    r"this is where .+? comes in",
    r"at the end of the day",
    r"the bottom line is",
    r"here['’]s the (thing|deal)",
    r"without further ado",
    r"in a nutshell",
    r"take it to the next level",
    r"unlock the power of",
    r"unlock your potential",
    r"next generation",
    r"elevate your",
    r"streamline your",
    r"supercharge your",
    r"bridge the gap",
    r"move the needle",
    r"in conclusion",
    r"all (registry )?systems normal",
    r"phase 1 registry",
    r"future (dart )?cli",
    r"drag frame",
)

BANNED_OPENERS = (
    r"(?m)^(?:certainly|absolutely|sure|moreover|furthermore|additionally|interestingly|notably|importantly|indeed|overall),",
    r"(?m)^(?:great question!|that['’]s a great point!|i['’]d be happy to|as an ai\b|as a language model\b)",
)

PROSE_EXTS = {".md", ".txt", ".mdx"}
WEB_EXTS = {".tsx", ".jsx", ".ts", ".js", ".css", ".html"}
MOBILE_EXTS = {".dart", ".swift", ".kt", ".kts"}
IGNORE_DIRS = {".git", "node_modules", ".next", "out", "dist", "build", ".dart_tool", "references"}


def _strip_code_noise(path: Path, text: str) -> str:
    cleaned = text
    if path.suffix in PROSE_EXTS:
        cleaned = re.sub(r"```.*?```", "", cleaned, flags=re.S)
        cleaned = re.sub(r"`[^`\n]+`", "", cleaned)
    elif path.suffix in {".tsx", ".jsx", ".ts", ".js"}:
        cleaned = re.sub(r"/\*.*?\*/", "", cleaned, flags=re.S)
        cleaned = re.sub(r"//.*$", "", cleaned, flags=re.M)
    return cleaned


def detect_parataxis(prose_text: str) -> bool:
    """Detect 3+ consecutive short declarative sentences (2-6 words each) in plain prose paragraphs."""
    for para in re.split(r"\n\s*\n", prose_text):
        stripped = para.strip()
        if not stripped or stripped.startswith(("#", "-", "*", ">", "|")) or re.match(r"^\d+\.", stripped):
            continue
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", stripped) if s.strip()]
        streak = 0
        for sent in sentences:
            if sent.endswith("?") or "," in sent or ";" in sent or ":" in sent:
                streak = 0
                continue
            words = re.findall(r"\b[\w'-]+\b", sent)
            if 2 <= len(words) <= 6:
                streak += 1
                if streak >= 3:
                    return True
            else:
                streak = 0
    return False


def scan_prose(path: Path, text: str) -> list[str]:
    findings: list[str] = []
    prose_text = _strip_code_noise(path, text)
    lower = prose_text.lower()
    words = re.findall(r"\b[\w'-]+\b", prose_text)
    word_count = max(1, len(words))

    for word in BANNED_WORDS:
        pattern = r"\b" + re.escape(word) + r"\b"
        matches = re.findall(pattern, lower)
        if matches:
            findings.append(f"{path}: banned word '{word}' ({len(matches)}x)")

    for phrase_pat in BANNED_PHRASES:
        if re.search(phrase_pat, lower):
            findings.append(f"{path}: banned phrase matching /{phrase_pat}/")

    if path.suffix in PROSE_EXTS:
        for opener_pat in BANNED_OPENERS:
            if re.search(opener_pat, lower):
                findings.append(f"{path}: banned AI opener matching /{opener_pat}/")

        if detect_parataxis(prose_text):
            findings.append(f"{path}: parataxis detected (3+ consecutive short declarative sentences)")

    em_dashes = prose_text.count("—")
    allowed_em = max(1, word_count // 500)
    if em_dashes > allowed_em:
        findings.append(
            f"{path}: em-dash density too high ({em_dashes} em dashes in {word_count} words; max {allowed_em})"
        )

    exclamations = prose_text.count("!")
    allowed_excl = max(1, word_count // 1000)
    if exclamations > allowed_excl and path.suffix in PROSE_EXTS:
        findings.append(
            f"{path}: exclamation density too high ({exclamations} in {word_count} words; max {allowed_excl})"
        )

    if path.suffix in PROSE_EXTS and len(re.findall(r"(?m)^\s*(?:✅|🔥|🚀|✨|💡)", prose_text)) >= 3:
        findings.append(f"{path}: emoji bullet stack detected (use plain bullets or prose)")

    return findings


def scan_web(path: Path, text: str) -> list[str]:
    findings: list[str] = []

    if re.search(r"from-indigo-\d+\s+via-purple-\d+\s+to-pink-\d+", text):
        findings.append(f"{path}: rainbow indigo/purple/pink CTA gradient detected (slop pattern)")

    if re.search(r"bg-gradient-to-[trbl]{1,2}[^\n\"']*(?:bg-clip-text|text-transparent)", text) or re.search(
        r"(?:bg-clip-text|text-transparent)[^\n\"']*bg-gradient-to-[trbl]{1,2}", text
    ):
        findings.append(f"{path}: gradient text detected (avoid unless brand identity explicitly requires it)")

    if re.search(r"\banimate-(?:bounce|pulse)\b", text) and "skeleton" not in path.name.lower() and "loading" not in text.lower():
        findings.append(f"{path}: decorative idle animation (animate-bounce/animate-pulse) without loading context")

    if "100dvh" in text and "clamp(" not in text and "min(" not in text:
        findings.append(f"{path}: unbounded min-height/height 100dvh can leave zoom-out voids; bound with clamp()/min()")

    if re.search(r"10,000\+|\b99\.9%\b", text):
        findings.append(f"{path}: verify ungrounded template metric (10,000+ / 99.9%)")

    if re.search(r"all (registry )?systems normal", text, re.I):
        findings.append(f"{path}: fake SaaS status indicator ('All systems normal')")

    if re.search(r">\s*Drag frame\s*<|['\"]Drag frame['\"]", text):
        findings.append(f"{path}: floating 'Drag frame' overlay instruction over frame")

    if re.search(r"fonts\.googleapis\.com", text):
        findings.append(f"{path}: remote Google Fonts URL; prefer self-hosted woff2 via next/font/local")

    return findings


def scan_mobile(path: Path, text: str) -> list[str]:
    findings: list[str] = []

    if path.suffix == ".dart":
        if ".withOpacity(" in text:
            findings.append(f"{path}: deprecated .withOpacity(); use .withValues(alpha: ...)")

        if re.search(r"\b(?:onPressed|onTap)\s*:\s*\(\s*\)\s*\{\s*\}", text):
            findings.append(f"{path}: dead empty callback (onPressed/onTap: () {{}})")

        has_controller = bool(
            re.search(r"\b(AnimationController|TextEditingController|FocusNode|ScrollController)\b", text)
        )
        has_dispose = "void dispose()" in text
        if has_controller and not has_dispose:
            findings.append(f"{path}: allocates controller/FocusNode without override void dispose()")

        if (
            "AnimationController" in text
            and "SingleTickerProviderStateMixin" not in text
            and "TickerProviderStateMixin" not in text
        ):
            findings.append(f"{path}: uses AnimationController without TickerProviderStateMixin check")

    if re.search(r"good morning,\s*(alex|user|there)", text, re.I):
        findings.append(f"{path}: generic placeholder mobile greeting ('Good morning, ...')")

    return findings


def collect_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    files: list[Path] = []
    for root, dirs, names in os.walk(target):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for name in names:
            p = Path(root) / name
            if p.suffix.lower() in (PROSE_EXTS | WEB_EXTS | MOBILE_EXTS):
                files.append(p)
    return sorted(files)


def audit_file(path: Path, mode: str = "auto") -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []

    findings: list[str] = []
    suffix = path.suffix.lower()

    run_prose = mode == "prose" or (mode == "auto" and suffix in (PROSE_EXTS | {".tsx", ".jsx", ".html"}))
    run_web = mode == "web" or (mode == "auto" and suffix in WEB_EXTS)
    run_mobile = mode == "mobile" or (mode == "auto" and suffix in MOBILE_EXTS)

    if run_prose:
        findings.extend(scan_prose(path, text))
    if run_web:
        findings.extend(scan_web(path, text))
    if run_mobile:
        findings.extend(scan_mobile(path, text))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit writing, design-system CSS/JSX, web UI, and mobile code for AI slop."
    )
    parser.add_argument("target", nargs="?", default=".", help="File or directory to audit")
    parser.add_argument(
        "--mode",
        choices=("auto", "prose", "web", "mobile"),
        default="auto",
        help="Restrict audit checks to a specific domain",
    )
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.exists():
        print(f"Error: path does not exist: {target}", file=sys.stderr)
        return 2

    files = collect_files(target)
    all_findings: list[str] = []
    for path in files:
        all_findings.extend(audit_file(path, mode=args.mode))

    if all_findings:
        print(f"Found {len(all_findings)} anti-AI-slop warning(s):")
        for item in all_findings:
            print(f"  - {item}")
        return 1

    print(f"Clean: scanned {len(files)} file(s) with 0 AI-slop flags.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
