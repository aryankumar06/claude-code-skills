# Mobile UI Anti-AI-Slop Standards (Flutter, React Native, SwiftUI, Compose)

Engineering and design craft rules for eliminating AI template slop from mobile screens and reusable UI components **without** flattening or stripping an existing app's brand design.

## 0. Surgical Cleanup vs Greenfield (Preserve App Identity)

When auditing an **existing** mobile app (Mode 1), **never strip away its brand palette, signature typography, custom screen transitions, or visual richness** to turn it into bland stock Material/Cupertino boilerplate. Surgically remove only real slop and engineering defects: fake placeholder greetings, dead callbacks, deprecated SDK calls, missing `dispose()`, `RenderFlex` overflows, cramped touch targets, broken Light/Dark contrast, and unnecessary third-party bloat.

## 1. Mobile AI Slop Patterns to Ban

- **Template dashboard chrome.** Never default to `"Good morning, Alex!"`, unearned sparklines, fake rounded stat chips (`+12.4%`), or boilerplate `"Welcome back"` greeting headers.
- **Gratuitous neon glassmorphism.** On greenfield builds, avoid slapping unmotivated purple/pink gradient meshes, blurred floating orbs, or washed-out low-contrast cards over stock `Scaffold`s without real visual grammar.
- **Decorative dead widgets.** Never ship unfocusable search bars, dead notification bells, hardcoded mock timestamps without props, or icon buttons with empty `onPressed: () {}` / `onTap: () {}` handlers.
- **Inflated dummy badges & urgency clutter.** Keep counts grounded (`0`, real data count, or parameterized props) with zero unsolicited `"HOT"`, `"NEW"`, or `✨` sparkle tags.
- **Heavy package bloat for simple visuals.** Avoid pulling bulky third-party animation or SVG dependencies into reusable widgets when native SDK primitives (`CustomPainter`, Core Animation, Reanimated primitives) achieve cleaner results with zero external dependencies (`dependencies: {}`).

## 2. Physics, Custom Canvas & Interaction Craft

- **Tuned springs over stiff linear curves.** Drive expanding pills, sheets, detachable badges, and sliders with tuned spring physics (`SpringDescription(mass: 1.0, stiffness: 270, damping: 22)` or damped deceleration) rather than mechanical `200ms` ease-in-out pops.
- **Continuous geometry instead of abrupt widget swaps.** When shapes separate or morph (such as a search pill detaching a circular icon bubble via a liquid neck), paint smooth cubic bezier bridges in `CustomPainter` driven continuously by animation progress.
- **Smooth keyboard & focus orchestration.** Expanding search controls must request focus reliably when opened, block accidental hits when collapsed (`AbsorbPointer`/`IgnorePointer` or `enabled` guards), expose keyboard action hints (`TextInputAction.search`), and include fast clear controls when non-empty.

## 3. Reusable Component API & Lifecycle Hygiene

- **Pure domain models + style customization classes.** Separate `@immutable` data models and visual config (`<Widget>Style` + factory theme presets such as `obsidian()` and `light()`) from widget internals so callers never fork source code to tune styling.
- **Controlled, uncontrolled, and external controller parity.** Support optional `value` (controlled), `initialValue` (uncontrolled), optional caller `TextEditingController` / `FocusNode`, `didUpdateWidget` synchronization, and callbacks (`onValueChanged`, `onSubmitted`, `onOpenChanged`).
- **Strict ownership disposal.** Dispose *only* internally created controllers/focus nodes (`_internalController?.dispose()`); never dispose caller-supplied instances. Guard two-way text syncing (`_syncingText`) so `setState` never loops, and cancel timers cleanly in `dispose()`.
- **No deprecated SDK APIs.** Avoid `.withOpacity(...)` (prefer `.withValues(alpha: ...)`), legacy Material2 styles, or implicit casts. Keep strict analyzer checks clean (`flutter analyze --fatal-infos`, TypeScript strict, SwiftLint).
- **Complete public API docs.** Document exported classes, factory constructors, fields, and style options clearly (`public_member_api_docs`).

## 4. Token-Driven Light/Dark Parity & Visual Restraint

- **Read from semantic theme roles (`ColorScheme`), never raw hex locks.** Ensure surfaces, foreground text, hints, hairline outlines, and shadows derive from `Theme.of(context).colorScheme` or explicit `<Widget>Style` overrides so switching Light/Dark never produces invisible labels.
- **Shallow container nesting.** Avoid wrapping bordered cards inside bordered containers inside padded frames; use clean tonal steps or subtle low-alpha hairlines.
- **Optical pill and spacing hierarchy.** Maintain balanced padding (`horizontal > vertical` inside capsules), consistent radius stops, and focused typographic contrast.

## 5. Ergonomics, Safe Areas & Zero Overflow Guarantees

- **44–48dp minimum touch targets.** Keep interactive controls, small corner handles, clear icons, and close actions comfortably tappable even when their visible graphic is compact (`16–20dp`).
- **Eliminate `RenderFlex` and horizontal clip bugs.** Wrap narrow `Row` labels in `Expanded` / `Flexible` with `TextOverflow.ellipsis`, wrap multi-chip bars in `Wrap`, and switch layout topology cleanly via `LayoutBuilder` below narrow widths (`< 360dp`).
- **Respect `SafeArea`, `viewInsets`, and text scaling.** Verify screens under open software keyboards, system display cutouts, and `1.3x–1.5x` accessibility text scales without clipped labels or overflow stripes.

## 6. Separation of Demo vs Component & Pre-Ship Proof

- **Separate `component.dart` from `demo.dart`.** Ship the reusable widget free of showcase chrome; expose an interactive `initialLightMode` toggle and clean harness inside `demo.dart`.
- **Mandatory verification before shipping:**
  1. Run code formatter (`dart format --set-exit-if-changed`) and strict analyzer (`flutter analyze --fatal-infos`).
  2. Execute widget tests covering collapsed/expanded states, callback invocation, controlled `value` updates, disabled states, and narrow-width constraints (`320–375px`) with zero layout overflow exceptions.
  3. Capture genuine rendered `16:10` or device screenshots (`1024x640`+) in Light/Dark states directly from the live build.
