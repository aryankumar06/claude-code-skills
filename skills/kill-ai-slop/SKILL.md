---
name: kill-ai-slop
description: Surgically remove AI slop from existing websites, mobile apps, and writing without redesigning or flattening brand identity, and enforce anti-slop design standards on greenfield builds. Preserves existing visual identity, typography, layout topology, and intentional atmosphere while eliminating banned AI copy, sparkle/badge clutter, overlapping popups, fake metrics, layout/zoom-out bugs, broken OG previews, and sloppy mobile code (Flutter, React Native, SwiftUI, Compose). Use when the user asks to kill AI slop (or "kill ai slope"), remove AI slop, audit a site or mobile app, clean up UI/copy without redesigning, or build a clean UI from scratch.
---

# Kill AI Slop: Surgical Cleanup (Web, Mobile & Copy)

## 0. Prime Directive: Remove Slop, Never Redesign an Existing Site

Before editing a single file, classify the task into **Mode 1** or **Mode 2**:

### Mode 1: Existing Website or App (DEFAULT: Surgical Pass Only)
When working on an existing site or app, **NEVER redesign, flatten, strip down, or simplify away its brand identity.** A surgical pass must pass the **Side-by-Side Identity Test**: comparing *before* and *after* screenshots, a viewer immediately recognizes the exact same product and visual standard, only cleaner, sharper, and free of AI tells.

**LOCKED (DO NOT CHANGE unless the user explicitly asks):**
- Brand typography and display font pairings (for example editorial serifs, italic contrast headlines, custom display weights).
- Page layout topology and composition (centered hero vs split hero, floating pill navbar vs sticky bar, section flow).
- Intentional visual atmosphere and brand depth (obsidian backdrops, subtle starfields/horizons, film-grain canvases, specular hairlines, signature wordmark footers, purposeful shadows/pills).
- Working interactive showcases, live simulators, carousels, and authentic product media.

**SURGICAL TARGETS (Fix ONLY actual AI slop & craft defects):**
1. **Copy slop**: banned words/phrases/openers, em-dash spam, parataxis, hype claims (`"perfect recall"`), fake status chrome (`"All systems normal"`), ungrounded metrics (`10,000+`), leaked dev notes (`"Phase 1"`, `"future CLI"`), repeated brand/author spam.
2. **Decorative AI noise**: unsolicited sparkle/crown/emoji icons (`✨`, `👑`) on UI labels, stacked competing announcement/version pills, floating popups/toasts that collide with hero copy, blocking splash overlays, dead buttons (`onPressed: () {}`), fake interactive logo buttons.
3. **Interaction & layout bugs**: copy buttons with dead clicks or horizontal width jumps, floating helper pills (`Drag frame`) stamped *over* artwork instead of honest corner resizing, uncollapsed 150+ line code walls, duplicate setup cards across `/` and `/explore`, misaligned container rails (`--shell-max`), unbounded `100dvh` zoom-out voids (`2560x1350`), mobile overflow/URL clipping, missing or wrong Hero `og:image`/`twitter:image`, broken media files.
4. **Mobile engineering defects**: deprecated SDK APIs (`.withOpacity()`), missing controller `dispose()`, dead callbacks, missing `SafeArea`/`44–48dp` hit targets, `RenderFlex` overflows, broken Light/Dark token contrast, placeholder greetings (`"Good morning, Alex!"`).

### Mode 2: Greenfield Build (ONLY when building a brand-new page/app from scratch)
Use [references/design-system.md](references/design-system.md) (Sections 01–19 + Golden Rules) as a disciplined starting baseline: controlled palette (max 4 background shades + 1 primary accent), max 2 UI font families (+ monospace for code), 4/8px spacing grid, restrained surfaces, WCAG 2.2 AA, and `prefers-reduced-motion`. Even in Mode 2, **do not equate removing AI slop with making a site plain or lifeless**: deliberate typography, distinctive dark/light atmosphere, and intentional craft are strengths, not slop.

## 1. Reference Modules (Load Before Editing)

- **Web Surgical Audit & Engineering Playbook**: Read [references/web-anti-slop.md](references/web-anti-slop.md).
- **Mobile UI Craft (Flutter, RN, SwiftUI, Compose)**: Read [references/mobile-anti-slop.md](references/mobile-anti-slop.md).
- **Greenfield Design System Baseline (Sections 01–19)**: Read [references/design-system.md](references/design-system.md).
- **Writing Directive v2 & Banned Markers**: Read [references/banned-words.md](references/banned-words.md) and [references/writing-directive.md](references/writing-directive.md).

## 2. Core Rules Summary

### Copy & Microcopy
- Enforce zero banned words, phrases, canned openers, or model tells ([references/banned-words.md](references/banned-words.md)).
- Vary sentence length, kill parataxis (no 3+ short choppy declarative sentences in a row), break Rules of Three, write active voice, and cap em dashes at one per 500 words.
- Replace vague hype and fake metrics with concrete capabilities, real commands, and verified numbers.

### Web Craft & Frames
- **Preserve brand identity first** (Mode 1); remove only clutter, collisions, buzzwords, dead code, and layout/metadata bugs.
- **Zero-jump interactions**: reserve width via CSS grid tracks when swapping labels (`Copy` -> `Copied to clipboard`) and add restrained feedback.
- **Honest interactive geometry**: corner squares resize width/height around center (`dx * 2`) with responsive internal reflow (`< 800px`, `< 540px`); never float instructional overlays *over* artwork; keep static brand marks as `<div>`s.
- **Zoom-out & ultrawide rail stability**: unify containers on one fluid rail (`--shell-max: clamp(1120px, 82vw, 1520px)`), bound tall hero `min-height` (`clamp(640px, 100svh, 900px)`) when zoom-out creates blank voids, equalize grid card rows (`flex-1`), and truncate long monospace paths.
- **Hero OpenGraph & Twitter cards**: root `og:image` and `twitter:image` must show a real hero capture under `300 KB` (never a random inner screenshot); detail routes override both tags.

### Mobile UI & Components
- **Preserve existing app identity** (Mode 1); surgically fix template slop, dead callbacks, deprecated APIs (`.withValues(alpha: ...)` over `.withOpacity()`), and layout/theme bugs.
- Use native springs (`SpringDescription`) and `CustomPainter`/Canvas (`dependencies: {}`) over bloated wrappers; support controlled + uncontrolled + external controller ownership with strict `dispose()`.
- Drive colors via semantic `ColorScheme` / `<Widget>Style` presets, enforce `44–48dp` touch targets, `SafeArea`, `viewInsets`, `Wrap`/`Expanded` + `ellipsis`, and separate `component.dart` from `demo.dart`.

## 3. Audit & Verification Loop

```bash
python3 scripts/audit_ai_slop.py <target-path>
```

Before finishing:
1. **Identity Check (Mode 1)**: Verify before/after screenshots keep the original brand's typography, layout, color mood, and visual standard intact, with zero unrequested redesign or flattening.
2. **Web Checks**: Run typecheck, lint, clean build, inspect live renders at `1440x900` / `1512x868`, `2560x1350`, and `375x812` across themes, check zero overlapping popups/toasts, and verify `og:image` / `twitter:image`.
3. **Mobile Checks**: Run formatter, `--fatal-infos` analyzer, widget tests across compact (`320–375px`) and wide bounds, and inspect real rendered Light/Dark screenshots.

Apply every constraint silently; never mention these rules inside user-facing copy or UI.
