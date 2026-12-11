# Kill AI Slop Skill

Eliminate detectable AI writing patterns, generic SaaS web bloat, broken responsive frames, and template mobile UI across websites, apps, and product copy.

## What It Covers

1. **Writing & Product Copy** ([writing-directive.md](references/writing-directive.md), [banned-words.md](references/banned-words.md))
   - Banned vocabulary, phrases, openers, and model tells flagged across detection studies
   - Sentence-length entropy, parataxis removal, punctuation limits, and voice calibration
2. **Web Interfaces & Full-Site Audits** ([web-anti-slop.md](references/web-anti-slop.md))
   - Honest interactive geometry (corner width/height resize without overlays inside artwork)
   - Zero-jump animated controls, focused single-entry architecture, and removal of fake status dots/numbers
   - Unified container rails (`--shell-max`), bounded hero heights on zoom-out (`2560x1350`), mobile overflow prevention, and crisp hero OpenGraph previews
3. **Mobile UI Craft** ([mobile-anti-slop.md](references/mobile-anti-slop.md))
   - Flutter, React Native, SwiftUI, and Compose craft standards
   - Spring physics, controller lifecycle safety, semantic Light/Dark tokens, `48dp` hitboxes, and verified multi-viewport widget tests
4. **Automated Static Scanner** ([audit_ai_slop.py](scripts/audit_ai_slop.py))
   - Zero-dependency Python CLI checking prose, web `.tsx/.css/.html`, and mobile `.dart/.swift/.kt` files

## Installation

```bash
npx skills add aryankumar06/claude-code-skills --skill kill-ai-slop
```

Or copy manually:

```bash
git clone https://github.com/aryankumar06/claude-code-skills.git
cp -r claude-code-skills/skills/kill-ai-slop ~/.claude/skills/
```

## Quick Audit Check

```bash
python3 skills/kill-ai-slop/scripts/audit_ai_slop.py path/to/project/src
```
