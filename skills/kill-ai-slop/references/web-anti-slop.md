# Web UI Anti-AI-Slop Standards

Concrete engineering, interaction, layout, and audit rules for Next.js, React, and static web apps.

## 0. Surgical Audit vs Redesign (What NOT to Destroy!)

When cleaning up an **existing** website, never confuse **distinctive product design** with **AI slop**:

| Keep Intact (Intentional Brand Craft) | Remove Surgically (Genuine AI Slop / Defects) |
| --- | --- |
| Signature display typography (condensed editorial serifs, italic contrast headlines, ultra-light display faces) | Replacing brand typography with generic flat sans-serif |
| Intentional dark obsidian / cosmic brand atmosphere, subtle horizon rim lighting, or film-grain brand canvases | Random purple-pink rainbow blur buttons (`from-indigo-500 via-purple-500 to-pink-500 blur`) slapped on unrelated pages |
| Crisp floating pill navbars, pill primary CTAs, and specular hairline bevels that fit the brand system | Stacked competing announcement + version + floating pills, `👑 NEW` / `✨` sparkle badges, or popups overlapping hero text |
| Live interactive simulators, walkthrough videos, product screenshot carousels, dot-matrix/wordmark footers | Blocking full-screen splash loaders, broken `.mp4`/image URLs, or dead mock buttons with empty handlers |
| Centered editorial heroes or asymmetric layouts already established by the site | Rebuilding a centered hero into a generic 2-column box wireframe during an "anti-slop" pass |

**Golden Check:** Put the *before* and *after* screenshots side by side. If the site looks like a plainer, redesigned template instead of a sharper version of itself, you broke Mode 1 — revert the structural redesign and keep only surgical anti-slop fixes.

## 1. Visual, Typography & Atmospheric Craft

- **Self-hosted typographic pairing.** Preserve existing brand font pairings; on new builds, bundle `.woff2` files via `next/font/local` so CI builds and edge deploys never stall on external CDNs or flash system fallbacks.
- **Smooth canvas transitions (when brand heroes use gradients/atmosphere).** Soften multi-stop gradients through subtle wave/blur fields plus deterministic bitmap film grain (`0.04–0.08` alpha) and seal cleanly into the page canvas color so no harsh seam appears.
- **Optical proportionality.** Keep trust pills compact (`22px` avatars, `11px` type, `whitespace-nowrap`), treat oversized footer wordmarks as soft faded bottom-edge typography, and preserve contrast across Dark/Ocean and Light themes.
- **Keep favicons in the tab.** Custom `favicon.ico` and `apple-touch-icon` belong in document icons, never pasted inside page sections as filler art.

## 2. Genuine Web Slop to Kill Immediately

- **Rainbow blur gradient buttons.** Delete generic `from-indigo-500 via-purple-500 to-pink-500 blur` CTAs unless explicitly required by brand identity.
- **Clunky terminal boxes with dead clicks or width jump.** Command copy bars must never clip the command, sit inert on click, or snap narrower when switching to `"Copied to clipboard"`. Reserve exact width with an invisible CSS grid track (`col-start-1 row-start-1`) and give clean micro-feedback (shimmer sweep, smooth text swap, spring Check/Copy icon).
- **Overlapping floating popups & decorative icon noise.** Never let bottom-corner beta/early-access toasts collide with hero copy or footer text. Strip decorative `✨`, `👑`, or `🔥` emoji/sparkle slop from navbar links, announcement pills, and card headers.
- **Fake status chrome & SaaS template theater.** Remove `"All systems normal"` green dots unless backed by live uptime telemetry. Delete `"Phase 1"` roadmap strings, `"future CLI"` copy (once shipped), fake urgency badges, and ungrounded template metrics (`10,000+` when real count is `2,000+`).
- **Author & contact repetition.** Do not repeat the founder's name across hero kickers (`BY AUTHOR` under a navbar already carrying attribution) and multiple footer columns. Use clear role-based contact addresses (`contact@domain`).

## 3. Focused Architecture & Honest Interactive Affordances

- **Avoid duplicating controls & routes.** Do not duplicate identical CLI Quick Setup boxes on both Hero and `/explore`, or keep overlapping subpages (`Categories` vs `Explore`).
- **Collapse long code walls.** Default long source viewers to ~30 lines behind an explicit `"Show more (N more lines)"` toggle so pages stay scannable.
- **Match frame geometry to behavior.** Blueprint corner squares signal **width and height resizing**. Keep the frame centered (`margin: 0 auto`), apply symmetric `dx * 2` horizontal deltas so dragged corners track the cursor 1:1 without drifting over sibling copy, reflow interior columns dynamically below `800px` / `540px`, and support keyboard arrows + double-click reset.
- **Zero floating helper chrome over artwork.** Never place `"Drag frame"` pills or coordinate HUDs *over/inside* the frame. Render active `W x H` dimensions and `Reset` *outside* below the border only while resizing or customized.
- **Static trust marks stay `<div>`s.** Decorative brand logos inside trust strips must never be focusable `<button>` elements toggling unused labels.
- **Delete dead code immediately.** Strip unused CSS selectors (`topbar-subpage`, `site-footer-subpage`) and orphaned CTA components (`button-colorful.tsx`).

## 4. Pixel-Perfect Rails, Zoom-Out (`2560x1350`) & Mobile Parity

Test across Desktop (`1440x900` / `1512x868`), Mobile (`375x812`), AND Ultrawide / Browser Zoom-Out (`2560x1350`, `50%` zoom):

- **Shared fluid container rail (`--shell-max`).** Align navbar inner containers, hero feature frames, subpage containers, and footer containers cleanly on one shared rail:
  ```css
  --shell-max: clamp(1120px, 82vw, 1520px);
  --shell-gutter: clamp(20px, 5vw, 64px);
  ```
- **Bound hero height (`clamp(640px, 100svh, 900px)`).** Unbounded `min-height: 100dvh;` explodes past `1350px` when zoomed out, leaving a `500px+` blank sky void below hero content.
- **Clean subpage pacing & overflow guards.** Keep subpage hero bottom padding restrained (`~68px`), equalize multi-column cards (`flex-1`), and apply `max-w-full truncate` on long monospaced file/manifest URLs so mobile never overflows horizontally.

## 5. Social Previews & Static Deployment Hygiene

- **Root `og:image` & `twitter:image` must show the Hero.** Never leave an inner component screenshot wired to root metadata. Capture the actual hero cleanly, optimize under `300 KB` (e.g., `1024x640` or `1200x630` JPEG), and wire both `openGraph.images` and `twitter:image`.
- **Detail routes override both OG and Twitter tags.** Every item/component detail route must set both `openGraph.images` and `twitter:image` to its own screenshot.
- **Verify zero broken assets & clean static exports.** Clean `.next` / `out/` before production builds, verify every embedded `.mp4` / `.png` / `.jpg` returns `HTTP 200`, and keep live iframe previews revalidating (`max-age=0, must-revalidate`).
