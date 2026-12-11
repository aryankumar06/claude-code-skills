# The Anti-AI Slop Design System

Foundational design rules for AI agents building new interfaces from scratch (**Mode 2: Greenfield**), and non-destructive hygiene standards when auditing existing products (**Mode 1: Surgical Anti-Slop**).

> **CRITICAL SCOPE RULE — NEVER REDESIGN AN EXISTING SITE**
>
> - **When auditing an existing website or app (Mode 1):** Do **NOT** apply the greenfield aesthetic restrictions (flat surfaces, no gradients, no pills, no floating navbars, no dark atmospheric backdrops, font swaps) to tear down or simplify an existing brand's design. Preserve the product's existing visual identity, typography, layout structure, and atmosphere. Apply only non-destructive fixes: remove copy slop, decorative sparkle/emoji clutter, overlapping popups, fake metrics, broken contrast/accessibility, misaligned rails, dead callbacks, and unused code.
> - **When designing a brand-new page or app with no existing design system (Mode 2):** Follow Sections 01–19 below as your disciplined starting baseline. Keep the goal in mind: deliberate craft and genuine visual identity, **never** turning a site into a plain, lifeless wireframe.

**Design philosophy**

Build websites and apps that feel thoughtfully designed by an experienced product designer, not generated from a prompt. Every colour, font, component, animation, and layout decision must have a reason. Do not decorate interfaces with generic prompt clichés to make them look "impressive"; make them impressive through composition, typography, spacing, and attention to detail.

---

## 01. Visual Identity & Design Direction

- Follow a clear, deliberate design direction that matches the product's real identity.
- Prioritise timeless craft over generic prompt trends (especially the predictable AI SaaS boilerplate aesthetic).
- Give every product its own visual identity and personality; simplicity must never make an interface look empty, stripped down, or generic.
- Maintain visual consistency across all pages.
- Prefer intentional asymmetry or structured rhythm over repetitive, cookie-cutter blocks.
- Use visual hierarchy instead of gratuitous decoration; never add a design element without a clear reason.

## 02. Colour System (Greenfield Baseline)

- Use a maximum of **4 background shades**, progressing from dark to light.
- Establish a controlled colour palette before designing, using mostly neutrals and one primary accent colour.
- Maintain sufficient contrast between foreground and background (WCAG 2.2 AA).
- Use colour to communicate hierarchy, interaction, and information.
- Avoid unnecessarily saturated or neon colours, rainbow gradients, multicolour text, random coloured sections, glowing borders, or arbitrary coloured boxes behind individual components.
- On greenfield builds, avoid gradient hero backgrounds by default unless the brand identity intentionally calls for atmospheric depth.

## 03. Typography System (Greenfield Baseline)

- Use a maximum of 2 UI font families (plus a dedicated monospace face when rendering code or CLI commands).
- Prefer refined sans-serif or high-craft editorial serif typography; avoid cursive, handwritten, or decorative gimmick fonts without a strong brand reason.
- Establish a consistent typography scale (4–5 primary text sizes across the interface, excluding minor responsive adjustments).
- Maintain deliberate font weights; do not bold everything, avoid meaningless uppercase spam, do not abuse letter spacing, and keep line heights and line lengths readable.
- Headings should communicate real meaning, not occupy empty space.

## 04. Layout & Composition

- Avoid box-heavy layouts; do not trap every section inside a bordered card.
- Do not repeat the exact same three-column card layout down an entire page.
- Avoid repetitive heading + subtitle + cards + CTA templates on every section.
- Use whitespace as an intentional design element with predictable grids and clear content widths.
- Prefer clean editorial sections, structured lists, open layouts, and asymmetric pairings where they strengthen comprehension.
- Every section must earn its place; never invent filler sections just to lengthen a page.

## 05. Spacing & Geometry

- Follow a consistent spacing scale based on multiples of 4 or 8 (`4 / 8 / 12 / 16 / 24 / 32 / 48 / 64`).
- Avoid arbitrary padding and margin values; keep container widths and side gutters consistent across sections.
- Group related content tightly and separate unrelated sections cleanly across desktop, tablet, and mobile.

## 06. Shapes, Borders & Surfaces (Greenfield Baseline)

- Establish a consistent radius scale across buttons, inputs, cards, and modals rather than mixing random corner radii.
- On greenfield builds, start with clean surfaces and subtle `1px` hairlines before adding elevation or translucency.
- Avoid unnecessary borders around every element, floating cards with muddy random shadows, excessive backdrop blur, or neon glowing outlines.
- Use pill geometry intentionally (navigation bars, primary CTAs, compact tags) when it matches the brand grammar — never sprinkle random pill badges everywhere.
- Never replace an existing brand's intentional glass/specular depth or pill grammar during a Mode 1 anti-slop cleanup.

## 07. Buttons & Interactive Elements

- Buttons must have a clear hierarchy (primary, secondary, tertiary); do not make every button a primary CTA.
- Define consistent hover, focus-visible, active, disabled, and loading states.
- Provide clear interaction feedback without causing layout shifts.
- Add icons inside buttons only when they improve comprehension.
- Ensure every element that looks interactive actually works.

## 08. Navigation & Information Architecture

- Navigation must be simple, predictable, and clear; avoid marketing jargon and redundant menu items.
- Do not overload navigation links with `NEW` / `HOT` / crown / sparkle badge clutter.
- Maintain consistent navigation across pages and make the active route identifiable.
- Ensure mobile navigation is genuinely usable without blocking content.

## 09. Icons & Illustrations

- Use one consistent icon family throughout the product with consistent sizes and stroke weights.
- Do not use emojis (`✨`, `🚀`, `🔥`, `👑`) as replacements for professional UI icons.
- Never add decorative icons without functional meaning.
- Avoid random abstract blobs and generic AI-generated 3D objects; prefer real product screenshots, live demos, meaningful diagrams, or clean typography.

## 10. Motion & Animation

- Motion must be subtle and purposeful; use it to communicate state changes and direct interactions, not to decorate.
- Avoid blocking splash screens, excessive scroll-triggered entrances, and idle bouncing, floating, spinning, or pulsing elements without functional justification.
- Use consistent easing/springs and durations, respect `prefers-reduced-motion`, and never sacrifice frame rate.

## 11. Content & Copywriting

- Write like an actual product team: natural, direct, specific, and grounded.
- Ban AI buzzwords and cliché phrases (`"Revolutionary"`, `"Next Generation"`, `"Unlock Your Potential"`, `"Seamless Experience"`, `"Cutting Edge"`).
- Avoid generic marketing headlines, exaggerated claims (`"perfect recall"`), and empty feature blurbs.
- Never invent testimonials, statistics, customer logos, or product capabilities.

## 12. Images & Media

- Prioritise real product screenshots, interactive demos, and authentic assets over stock photos or generic AI illustrations.
- Maintain consistent aspect ratios and image treatments without unnecessary overlays.
- Verify every embedded video, image, and OpenGraph asset loads cleanly with zero broken requests.

## 13. Forms & Data Presentation

- Keep forms concise with clear labels, consistent heights, and helpful validation messages.
- Tables should prioritise scannability, tabular numeral alignment, and information density instead of turning every row into a bloated card.
- Provide clear empty, loading, success, and error states; never fake populated data.

## 14. Responsive Design

- Design deliberately for mobile, tablet, laptop, and ultrawide/zoom-out (`2560x1350`) viewports rather than merely shrinking desktop layouts.
- Maintain readable typography, comfortable touch targets, consistent spacing, and zero horizontal overflow at every breakpoint.
- Test actual rendered layouts instead of assuming responsiveness.

## 15. Accessibility & Usability

- Target WCAG 2.2 AA accessibility: sufficient colour contrast, full keyboard navigation, visible focus rings, semantic HTML, and accessible labels.
- Never rely on colour alone to convey state.
- Respect `prefers-reduced-motion` and dynamic font scaling.

## 16. Technical Design Consistency

- Inspect the existing codebase, tokens, and components before editing; reuse existing patterns instead of inventing duplicates.
- Define reusable tokens for colour, typography, spacing, radii, and container widths.
- Do not add heavy dependencies for simple visual effects, and preserve existing functionality when cleaning up UI.

## 17. Absolute Default Slop Bans (Greenfield Default; Brand Exception Applies)

NEVER introduce these unprompted clichés by default:

- Generic rainbow/neon gradient hero backgrounds or glowing neon UI.
- Gratuitous glassmorphism, random floating orbs, or decorative abstract blobs.
- Unnecessary `✨` / `👑` / `NEW` pills, fake green-dot uptime badges (`"All systems normal"`), or floating popups colliding with page text.
- Fake dashboard metrics, inflated counts (`10,000+`), or invented testimonials.
- Generic AI 3D illustrations, muddy drop shadows, or idle bouncing/pulsing animations.
- Gradient rainbow text, excessive icons, or repetitive three-card SaaS template sections.
- Giant meaningless headings, decorative dividers, or filler elements added solely to look "premium".

**Exception Rule:** Intentional brand identity (such as editorial serif typography, refined obsidian/cosmic brand backdrops, specular pill navbars, or silk-grain brand canvases) and genuine functional requirements are **NOT** slop and must be preserved on existing sites.

---

## 18. Mandatory Decision Process

Before writing or auditing UI code, AI agents MUST:

1. Determine **Mode 1 (Existing Site Surgical Audit)** vs **Mode 2 (Greenfield Build)**.
2. Inspect the existing live site, design system, typography, components, and assets.
3. Understand the product, audience, and real purpose of every section.
4. On Mode 1: lock the existing brand identity first and list *only* concrete slop defects (copy tells, decorative noise, collisions, broken media, alignment/zoom-out/a11y/metadata bugs).
5. On Mode 2: establish controlled colour, typography, spacing, and layout tokens upfront.
6. Reuse existing components and tokens; cover all interactive and responsive states.
7. Verify before/after screenshots to confirm zero unrequested redesign (Mode 1) and zero unnecessary clutter (both modes).

## 19. Final Review Checklist

Before marking work complete, evaluate:

- If this was an existing site, does it still look unmistakably like the same brand and quality standard (not stripped down or redesigned)?
- Are genuine AI tells (cliché copy, sparkle/badge clutter, fake metrics, overlapping toasts, dead controls) cleanly gone?
- Is the visual hierarchy immediately clear with balanced whitespace and aligned container rails?
- Do desktop, ultrawide zoom-out, mobile, dark/light states, and OpenGraph previews all render cleanly?
- Is accessibility (contrast, keyboard focus, semantic markup, reduced motion) intact?

---

## The Golden Rules

1. **Preserve identity before polishing.**
2. **Less AI noise, more real craft.**
3. **Less repetition, better composition.**
4. **Fix slop surgically; never flatten good design into boring wireframes.**
5. **Less unnecessary complexity, higher usability.**
6. **Verify rendered pixels before shipping.**

The objective is **not** to strip every website down to a bland minimalist template. The objective is to keep genuine design personality intact while removing everything that screams generic AI slop.
