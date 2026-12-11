#!/usr/bin/env python3
"""Unit tests for audit_ai_slop.py covering prose, web/design-system, and mobile checks."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_ai_slop as auditor  # noqa: E402


class TestProseAuditor(unittest.TestCase):
    def test_flags_banned_words_phrases_openers_and_em_dashes(self) -> None:
        sample = (
            "Certainly, let's dive in and delve into a seamless tapestry.\n\n"
            "First point — second point — third point.\n"
        )
        findings = auditor.scan_prose(Path("post.md"), sample)
        joined = "\n".join(findings)
        self.assertIn("banned word 'delve'", joined)
        self.assertIn("banned word 'seamless'", joined)
        self.assertIn("banned word 'tapestry'", joined)
        self.assertIn("banned phrase", joined)
        self.assertIn("banned AI opener", joined)
        self.assertIn("em-dash density", joined)

    def test_detects_parataxis_and_emoji_stacks(self) -> None:
        sample = (
            "Ship fast now. Build clean apps. Win every time.\n\n"
            "✅ Fast builds\n"
            "🔥 Clean code\n"
            "🚀 Ship daily\n"
        )
        findings = auditor.scan_prose(Path("launch.md"), sample)
        joined = "\n".join(findings)
        self.assertIn("parataxis detected", joined)
        self.assertIn("emoji bullet stack", joined)

    def test_ignores_inline_code_and_fenced_blocks_in_markdown(self) -> None:
        sample = (
            "Avoid template phrases like `All systems normal` in footers.\n\n"
            "```md\n"
            "Never write delve or tapestry in docs.\n"
            "```\n"
        )
        self.assertEqual(auditor.scan_prose(Path("guide.md"), sample), [])

    def test_clean_human_copy_passes(self) -> None:
        sample = (
            "We cut 60 kB from the Explore bundle by removing a redundant CLI box, because "
            "the hero already exposes the install pill and detail pages show slug-specific commands. "
            "Nobody needed the same snippet three times.\n"
        )
        self.assertEqual(auditor.scan_prose(Path("notes.md"), sample), [])


class TestWebAndDesignSystemAuditor(unittest.TestCase):
    def test_flags_web_slop_patterns(self) -> None:
        jsx = (
            '<div className="bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 bg-clip-text text-transparent animate-bounce">'
            "All systems normal · Trusted by 10,000+ people"
            "<span>Drag frame</span>"
            "</div>"
        )
        findings = auditor.scan_web(Path("Hero.tsx"), jsx)
        joined = "\n".join(findings)
        self.assertIn("rainbow indigo/purple/pink", joined)
        self.assertIn("gradient text", joined)
        self.assertIn("decorative idle animation", joined)
        self.assertIn("10,000+", joined)
        self.assertIn("All systems normal", joined)
        self.assertIn("Drag frame", joined)

    def test_flags_unbounded_100dvh_and_remote_google_fonts(self) -> None:
        css = (
            "@import url('https://fonts.googleapis.com/css2?family=Inter');\n"
            ".hero { min-height: 100dvh; }\n"
        )
        findings = auditor.scan_web(Path("index.css"), css)
        joined = "\n".join(findings)
        self.assertIn("100dvh", joined)
        self.assertIn("Google Fonts", joined)

    def test_clean_bounded_css_and_loading_skeleton_pass(self) -> None:
        css = ".hero { min-height: clamp(640px, 100svh, 900px); }"
        skeleton = '<div className="animate-pulse" aria-busy="true">Loading...</div>'
        self.assertEqual(auditor.scan_web(Path("index.css"), css), [])
        self.assertEqual(auditor.scan_web(Path("CardSkeleton.tsx"), skeleton), [])


class TestMobileAuditor(unittest.TestCase):
    def test_flags_flutter_deprecated_api_dead_callback_and_missing_dispose(self) -> None:
        dart = (
            "class BadWidget extends StatefulWidget {\n"
            "  final c = Colors.white.withOpacity(0.5);\n"
            "  final ctrl = AnimationController(vsync: this);\n"
            "  Widget build(BuildContext context) => TextButton(onPressed: () {}, child: Text('Good morning, Alex!'));\n"
            "}\n"
        )
        findings = auditor.scan_mobile(Path("bad_widget.dart"), dart)
        joined = "\n".join(findings)
        self.assertIn(".withOpacity()", joined)
        self.assertIn("dead empty callback", joined)
        self.assertIn("without override void dispose()", joined)
        self.assertIn("TickerProviderStateMixin", joined)
        self.assertIn("Good morning", joined)

    def test_clean_flutter_widget_passes(self) -> None:
        dart = (
            "class GoodState extends State<Good> with SingleTickerProviderStateMixin {\n"
            "  late final AnimationController _anim;\n"
            "  final color = Colors.white.withValues(alpha: 0.5);\n"
            "  @override void dispose() { _anim.dispose(); super.dispose(); }\n"
            "}\n"
        )
        self.assertEqual(auditor.scan_mobile(Path("good_widget.dart"), dart), [])


class TestDirectoryAuditIntegration(unittest.TestCase):
    def test_cli_audit_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clean_file = Path(tmp) / "clean.md"
            clean_file.write_text("Direct copy beats filler every single time.\n", encoding="utf-8")
            self.assertEqual(auditor.audit_file(clean_file), [])


if __name__ == "__main__":
    unittest.main()
