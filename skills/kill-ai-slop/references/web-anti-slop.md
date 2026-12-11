# Web UI Anti-AI-Slop Standards

Concrete design, copy, interaction, and layout rules distilled from auditing production Next.js/React frontends. Apply every rule below whenever building or reviewing web pages, landing heroes, subpages, widgets, and metadata.

## 1. Visual & Component Slop to Kill Immediately

- **Rainbow blur gradient buttons.** Never ship blurry indigo/purple/pink CSS glow CTAs (`from-indigo-500 via-purple-500 to-pink-500 blur`) unless the brand system explicitly uses them. Replace with tactile surfaces anchored in the site's actual color tokens, real pointer interaction, or subtle `1px` borders.
- **Clunky terminal boxes with static clicks.** Avoid heavy black boxes crammed with inner bordered `Copy` buttons that truncate commands or sit dead on click. Use a clean capsule or framed block matching the canvas surface, reserve exact grid width so label swaps (`Copied to clipboard`) never shift layout width, and trigger smooth micro-feedback (shimmer sweep, icon spring, subtle border tint).
- **Fake status chrome & SaaS template theater.** Never put `"All systems normal"` or `"All registry systems normal"` green dots in footers or navbars unless backed by live uptime telemetry. Never ship placeholder copy such as `"Phase 1"`, `"future CLI"` (once shipped), `"Coming soon"` filler badges, or legal fluff copied from unrelated SaaS templates.
- **Inflated social proof numbers.** Never invent `"Trusted by 10,000+ people"` when real count is smaller. Use grounded figures (`2,000+` or exact verified metrics) or drop the counter.
- **Author & contact repetition.** Do not repeat the maintainer's name across brand mark, hero kicker, nav, bio, and multiple footer links. Put author attribution cleanly once, and use role-appropriate contact addresses (`contact@domain` for business, personal address only where intentional).

## 2. Hero, Copy & Information Hierarchy

- **Clean typographic hierarchy.** Pair an ultra-light/crisp display weight (for example `Outfit` `200`) with a contrasting emphasis face only where earned. Keep copy crisp, active, and specific to what a developer or user can actually do on screen.
- **Keep landing pages focused.** Do not overload `/` with redundant component grids, fake testimonials, feature carousels, and giant scroll spacers. Put dedicated workflows on focused subpages (`/explore`, `/community`, `/docs`, `/contribute`) and route users cleanly from the hero.
- **One place per global control.** Do not repeat the same `CLI Quick Setup` card on `/explore` when the hero already provides global install access and detail pages show component-specific commands (`add <slug>`).
- **Collapse large code blocks.** Never dump 150+ lines of raw source code open by default; cap initial display (~30 lines) with an explicit `Show more (N more lines)` toggle.
- **Remove redundant eyebrow kickers.** If the header already states `Brand By Author`, do not repeat `BY AUTHOR` directly above the `h1`.

## 3. Honest Interactive Affordances (Blueprint & Canvas Frames)

When rendering design-tool artboards, corner squares, or blueprint frames:
- **Match affordance to geometry.** Four corner handles imply **width and height resizing** (not dragging a whole panel sideways off-center over nearby UI). Keep the frame centered (`margin: 0 auto`), multiply horizontal pointer delta by `2` when resizing symmetrically around center so the dragged edge tracks the cursor 1:1, and clamp both dimensions cleanly.
- **Zero floating instructional overlays inside/over the frame.** Never stamp `"Drag frame"` pills, coordinate HUDs, or floating tooltips inside or over artwork/content frames. Render live dimension readouts (`W × H`) and `Reset` only *outside* below the frame edge while actively resizing or customized.
- **Responsive container reflow.** Resizable containers must reflow interior grids based on the frame's *own* rendered width (`width < 800` stacks columns cleanly; `< 540` adapts grid columns) instead of relying solely on window media queries.
- **Static trust marks stay static.** Decorative organization logos inside trust strips must be non-interactive elements (`<div>`), never fake `<button>` elements that exist solely to flip an unused label.
- **Dead CSS/JS cleanup.** Delete unused styles (`.topbar-subpage`, unused button primitives) immediately so light and dark theme overrides stay predictable.

## 4. Pixel-Perfect Frame, Rail Alignment & Zoom-Out Stability

Test at standard laptop (`1512×868`), desktop (`1280×800`), mobile (`375×812`), AND ultrawide / browser zoom-out (`2560×1350`, 50% zoom):

- **Single shared horizontal rail (`--shell-max`).** Header inner wrapper, hero feature frame, subpage hero inner wrapper, subpage containers, and footer inner/bottom wrappers must share one shared container variable such as:
  ```css
  --shell-max: clamp(1120px, 82vw, 1520px);
  --shell-gutter: clamp(20px, 5vw, 64px);
  ```
  Never let `<header>` span `100vw` edge-to-edge while hero cards (`1120px`) and footer (`1200px`) sit narrow and misaligned in the middle.
- **Bound hero height on tall/zoomed-out viewports.** Never write unbounded `min-height: 100dvh;` on landing heroes: at `2560×1350` or 50% browser zoom, `100dvh` stretches above `1350px` and leaves a `500px+` blank gradient void below hero content. Use `min-height: clamp(640px, 100svh, 900px);`.
- **Tighten subpage transitions.** Keep subpage hero bottom padding restrained (`~64px–72px`) so content starts above the fold instead of leaving a `120px` gap below the subpage headline.
- **Baseline-aligned card grids & safe monospaced paths.** Give card body wrappers `flex-1` so bottom action buttons line up across cards of varying text length. Apply `max-w-full truncate` or `break-all` on long file URLs and registry paths so narrow viewports never overflow horizontally.

## 5. Social Previews, Favicon & Static Export Integrity

- **Root `og:image` and `twitter:image` must show the Hero.** Never point root layout metadata at a single component screenshot (`/r/files/inbox-screen/...`). Capture an authentic hero screenshot, optimize under `300 KB` (e.g. `1024×640` or `1200×630` JPEG), and wire both `openGraph.images` and `twitter.images`.
- **Detail routes override both OG & Twitter images.** Dynamic component/article pages must set both `openGraph.images` and `twitter.images` to the item's own screenshot, falling back to the hero OG image.
- **Separate favicon from page content.** Apply custom `favicon.ico` exclusively as browser/tab icon rather than pasting it as filler art onto page layouts.

## 6. Post-Edit Verification Gate

Before claiming done:
1. Run typecheck, lint, and full production static build cleanly (`tsc --noEmit`, lint, build).
2. Inspect live pages in a headless/real browser at `1512×868`, `2560×1350`, `375×812`, and in BOTH dark/default and light modes:
   - Zero horizontal scroll (`scrollWidth <= innerWidth`), zero aligned rail drift across header/content/footer, zero clipped text inside pill buttons.
   - Verify interactive controls (`Copy`, corner resize handles, toggles) behave cleanly without layout jumps or runtime console errors.
   - Verify live `og:image` and `twitter:image` tags return `HTTP 200` images under `300 KB`.
