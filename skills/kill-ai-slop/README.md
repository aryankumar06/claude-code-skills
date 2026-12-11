# Kill AI Slop Skill

Eliminate generic AI-generated design patterns, detectable AI writing, broken responsive layouts, and template mobile UI across websites, apps, and product copy.

## Included Modules

1. **The Anti-AI Slop Design System** ([design-system.md](references/design-system.md))
   - 19-part mandatory design standard: colour caps (max 4 background shades, 1 accent), typography scale (max 2 UI families, 4–5 sizes), 4/8px spacing, flat editorial surfaces, single icon family, restrained motion, WCAG 2.2 AA accessibility, 9-step decision workflow, 11-point review, and The 6 Golden Rules.
2. **Web Engineering & Full-Site Audits** ([web-anti-slop.md](references/web-anti-slop.md))
   - Unified `--shell-max` rails across `1512x868`, `2560x1350` zoom-out, and mobile `375x812`; bounded hero height; honest centered corner-resizable frames with zero overlay HUDs; zero-width-jump copy states; self-hosted local fonts; collapsible code viewers; hero OpenGraph/Twitter previews under `300 KB`.
3. **Mobile UI Craft** ([mobile-anti-slop.md](references/mobile-anti-slop.md))
   - Flutter, React Native, SwiftUI, and Compose craft: native springs and `CustomPainter` zero-dependency geometry, controlled/uncontrolled controller ownership and `dispose()`, `.withValues(alpha:)` non-deprecated APIs, semantic `ColorScheme` light/dark parity, `44–48dp` hit targets, `SafeArea`/`RenderFlex` safety, and verified screenshots.
4. **Anti-AI-Slop Writing Directive v2 & Banned Markers** ([writing-directive.md](references/writing-directive.md), [banned-words.md](references/banned-words.md))
   - Full banned vocabulary, phrases, openers, model-specific tells, era vocabulary, sentence-length variation, parataxis ban, punctuation caps, and voice calibration.
5. **Automated Static Auditor & Test Suite** ([audit_ai_slop.py](scripts/audit_ai_slop.py), [test_audit_ai_slop.py](scripts/test_audit_ai_slop.py))
   - Zero-dependency Python 3 scanner and unit test suite checking prose, design-system CSS/JSX, and mobile code.

## Installation

```bash
npx skills add aryankumar06/claude-code-skills --skill kill-ai-slop
```

Or copy manually:

```bash
git clone https://github.com/aryankumar06/claude-code-skills.git
cp -r claude-code-skills/skills/kill-ai-slop ~/.claude/skills/
```

## Run Auditor & Self-Tests

```bash
# Audit any file or project directory
python3 skills/kill-ai-slop/scripts/audit_ai_slop.py path/to/project/src

# Run the auditor test suite
python3 skills/kill-ai-slop/scripts/test_audit_ai_slop.py -v
```
