---
name: kill-ai-slop
description: Eliminate AI slop across websites, mobile apps, and human-facing writing. Enforces banned AI vocabulary, writing cadence discipline, tactile web craft, honest interactive geometry, zoom-out container alignment, hero OpenGraph previews, and physics-driven mobile UI engineering (Flutter, React Native, SwiftUI, Compose). Use when the user asks to kill AI slop (or "kill ai slope"), remove AI slop, audit a site or mobile app, make UI or copy look crafted and authentic, or ship reusable frontend and mobile components without generic AI templates.
---

# Kill AI Slop: God-Level Web, Mobile & Copy Craft

Every deliverable must pass four gates before shipping: **Copy**, **Visual & Interaction Craft**, **Web Architecture & Frames**, and **Mobile UI Engineering**. Read the linked reference for your domain, run [scripts/audit_ai_slop.py](scripts/audit_ai_slop.py), and verify the live rendered output across desktop, ultrawide zoom-out, and mobile viewports.

## 1. Domain Guides

- **Copy, Headlines, Docs, Social Posts, READMEs**: Read [references/banned-words.md](references/banned-words.md) and [references/writing-directive.md](references/writing-directive.md).
- **Websites, Landing Pages, React/Next.js Apps, Design Systems**: Read [references/web-anti-slop.md](references/web-anti-slop.md).
- **Mobile UI & Reusable Components (Flutter, React Native, SwiftUI, Compose)**: Read [references/mobile-anti-slop.md](references/mobile-anti-slop.md).

## 2. Copy & Microcopy Laws

1. **Zero banned markers.** Enforce every vocabulary ban, phrase ban, canned opener, and model tell in [references/banned-words.md](references/banned-words.md).
2. **Break AI cadence.** Never stack three uniform short sentences in a row (parataxis), never default to Rules of Three, switch passive verbs to active, vary paragraph endings, and keep em dashes to at most one per 500 words.
3. **Clear product stance over buzzwords.** Strip generic hype copy (`"Discover, explore, and build..."`) and state the real capability directly (`"Ship Flutter app UI without the AI slop..."`).
4. **Honest numbers and zero SaaS theater.** Replace inflated template metrics (`10,000+`, `99.9%`) with grounded figures (`2,000+`), and delete fake status pills (`"All systems normal"`), roadmap tags, and contradictory future-tense promises (`"future CLI"` when a CLI already exists).
5. **No name/brand repetition.** Never stack `"BY AUTHOR"` kickers under a navbar that already displays author attribution, or repeat the founder's name across every footer link. Route business mail cleanly (`contact@domain`).

## 3. Visual, Typography & Canvas Craft

1. **Intentional typography paired cleanly.** Combine an expressive display weight (`Outfit` `200`, self-hosted `.woff2` via `next/font/local` so builds never break offline) with a curated accent face where earned and monospace technical kickers, never default system/template font soup.
2. **Smooth canvas transitions over harsh gradient bands.** When using rich hero washes, soften transitions through blurred multi-stop wave fields plus subtle deterministic film grain (`0.04–0.08` alpha) dissolving cleanly into the page canvas color with zero hard seam.
3. **Restrained optical scale.** Keep pill badges subtle (`22px` avatars instead of chunky `30px+` bubbles), soften oversized watermark footers into faded bottom-clipped gradients, and respect both Default/Dark and Light themes across every border, code block, and surface.
4. **Kill generic neon CTAs and dead terminal boxes.** Never ship blurry indigo/purple/pink glow buttons as primary CTAs. Replace clunky black command boxes with subtle translucent glass pills that run micro-animations on click (shimmer sweep, blur-slide swap, spring icon transition) while reserving exact CSS grid width so switching to `"Copied to clipboard"` never shrinks or jumps the pill.
5. **Respect favicon & brand asset boundaries.** Keep `favicon.ico` strictly in the browser tab and metadata instead of pasting it onto page layouts as filler art.

## 4. Honest Interaction & Web Architecture

1. **Affordance must match geometry.** Corner blueprint squares tell users they can resize width and height. Keep the box anchored centered (`margin: 0 auto`, symmetric `dx * 2` width delta so corners track the cursor 1:1), reflow internal columns dynamically as width narrows (`< 800px`, `< 540px`), and never let the card slide sideways over footer text.
2. **Zero floating helpers over artwork.** Never place instructional drag pills, coordinate badges, or hover chrome inside/over a frame. Show active `W × H` dimensions and `Reset` outside below the border only while resizing or customized.
3. **Static marks stay non-interactive.** Decorative company/partner logos belong in semantic `<div>`s, never focusable `<button>` elements toggling unused state.
4. **Focused `/` landing, purposeful subpages.** Keep the homepage focused (Hero + subtle interactive frame + clean Footer). Move discovery grids, docs, contribution workflows, and community hubs to dedicated routes; never create duplicate pages (`Categories` duplicating `Explore`) or repeat the hero CLI box above the Explore filter bar.
5. **Collapse dense source code.** Default long code viewers to ~30 lines behind an explicit expand toggle (`Show more`), preserving vertical rhythm on detail pages.
6. **Zoom-out, Ultrawide & Mobile Rail Parity.**
   - Unify navbar inner container, hero feature frames, subpage containers, and footer wrappers under one shared fluid cap:
     `--shell-max: clamp(1120px, 82vw, 1520px);` and `--shell-gutter: clamp(20px, 5vw, 64px);`
   - Cap hero vertical height (`min-height: clamp(640px, 100svh, 900px)`) so `2560x1350` monitors or `50%` browser zoom never render a `500px` blank gradient void.
   - Tighten subpage hero bottom padding, equalize multi-column cards (`flex-1`), truncate long monospace URLs (`truncate`), and delete unused CSS classes (`topbar-subpage`, etc.) and dead button files.
7. **Hero OpenGraph & Twitter Metadata.** Point root `openGraph.images` and `twitter.images` at a real hero capture under `300 KB`, never a single component thumbnail. Override both `og:image` and `twitter:image` on detail routes with each item's own preview.

## 5. Mobile UI & Reusable Component Craft (Flutter, RN, SwiftUI, Compose)

1. **Zero AI mobile templates.** Ban `"Good morning, Alex!"`, random purple gradient orbs over empty scaffolds, fake dashboard KPIs, and decorative icon buttons with empty callbacks.
2. **Native physics & custom canvas over package bloat.** Build spring transitions (`SpringDescription`), continuous liquid/bezier geometry (`CustomPainter`), and gestural sliders with native SDK primitives (`dependencies: {}`) instead of pulling heavy animation wrappers.
3. **Production state & controller ownership.** Support both controlled (`value` + callback) and uncontrolled (`initialValue`) usage plus optional caller-supplied `controller`/`focusNode` via `didUpdateWidget`. Dispose only internally owned controllers and cancel timers in `dispose()`.
4. **Non-deprecated modern SDK APIs.** Reject deprecated patterns (for Flutter: use `.withValues(alpha: ...)` instead of `.withOpacity(...)`, enforce `--fatal-infos`).
5. **Semantic theme parity & `<Widget>Style` presets.** Drive surface, ink, outline, and accent roles from semantic tokens / `ColorScheme` plus explicit style/theme presets (`obsidian`/`light`), never raw hex walls that break theme toggles.
6. **Ergonomics & overflow-proof responsiveness.** Give small handles `44–48dp` effective hit targets, wrap narrow horizontal rows cleanly (`Wrap` or `Expanded` + `ellipsis`), respect `SafeArea`, `viewInsets`, and `1.5x` accessibility text scaling, and verify across Phone (`375px`), Tablet (`768px`), and Desktop (`1280px`).
7. **Component vs Demo separation + real proof.** Separate reusable component code (`component.dart`) cleanly from the showcase (`demo.dart` with live `initialLightMode` toggle), write widget tests covering interactions + narrow bounds, and capture genuine rendered `16:10` previews (`1024x640`).

## 6. Execution & Verification Loop

```bash
python3 scripts/audit_ai_slop.py <target-path>
```

After running the auditor:
1. **Copy**: Confirm zero banned terms, natural cadence dispersion, and strict factual grounding.
2. **Web**: Run typecheck, lint, clean build (`rm -rf .next out && npm run build`), inspect live renders at `1512x868`, `2560x1350`, `375x812` across Dark and Light themes, test interactive controls (`Copy`, resize handles), and verify live `og:image` / `twitter:image` headers.
3. **Mobile**: Run formatter, `--fatal-infos` analyzer, automated widget tests (light/dark, narrow/wide, tap/focus/keyboard transitions), and inspect real rendered screenshots before shipping.

Apply every constraint silently; never announce these guidelines inside user-facing copy or UI.
