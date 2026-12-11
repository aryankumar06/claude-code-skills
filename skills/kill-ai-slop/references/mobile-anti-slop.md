# Mobile UI Anti-AI-Slop Standards (Flutter, React Native, SwiftUI, Compose)

Concrete craft standards for eliminating generic AI template slop from mobile screens and reusable UI components. Grounded in real Flutter component architecture (`flutter_loom` widgets, physics interactions, and multi-device preview validation).

## 1. Mobile AI Slop Patterns to Ban

- **Template dashboard clutter.** Never default to `"Good morning, Alex!"`, generic rounded stat pills (`+12.4%`), unearned charts, or empty profile chips ripped from generic Dribbble clones.
- **Gratuitous neon glassmorphism.** Stop slapping multi-stop purple/pink gradient meshes, blurred orbs, and low-contrast `Colors.white.withOpacity(0.1)` cards onto stock `Scaffold` screens without intentional design grammar.
- **Decorative dead widgets.** Never ship search bars that cannot focus/type, avatar stacks that don't load cleanly, bookmark icons with no callback, or hardcoded mock timestamps everywhere without clean component parameters.
- **Inflated dummy counts & fake badges.** Keep counts honest (`0`, real item count, or parameterized `badgeCount`), with zero fake urgency tags (`"HOT"`, `"NEW ✨"`, `"AI POWERED"`) unless explicitly requested.
- **Unscoped external dependencies.** Do not pull heavy animation or SVG packages into a reusable mobile widget when native platform primitives (`CustomPainter` / Canvas, `AnimationController`, Core Animation, Reanimated) implement the effect cleanly with zero dependency weight.

## 2. Motion, Physics & Tactile Craft

- **Physics over brittle linear timelines.** Prefer critically damped or tuned springs (`SpringDescription` / bouncy spring curves, velocity-driven drag transitions) for drawers, expanding search pills, swipe-to-action sliders, and detachable surfaces rather than mechanical `200ms` ease-in-out toggles.
- **Continuous geometry instead of abrupt pops.** When morphing containers (for example an expanding pill with a detaching circular badge or metaball neck), compute smooth geometric bridges in `CustomPainter` / Canvas driven by animation value rather than hiding/showing unrelated widgets mid-transition.
- **Strict controller lifecycle.** Every `AnimationController`, `TextEditingController`, `FocusNode`, `ScrollController`, and timer created inside stateful widgets must be cleanly canceled/disposed inside `dispose()`, with `mounted` guards before post-await `setState`.
- **Keyboard & focus discipline.** Expanding search inputs must request focus cleanly on open, keep disabled overlays unclickable (`AbsorbPointer`/`IgnorePointer` or conditional focus), and preserve controlled (`value` + `onValueChange`) vs uncontrolled state cleanly.

## 3. Token-Driven Visual Discipline

- **Derive from `Theme.of(context)` (`ColorScheme`), never raw hex walls.** Reusable components must adapt gracefully between Light and Dark themes without invisible text or washed-out borders. Use surface/onSurface/outline tokens paired with optional explicit color overrides.
- **Micro-typography hierarchy.** Limit visible hierarchy per card/row to clear contrast layers (title, concise metadata, supporting action). Never wrap every row in a thick bordered box inside another bordered box (nested card inception).
- **Subtle optical alignment.** Optical pill padding (`horizontal` > `vertical`), consistent corner radii scale (`8 / 12 / 16 / 999` pills), hairline `1px` dividers at low alpha rather than harsh gray boxes.

## 4. Ergonomics, Safe Areas & Adaptive Bounds

- **48dp / 44pt minimum touch targets.** Even if a drag corner, clear button, or icon is `16px–20px` visually, wrap it in an expanded interactive hit box (`44–48dp` via padding / `HitTestBehavior.opaque` / `minimumSize`) so thumbs hit effortlessly.
- **Zero `RenderFlex` or clipping bugs.** Wrap long paths, filenames, titles, and subtitles in `Expanded` / `Flexible` + `TextOverflow.ellipsis` or clean wrapping. Never place fixed-width horizontal clusters inside narrow mobile rows without wrapping (`Wrap`) or `LayoutBuilder` fallback.
- **Respect `SafeArea` & dynamic text scaling.** Test against `1.3x–1.5x` accessibility text scale, system notch/home-indicator insets, and viewInsets (software keyboard pushing focused inputs cleanly above the fold without overflow stripes).
- **Multi-viewport widget parity.** Every reusable mobile component must adapt cleanly across Phone (`375×812`), Tablet (`768×1024`), and Desktop/Web (`1280×800`) bounds without clipping or sprawling across 1200px full width.

## 5. Clean Reusable Component API & Verification Gate

- **Single self-contained entrypoint.** Parameterize strings, dimensions, colors, callbacks (`onChanged`, `onSubmitted`, `onOpenChanged`), controlled + uncontrolled values, and sensible defaults so dropping a single `.dart` / `.tsx` / `.swift` file into any project works cleanly.
- **Separate reusable widget from interactive demo.** Ship the reusable component independently from the showcase screen (`component.dart` vs `demo.dart`), keeping theme toggles testable in demo mode.
- **Pre-ship mobile proof:**
  1. Static analysis strict clean (`dart format`, `flutter analyze --fatal-infos`, TypeScript strict, Swift/Kotlin lint).
  2. Widget tests covering initial render, tap/expand/focus transitions, callback invocation, controlled state sync, and narrow constraint layout (`zero overflow`).
  3. Capture real rendered Light & Dark screenshots at consistent showcase proportions (`16:10` or crisp device frames) rather than dummy placeholders.
