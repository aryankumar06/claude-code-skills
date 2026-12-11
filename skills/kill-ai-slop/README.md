# Kill AI Slop Skill

Surgically remove AI slop from existing websites, mobile apps, and product copy **without redesigning or flattening brand identity**, and enforce clean anti-slop standards on greenfield builds.

## How It Works: Two Strict Modes

- **Mode 1 (Existing Site / App: Surgical Cleanup Default):** Locks existing brand typography, layout topology, hero composition, navbar style, and visual atmosphere. Removes only actual AI slop and craft defects (banned copy, sparkle/crown badge clutter, overlapping toasts, fake metrics, broken media, rail/zoom-out bugs, mobile leaks/overflows, wrong OG previews).
- **Mode 2 (Greenfield Build):** Applies the 19-part Anti-AI Slop Design System as a disciplined starting baseline without making new products look bland or generic.

## Included Modules

1. **Core Router & Mode Guardrails** ([SKILL.md](SKILL.md))
   - Enforces the Side-by-Side Identity Test so existing sites are polished surgically, never flattened into bare wireframes.
2. **Web Surgical Audit Playbook** ([web-anti-slop.md](references/web-anti-slop.md))
   - Explicit Keep-vs-Kill matrix, zero-jump copy pills, honest corner-resizable frames without overlay HUDs, unified `--shell-max` zoom-out rails (`2560x1350`), bounded hero height, and `< 300 KB` hero OpenGraph/Twitter previews.
3. **Mobile UI Craft** ([mobile-anti-slop.md](references/mobile-anti-slop.md))
   - Flutter, React Native, SwiftUI, and Compose craft: native springs, `CustomPainter` zero-dependency geometry, controlled/uncontrolled controller ownership and `dispose()`, `.withValues(alpha:)` non-deprecated APIs, semantic `ColorScheme` parity, `44–48dp` hit targets, and `SafeArea`/`RenderFlex` safety.
4. **The Anti-AI Slop Design System** ([design-system.md](references/design-system.md))
   - Complete 19-part greenfield baseline + Golden Rules cleanly scoped so it never triggers unrequested redesigns on existing brands.
5. **Anti-AI-Slop Writing Directive v2 & Banned Markers** ([writing-directive.md](references/writing-directive.md), [banned-words.md](references/banned-words.md))
   - Full banned vocabulary, phrases, openers, model-specific tells, era vocabulary, sentence-length variation, parataxis ban, punctuation caps, and voice calibration.
6. **Automated Static Auditor & Test Suite** ([audit_ai_slop.py](scripts/audit_ai_slop.py), [test_audit_ai_slop.py](scripts/test_audit_ai_slop.py))
   - Zero-dependency Python 3 scanner and `unittest` suite checking prose, web/CSS/JSX, and mobile code.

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
