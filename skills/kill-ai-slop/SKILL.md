---
name: kill-ai-slop
description: Eliminate AI slop across design systems, websites, mobile apps, and human-facing writing. Enforces the 19-part Anti-AI Slop Design System (colour limits, typography scale, 4/8px spacing, flat editorial surfaces, WCAG 2.2 AA, reduced motion, no default gradients/glassmorphism/3-card grids), banned AI vocabulary and cadence discipline, zoom-out web rail alignment, hero OpenGraph previews, and physics-driven mobile UI engineering (Flutter, React Native, SwiftUI, Compose). Use when the user asks to kill AI slop (or "kill ai slope"), remove AI slop, audit a site or mobile app, design a clean UI, or write authentic human copy.
---

# Kill AI Slop: God-Level Design System, Web, Mobile & Copy Craft

Every deliverable must look deliberately crafted by an experienced designer and engineer, never generated from a generic prompt. Less decoration, more intention; remove before you add.

## 1. Reference Modules (Load Before Editing)

- **Foundational Design System (Mandatory for all UI)**: Read [references/design-system.md](references/design-system.md) (Sections 01–19 + The 6 Golden Rules).
- **Websites & Frontend Audits (React/Next.js/CSS)**: Read [references/web-anti-slop.md](references/web-anti-slop.md).
- **Mobile UI & Reusable Widgets (Flutter/RN/SwiftUI/Compose)**: Read [references/mobile-anti-slop.md](references/mobile-anti-slop.md).
- **Human Writing, Microcopy, Docs & Posts**: Read [references/banned-words.md](references/banned-words.md) and [references/writing-directive.md](references/writing-directive.md).

## 2. Mandatory Pre-Code Design Process

Before writing UI or copy:
1. Inspect the existing codebase, design tokens, components, and assets first; reuse what exists instead of inventing near-duplicates.
2. Clarify the product, audience, and real purpose of every section; never add sections just to make a page longer.
3. Lock the palette (max 4 background shades from dark to light, mostly neutrals, 1 primary accent), typography (max 2 UI font families + optional monospace for code, 4–5 text sizes), and 4px/8px spacing grid before styling.
4. Design all states upfront: hover, focus-visible, active, disabled, empty, loading, success, error, light/dark, and mobile composition (recompose for small screens rather than shrinking desktop).
5. Strip unnecessary decoration before shipping.

## 3. Core Rules by Domain

### A. Design System Defaults & Absolute Restrictions
1. **Default ban list** (override only when an explicit brand identity or functional need justifies it): no gradient hero backgrounds, neon or glowing borders, glassmorphism or heavy backdrop blur, floating orbs, abstract blobs, gradient text, giant headings without meaning, excessive rounded cards, unnecessary pills/badges, bouncing/pulsing/floating idle animations, generic AI 3D illustrations, random stock photos, decorative separators, or repetitive three-card SaaS grids.
2. **Flat, structured editorial surfaces.** Avoid boxing every section inside a card or turning every data point into a card; prefer open whitespace, clean lists, readable tables, and subtle `1px` hairlines only where needed.
3. **One icon family, zero emoji icons.** Use consistent sizes and stroke weights from one icon set; add icons inside buttons only when they improve comprehension.
4. **WCAG 2.2 AA & reduced motion.** Maintain contrast, keyboard navigation, visible focus states, semantic HTML, non-colour status cues, and `prefers-reduced-motion` support.
5. **Restrained buttons & navigation.** Define a clear button hierarchy (not every button is a primary CTA), keep nav labels direct with zero badge clutter, and mark active routes cleanly.

### B. Copy & Microcopy
1. **Zero banned markers.** Never use banned words, phrases, canned openers, or model-specific tells from [references/banned-words.md](references/banned-words.md).
2. **Human rhythm.** Break Rules of Three, break parataxis (no three consecutive short declarative sentences), mix short and long sentences, write active voice, let paragraphs stop cleanly without forced transitions, and allow at most one em dash per 500 words.
3. **Honest specifics over hype.** Replace inflated template metrics (`10,000+`, `99.9%`), fake status dots (`"All systems normal"`), invented testimonials/logos, and stale roadmap placeholders (`"Phase 1"`, `"future CLI"`) with verified facts and real copy.
4. **Zero name/label duplication.** Never stack redundant creator kickers under a navbar that already carries attribution, or repeat the author name across every footer link.

### C. Web Craft, Interactive Geometry & Zoom-Out Stability
1. **Self-hosted deterministic fonts & clean media.** Bundle fonts locally (`next/font/local`) so builds never flake on external font CDNs; keep `favicon.ico` in tab metadata rather than pasting it as page art.
2. **Zero-jump micro-feedback.** Any interactive copy or state button must reserve fixed layout width (for example an invisible CSS grid track) so switching `Copy` -> `Copied to clipboard` never shifts surrounding elements.
3. **Honest interactive frames.** Corner squares imply centered width/height resizing (`dx * 2` symmetric delta tracking pointer 1:1) with dynamic column reflow (`< 800px`, `< 540px`), never sliding an entire box off-center over sibling text. Never float helper pills over artwork; show active `W x H` / `Reset` outside below the frame only when resizing or customized. Decorative partner logos stay non-interactive `<div>`s.
4. **Focused `/` and clean subpages.** Keep the homepage focused, avoid duplicate routes (`Categories` vs `Explore`) or duplicate setup blocks across `/` and `/explore`, and collapse long source blocks (~30 lines + `Show more`).
5. **Single container rail & bounded hero height.** Align navbar inner container, hero feature blocks, subpages, and footer to one shared fluid cap (`--shell-max: clamp(1120px, 82vw, 1520px)`). Cap hero height (`clamp(640px, 100svh, 900px)`) so `2560x1350` monitors or `50%` browser zoom never create a `500px` blank void. Equalize card rows (`flex-1`), truncate long URLs (`truncate`), and delete unused CSS/JSX files.
6. **Hero OpenGraph & Twitter cards.** Root `og:image` and `twitter:image` must show an actual hero screenshot under `300 KB`, never a random component thumbnail; detail pages must override both tags with their own screenshot.

### D. Mobile UI & Reusable Component Craft
1. **Zero mobile AI templates.** No fake `"Good morning, Alex!"`, dummy KPI cards, neon blobs over stock scaffolds, or dead icon callbacks (`onPressed: () {}`).
2. **Native physics & zero dependency bloat.** Use platform springs (`SpringDescription`), damped transitions, and `CustomPainter` / native Canvas paths (`dependencies: {}`) instead of bloated animation wrappers.
3. **Production state & lifecycle hygiene.** Support controlled (`value`) and uncontrolled (`initialValue`) states plus optional external `controller`/`focusNode` via `didUpdateWidget`; dispose only internally created controllers and cancel timers in `dispose()`.
4. **Non-deprecated modern APIs & theme parity.** Reject deprecated SDK calls (in Flutter, use `.withValues(alpha: ...)` instead of `.withOpacity(...)`, pass `--fatal-infos`, document public APIs). Drive colors from semantic `ColorScheme` tokens + explicit `<Widget>Style` light/dark presets.
5. **Touch ergonomics & overflow safety.** Enforce `44–48dp` minimum hit targets, wrap narrow rows (`Wrap`, `Expanded` + `ellipsis`), respect `SafeArea`, keyboard `viewInsets`, and `1.5x` accessibility text scaling, and separate `component.dart` from `demo.dart`.

## 4. Audit, Test & Final Verification Gate

Run the bundled static auditor on changed paths and verify its unit tests when editing the skill:

```bash
python3 scripts/audit_ai_slop.py <target-path>
```

Before shipping any change, run the full check loop:
1. **Design Review (11-point check from `references/design-system.md`)**: Confirm visual restraint, clear hierarchy, balanced whitespace, zero unnecessary cards/decoration, accessible focus/contrast, and remove anything unnecessary.
2. **Web Verification**: Typecheck, lint, clean build (`rm -rf .next out && npm run build`), live browser check at `1512x868`, `2560x1350` (zoom-out), and `375x812` across Dark/Light modes, interactive state verification, and `og:image` / `twitter:image` `HTTP 200` check.
3. **Mobile Verification**: Formatter, `--fatal-infos` analyzer, widget tests across compact (`320–375px`) and wide bounds, plus real rendered Light/Dark screenshots (`16:10` or device frame).

Apply all rules silently; never reference these guidelines in user-facing copy or UI.
