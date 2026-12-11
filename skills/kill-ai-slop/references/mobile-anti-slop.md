# Mobile UI Anti-AI-Slop Standards (Flutter, React Native, SwiftUI, Compose)

Engineering and design craft rules for eliminating generic AI template slop from mobile screens and reusable UI component libraries. Grounded in reusable Flutter widget architecture, native canvas physics, strict analyzer discipline, and multi-viewport verification.

## 1. Mobile AI Slop Patterns to Ban

- **Template dashboard chrome.** Never default to `"Good morning, Alex!"`, unearned sparklines, rounded gradient stat chips (`+12.4%`), or boilerplate `"Welcome back"` greeting cards.
- **Gratuitous neon glassmorphism.** Stop slapping multi-stop purple/pink gradient meshes, blurred floating orbs, or washed-out low-contrast cards over stock `Scaffold`s without real visual grammar.
- **Decorative dead widgets.** Never ship unfocusable search bars, dead notification bells, hardcoded dummy dates, or icon buttons with empty `onPressed: () {}` handlers.
- **Inflated dummy badges & urgency clutter.** Keep counters realistic (`0`, real data count, or configurable props) with zero unsolicited `"HOT"`, `"NEW"`, or `"AI"` sparkle tags.
- **Heavy package bloat for simple visuals.** Never add bloated third-party animation or SVG dependencies to reusable widgets when native SDK drawing (`CustomPainter`, Core Animation, Reanimated primitives) achieves smoother visuals with zero external dependencies (`dependencies: {}`).

## 2. Physics, Custom Canvas & Interaction Craft

- **Tuned springs over stiff linear curves.** Drive expanding pills, sheets, detachable badges, and sliders with tuned spring physics (`SpringDescription(mass: 1.0, stiffness: 270, damping: 22)` or damped deceleration) rather than mechanical `200ms` ease-in-out pops.
- **Continuous geometry instead of abrupt widget swaps.** When shapes separate or morph (like a search pill detaching a circular icon bubble via a liquid neck), paint smooth cubic bezier bridges in `CustomPainter` driven continuously by animation progress.
- **Smooth keyboard & focus orchestration.** Expanding search controls must request focus reliably when opened, block accidental hits when collapsed (`AbsorbPointer`/`IgnorePointer` or `enabled` guards), expose keyboard action hints (`TextInputAction.search`), and include fast clear controls when non-empty.

## 3. Reusable Component API & Lifecycle Hygiene

- **Pure domain models + style customization classes.** Separate data models (`@immutable`) and visual config (`<Widget>Style` + factory theme presets like `obsidian()` and `light()`) from widget internals so callers never fork widget source to adjust colors, spacing, or typography.
- **Controlled, uncontrolled, and external controller parity.** Support optional `value` (controlled), `initialValue` (uncontrolled), optional caller `TextEditingController` / `FocusNode`, `didUpdateWidget` synchronization, and callbacks (`onValueChanged`, `onSubmitted`, `onOpenChanged`).
- **Strict ownership disposal.** Dispose *only* internally created controllers/focus nodes (`_internalController?.dispose()`); never dispose caller-supplied instances. Guard two-way text syncing (`_syncingText`) so `setState` never loops, and cancel timers cleanly in `dispose()`.
- **No deprecated SDK APIs.** Avoid `.withOpacity(...)` (prefer `.withValues(alpha: ...)`), legacy Material2 styles, or implicit casts. Keep strict analyzer checks clean (`flutter analyze --fatal-infos`, TypeScript strict, SwiftLint).
- **Complete public API docs.** Document every exported class, factory constructor, field, and style option clearly with dartdoc/JSDoc so package scores (`public_member_api_docs`) stay clean.

## 4. Token-Driven Light/Dark Parity & Visual Restraint

- **Read from semantic theme roles (`ColorScheme`), never raw hex locks.** Ensure every surface, foreground text, hint, outline hairline, and shadow derives from `Theme.of(context).colorScheme` or explicit `<Widget>Style` overrides so switching between Light and Dark never leaves invisible labels or harsh white blocks.
- **Shallow container nesting.** Avoid cards nested inside bordered containers nested inside padded frames. Use subtle `1px` low-alpha hairlines (`outlineVariant`) or clean tonal surface steps instead.
- **Optical pill and spacing hierarchy.** Maintain balanced padding (`horizontal > vertical` inside capsules), consistent radius stops, and focused typographic contrast.

## 5. Ergonomics, Safe Areas & Zero Overflow Guarantees

- **44–48dp minimum touch targets.** Keep interactive controls, small corner handles, clear icons, and close actions comfortably tappable even when their visible graphic is small (`16–20dp`).
- **Eliminate `RenderFlex` and horizontal clip bugs.** Wrap narrow `Row` labels in `Expanded` / `Flexible` with `TextOverflow.ellipsis`, wrap multi-chip bars in `Wrap`, and switch layout topology cleanly via `LayoutBuilder` when constrained width shrinks (`< 360dp`).
- **Respect `SafeArea`, `viewInsets`, and text scaling.** Verify screens under software keyboard open states, system display cutouts, and `1.3x–1.5x` accessibility font scales without clipped labels or overflow stripes.

## 6. Separation of Demo vs Component & Pre-Ship Proof

- **Separate `component.dart` from `demo.dart`.** Ship the reusable widget free of showcase chrome; expose an interactive `initialLightMode` toggle and realistic interactive harness inside `demo.dart` so previews can be tested in both themes.
- **Mandatory verification before marking complete:**
  1. Run code formatter (`dart format --set-exit-if-changed`) and strict analyzer (`flutter analyze --fatal-infos`).
  2. Execute widget tests covering collapsed/expanded states, callback invocation, controlled `value` updates, disabled state handling, and narrow-width constraints (`320px–375px`) with zero layout overflow exceptions.
  3. Capture genuine rendered `16:10` or device screenshots (`1024x640`+) in Light/Dark states directly from the live build instead of mockups or hand-drawn SVG stand-ins.
