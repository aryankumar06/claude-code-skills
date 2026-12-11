# Web UI Anti-AI-Slop Standards

Concrete design, copy, interaction, and layout rules distilled from auditing production Next.js/React websites. Apply every rule below whenever building or reviewing landing heroes, subpages, widgets, styles, and social metadata.

## 1. Visual, Typography & Atmospheric Restraint

Follow [design-system.md](design-system.md) by default (flat editorial surfaces, max 4 background shades, 1 primary accent, max 2 UI font families, 4/8px spacing, no default hero gradients or glassmorphism). When brand identity or a real functional requirement explicitly calls for richer visual treatment, enforce the craft standards below:

- **Self-hosted typographic pairing.** Pair an explicit ultra-light display voice (for example `Outfit` `200`) with a deliberate accent face where earned and monospace technical labels (`DM Mono`). Bundle `.woff2` files via `next/font/local` so CI builds and edge deploys never stall on external font CDNs or flash system defaults.
- **Film-grain Silk Canvas (only when a brand hero gradient is justified).** Don't settle for three-stop CSS gradients that band awkwardly across tall viewports. Soften multi-stop wave fields behind a subtle blur plus seeded bitmap film grain (`0.04–0.08` alpha) and draw a clean bottom seal matching `--paper` so hero-to-content transitions leave zero visible seam.
- **Optical proportionality.** Keep trust pills compact (`22px` avatars, `11px` type, `whitespace-nowrap`), treat giant footer brand marks cleanly as top-to-bottom faded transparent gradients peeking from the bottom edge, and test every surface contrast in both Dark/Ocean and Light modes.
- **Keep favicons in the tab.** Custom `favicon.ico` and `apple-touch-icon` belong in document icons, never pasted inside page sections as filler imagery.

## 2. Visual & Component Slop to Kill Immediately

- **Rainbow blur gradient buttons.** Never ship blurry indigo/purple/pink CSS glow CTAs (`from-indigo-500 via-purple-500 to-pink-500 blur`) unless an explicit design spec requires them. Replace with tactile controls anchored in the site's actual tokens (such as GPU-composited swipe-to-action tracks using `translate3d`, `scaleX`, and `requestAnimationFrame`).
- **Clunky terminal boxes with dead clicks.** Avoid heavy black boxes crammed with inner bordered `Copy` buttons that clip commands or feel inert. Render a subtle frosted glass capsule matching the canvas, reserve exact width with an invisible CSS grid track (`col-start-1 row-start-1`) so switching to `"Copied to clipboard"` causes zero horizontal jump, and pair clicks with shimmer sweep, blur-slide text morph, and spring Check/Copy swaps.
- **Fake status chrome & SaaS template theater.** Never render `"All systems normal"` or `"All registry systems normal"` green dots unless backed by live uptime telemetry. Delete `"Phase 1"` roadmap labels, `"future CLI"` promises (once shipped), fake urgency chips, and leftover boilerplate.
- **Inflated social proof numbers.** Never keep `"Trusted by 10,000+ people"` template defaults when actual reach is smaller. Use honest figures (`2,000+`) or drop the badge.
- **Author & contact repetition.** Do not repeat the founder's name in logo kickers (`BY CREATOR` directly above headings when navbar already states it), bios, and multiple footer columns. Put attribution cleanly once and wire real role-based emails (`contact@domain`).

## 3. Focused Architecture & Honest Interactive Affordances

- **Restraint on `/` landing.** Keep `/` focused on Hero, core philosophy/value frame, and Footer; route discovery galleries, tooling setup, documentation, and contribution flows into clean subpages (`/explore`, `/community`, `/docs`, `/contribute`).
- **Single clear placement for setup & navigation.** Never duplicate identical setup boxes across Hero and `/explore`, or maintain overlapping subpages (`Categories` vs `Explore` doing the same filter job).
- **Collapsible code viewers.** Never render 150+ lines of raw source expanded by default; cap initial code previews around 30 lines behind a clean `"Show more (N more lines)"` toggle.
- **Match frame geometry to behavior.** Blueprint corner squares signal **width and height resizing**. Keep the frame centered (`margin: 0 auto`), apply symmetric `dx * 2` horizontal deltas so dragged corners track the cursor 1:1 without sliding the frame over footer copy, reflow interior columns dynamically below `800px` / `540px`, and support keyboard arrows + double-click reset.
- **Zero floating helper chrome over artwork.** Never place `"Drag frame"` labels or coordinate HUDs *over/inside* the frame. Render active `W × H` size readouts and `Reset` *outside* below the border only while resizing or customized.
- **Static trust marks stay `<div>`s.** Decorative brand marks inside trust grids must never be `<button>` elements masquerading as navigation controls.
- **Delete dead code immediately.** Strip unused CSS selectors (`topbar-subpage`, `site-footer-subpage`) and orphaned CTA components (`button-colorful.tsx`) before shipping.

## 4. Pixel-Perfect Rails, Zoom-Out (`2560x1350`) & Mobile Parity

Test across Laptop (`1512x868`), Desktop (`1280x800`), Mobile (`375x812`), AND Ultrawide / Browser Zoom-Out (`2560x1350`, `50%` zoom):

- **Shared fluid container rail (`--shell-max`).** Align navbar `.topbar-inner`, hero feature frames, `.subpage-hero-inner`, `.subpage-container`, and footer containers on one token:
  ```css
  --shell-max: clamp(1120px, 82vw, 1520px);
  --shell-gutter: clamp(20px, 5vw, 64px);
  ```
  Never allow `<header>` to stretch `100vw` edge-to-edge while hero cards (`1120px`) and footers (`1200px`) sit unaligned inside narrow islands.
- **Bound hero height (`clamp(640px, 100svh, 900px)`).** Unbounded `min-height: 100dvh;` explodes past `1350px` when zooming out, leaving a `500px+` blank sky void below hero content.
- **Tighten subpage transitions & equalized cards.** Keep subpage hero bottom padding compact (`~68px`) so main content starts cleanly, use `flex-1` on card bodies so footer actions line up horizontally, and apply `max-w-full truncate` on monospace file paths/manifest URLs so mobile never overflows horizontally.

## 5. Social Previews & Static Deployment Hygiene

- **Root `og:image` & `twitter:image` must show the Hero.** Never leave an inner component screenshot wired to root `layout.tsx`. Capture the live hero cleanly, optimize under `300 KB` (e.g., `1024x640` or `1200x630` JPEG), and update both `openGraph.images` and `twitter.images`.
- **Detail routes override both OG and Twitter tags.** Component/item pages must override both `openGraph.images` and `twitter.images` cleanly.
- **Isolate dev builds from production static exports.** Clean `.next` and `out/` cleanly before `npm run build` (`output: 'export'`), configure proper cache-revalidation headers on live preview sub-apps (`max-age=0, must-revalidate`), and verify `HTTP 200` across deployed routes and assets.
