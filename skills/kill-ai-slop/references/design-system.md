# The Anti-AI Slop Design System

Mandatory design rules for all AI agents.

**Design philosophy**

Build websites and apps that feel thoughtfully designed by an experienced product designer, not generated from a prompt. The design should be subtle, confident, minimal, functional, and timeless. Every colour, font, component, animation, and layout decision must have a reason. Do not decorate interfaces to make them look impressive; make them impressive through composition, typography, spacing, and attention to detail.

These rules apply to every new page, existing page, component, responsive layout, and redesign.

---

## 01. Visual Identity & Design Direction

- Follow a minimal, understated, editorial design direction.
- Prioritise timeless design over current design trends.
- Avoid the predictable AI-generated SaaS aesthetic.
- Give every product its own visual identity and personality.
- Use simplicity without making the interface look empty or unfinished.
- Maintain visual consistency across all pages.
- Prefer intentional asymmetry over repetitive, predictable compositions.
- Use visual hierarchy instead of excessive decoration.
- Do not introduce a design element without a clear reason.
- The interface should feel polished without trying too hard.

## 02. Colour System

- Use a maximum of **4 background shades**, progressing from dark to light.
- Establish a controlled colour palette before designing.
- Use one primary accent colour.
- Use neutral colours for most of the interface.
- Maintain sufficient contrast between foreground and background.
- Use colour to communicate hierarchy, interaction, and information.
- Avoid unnecessarily saturated colours.
- No neon colours.
- No gradient backgrounds by default.
- No rainbow gradients or multicolour text.
- No random coloured sections.
- No glowing borders or coloured ambient effects.
- No unnecessary coloured backgrounds behind individual components.

## 03. Typography System

- Use a maximum of 2 font families (excluding a dedicated monospace face when displaying code or CLI commands).
- Prefer professional sans-serif or carefully selected serif typography.
- No cursive or handwritten fonts.
- No decorative fonts without a strong brand reason.
- Establish a consistent typography scale.
- Use no more than 4–5 primary text sizes across the interface, excluding minor responsive adjustments.
- Maintain deliberate font weights; do not use bold typography everywhere.
- Avoid excessively oversized headings.
- Avoid unnecessary uppercase text.
- Do not abuse letter spacing.
- Maintain comfortable line height and readable line lengths.
- Headings should communicate meaning, not just occupy space.
- Typography should establish hierarchy naturally.

## 04. Layout & Composition

- Avoid box-heavy layouts; do not put every section inside a card.
- Do not use the same three-column card layout repeatedly.
- Avoid repetitive heading + subtitle + cards + CTA compositions.
- Use whitespace as an intentional design element.
- Maintain consistent alignment and spacing with a predictable grid system.
- Establish a clear content width and avoid unnecessarily constrained content areas.
- Use asymmetric layouts when they improve composition.
- Prefer clean editorial sections, structured lists, open layouts, and carefully arranged content.
- Avoid unnecessary separators and dividers.
- Every section must have a reason to exist; never add sections just to make a page longer.

## 05. Spacing & Geometry

- Follow a consistent spacing system based on multiples of 4 or 8.
- Maintain consistent horizontal and vertical spacing; avoid arbitrary padding and margin values.
- Use whitespace to separate content groups and keep component proportions balanced.
- Define consistent container widths and page margins.
- Avoid unnecessarily large gaps between related content and do not compress unrelated elements together.
- Maintain consistent spacing across desktop, tablet, and mobile.

## 06. Shapes, Borders & Surfaces

- Prefer clean, flat surfaces.
- Avoid excessive rounded corners; establish a consistent radius scale using square or slightly rounded geometry.
- Avoid pill-shaped containers unless they serve a functional purpose.
- No unnecessary borders around every element; use subtle separators only when needed.
- Avoid excessive shadows and artificial depth.
- No glassmorphism or excessive backdrop blur by default.
- No floating cards with random shadows or glowing component outlines.
- Surfaces should have a clear visual relationship with the overall page.

## 07. Buttons & Interactive Elements

- Buttons must have a clear purpose and hierarchy; do not make every button a primary CTA.
- Use a restrained button style and avoid unnecessary pill-shaped buttons.
- Define consistent hover, focus, active, disabled, and loading states.
- Use meaningful interaction feedback and make clickable elements obvious.
- Avoid unnecessary icons inside buttons; use icons only when they improve understanding.
- Maintain consistent button dimensions and spacing.
- Ensure all interactions work, not just look interactive.

## 08. Navigation & Information Architecture

- Navigation must be simple, predictable, and easy to understand.
- Avoid unnecessary menu items and do not overload navigation with badges and labels.
- Use clear naming instead of marketing jargon.
- Maintain consistent navigation across pages and make the active page or section identifiable.
- Avoid adding unnecessary floating navigation elements.
- Ensure mobile navigation is genuinely usable.

## 09. Icons & Illustrations

- Use one consistent icon family throughout the application; avoid mixing unrelated libraries.
- Use consistent icon sizes and stroke weights.
- Do not use emojis as replacements for professional UI icons.
- Never add decorative icons without a purpose.
- Avoid random abstract illustrations and generic AI-generated 3D objects.
- Prefer real product screenshots, authentic photography, meaningful diagrams, or no illustration at all.
- Never use illustrations merely to fill empty space.

## 10. Motion & Animation

- Motion must be subtle and purposeful; prefer natural transitions over dramatic animations.
- Avoid unnecessary entrance animations and excessive scroll-triggered animations.
- No bouncing, floating, spinning, or pulsing elements without functional justification.
- Avoid parallax effects unless they genuinely improve the experience.
- Use consistent easing and duration.
- Respect reduced-motion preferences (`prefers-reduced-motion`).
- Never sacrifice performance for animation; use motion to communicate state changes and interactions, not to decorate.

## 11. Content & Copywriting

- Write like an actual product team; keep language natural, direct, and specific.
- No unnecessary buzzwords or industry jargon.
- Avoid generic phrases such as `"Revolutionary"`, `"Next Generation"`, `"Unlock Your Potential"`, `"Seamless Experience"`, and `"Cutting Edge"`.
- No generic AI-generated marketing headlines, exaggerated claims, or meaningless feature descriptions.
- Do not invent testimonials, statistics, customer logos, or product capabilities.
- Maintain consistent tone and terminology; prioritise clarity over cleverness.

## 12. Images & Media

- Use high-quality, relevant visual assets with consistent image treatment.
- Avoid random stock imagery and generic AI-looking illustrations.
- Do not use images with no contextual value or unnecessary filters and overlays.
- Maintain consistent aspect ratios where appropriate.
- Prioritise actual product screenshots and authentic assets when available.

## 13. Forms & Data Presentation

- Keep forms simple and focused with clear labels and helpful validation messages.
- Avoid unnecessary input borders and decorative containers; maintain consistent input heights and spacing.
- Tables should prioritise readability and information density with appropriate alignment for numerical and textual data.
- Avoid turning every data point into a separate card.
- Provide clear empty, loading, success, and error states.
- Never use fake data to make an interface look populated.

## 14. Responsive Design

- Design for mobile, tablet, and desktop; do not simply shrink desktop layouts to fit mobile.
- Reconsider composition for smaller screens and maintain readable typography at every breakpoint.
- Avoid horizontal overflow, keep touch targets comfortable, and maintain consistent spacing across breakpoints.
- Do not hide important functionality on mobile.
- Test actual layouts rather than assuming responsiveness.

## 15. Accessibility & Usability

- Maintain WCAG 2.2 AA accessibility as the target.
- Ensure sufficient colour contrast, support keyboard navigation, and provide visible focus states.
- Use semantic HTML and add accessible labels to interactive elements.
- Never rely on colour alone to communicate information.
- Respect reduced-motion preferences and ensure readable text and usable touch targets.

## 16. Technical Design Consistency

- Inspect the existing codebase and website before making design changes.
- Understand the current design system before introducing new components; reuse existing tokens and components wherever possible.
- Avoid duplicate components with slightly different styling.
- Define reusable colours, typography, spacing, radii, shadows, and breakpoints.
- Keep styling maintainable and predictable; do not introduce unnecessary dependencies for basic visual effects.
- Preserve existing functionality when modifying UI and ensure visual changes do not break accessibility or performance.

## 17. Absolute Anti-AI Slop Restrictions

NEVER introduce the following by default:

- No gradient hero backgrounds.
- No neon or glowing UI.
- No glassmorphism.
- No random floating orbs.
- No decorative abstract blobs.
- No excessive rounded cards.
- No unnecessary pills and badges.
- No fake dashboard metrics or meaningless statistics.
- No generic AI illustrations.
- No excessive shadows or random animated elements.
- No gradient text or excessive icon usage.
- No repetitive three-card sections or giant headings without a reason.
- No unnecessary decorative separators, generic SaaS template layouts, or unnecessary scroll effects.
- No visual elements added just to make a page look "premium".

An exception is allowed only when the brand identity or a real functional requirement justifies it.

---

## 18. Mandatory Design Decision Process

Before writing any UI code, AI agents MUST:

1. Inspect the existing website, design system, components, and assets.
2. Understand the product, audience, and purpose of the page.
3. Establish the visual hierarchy and content structure.
4. Identify the appropriate colour, typography, spacing, and layout system.
5. Reuse existing components and tokens.
6. Design the complete experience, including responsive and interaction states.
7. Implement the interface without introducing unnecessary visual complexity.
8. Review the finished result against these rules.
9. Remove unnecessary decoration before shipping.

## 19. Final Design Review

Before considering any page complete, evaluate:

- Does it look intentionally designed rather than AI-generated?
- Is the visual hierarchy immediately understandable?
- Are the colours restrained and consistent?
- Is typography intentional?
- Is whitespace balanced?
- Are the components consistent?
- Is there unnecessary card-based composition?
- Does every visual element have a purpose?
- Does the mobile experience feel equally considered?
- Is the interface accessible and functional?
- Can anything be removed without reducing usability?

If the answer exposes unnecessary complexity, revise the design before shipping.

---

## The Golden Rules

1. **Less decoration, more intention.**
2. **Less visual noise, more hierarchy.**
3. **Less repetition, more composition.**
4. **Less trend-following, more identity.**
5. **Less unnecessary complexity, more usability.**
6. **Remove before you add.**

The objective is not to make every website look minimalist. The objective is to make every website look like someone with genuine design judgment made deliberate decisions. Do not design to impress other designers; design to create a genuinely good product experience.
