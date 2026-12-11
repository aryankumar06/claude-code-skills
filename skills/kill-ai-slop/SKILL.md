---
name: kill-ai-slop
description: Eliminate AI slop across websites, mobile apps, and human-facing writing. Enforces banned AI vocabulary, writing cadence discipline, pixel-aligned web frames, zoom-out layout stability, hero OpenGraph previews, and physics-driven mobile UI craft (Flutter, React Native, SwiftUI, Compose). Use when the user asks to kill AI slop (or "kill ai slope"), remove AI slop, audit a site or mobile app, make UI or copy look crafted and authentic, or prevent generic AI templates.
---

# Kill AI Slop: Web, Mobile & Copy Craft

Stop shipping outputs that smell AI-generated. Every shipping artifact breaks into three verification gates: **copy**, **web UI**, and **mobile UI**. Read the matching reference file before writing or auditing, run [scripts/audit_ai_slop.py](scripts/audit_ai_slop.py) on changed files, and pass the pre-ship checks below.

## 1. Domain Router

Choose all tracks touched by the task:

- **Copy, docs, landing text, emails, posts, READMEs**
  - Load [references/banned-words.md](references/banned-words.md) and [references/writing-directive.md](references/writing-directive.md).
  - Enforce zero banned words/phrases/openers, mixed sentence lengths, active voice, and at most one em dash per 500 words.
- **Websites, landing pages, design systems, React / Next.js apps**
  - Load [references/web-anti-slop.md](references/web-anti-slop.md).
  - Audit visual craft, interactive affordances, container rails across laptop and zoomed-out (`2560x1350`) viewports, mobile wrap/truncation, and OpenGraph hero previews.
- **Mobile UI & reusable widget packages (Flutter, React Native, SwiftUI, Compose)**
  - Load [references/mobile-anti-slop.md](references/mobile-anti-slop.md).
  - Audit spring physics, controller disposal, semantic theme tokens, `44–48dp` ergonomics, compact reflow, and multi-device visual verification.

## 2. Non-Negotiable Kills (Quick Rules)

### Copy & Microcopy
1. Enforce zero banned markers, hype phrases, or canned openers listed in [references/banned-words.md](references/banned-words.md).
2. Break the Rule of Three and break parataxis (never stack three uniform short sentences in a row).
3. Replace vague claims with real mechanisms or verified numbers (`2,000+` real count over inflated `10,000+`; drop fake green-dot uptime indicators and stale roadmap/future-CLI copy).
4. Kill redundant headers/metadata (`BY CREATOR` repeated directly under a navbar that already states creator attribution).

### Web Interfaces
1. **Kill generic neon/rainbow gradient blur CTAs** and heavy static terminal boxes that jump horizontally on click. Reserve layout width with a CSS grid track when morphing labels (`Copy` -> `Copied to clipboard`).
2. **Make interactive frames honest.** Corner squares signal width/height resizing around a centered anchor, not drifting a card sideways across footer copy. Never render instructional drag labels or helper pills *over* the artwork; place active size readouts outside the border.
3. **Keep navigation focused.** Put only real, non-duplicate entry points on `/`, move discovery/tooling to dedicated subpages, collapse long code snippets (~30 lines + `Show more`), and avoid duplicating setup cards across both Hero and `/explore`.
4. **Lock one shared horizontal container rail (`--shell-max`)** across navbar inner row, hero feature frames, subpage containers, and footer. Bound hero height (`clamp(640px, 100svh, 900px)`) so ultrawide monitors or `50%` browser zoom never show a blank `500px` sky void.
5. **Audit OpenGraph and Twitter cards.** Root `og:image` and `twitter:image` must show a real hero capture under `300 KB`, not a leftover widget thumbnail. Detail pages must override both tags with their own preview image.

### Mobile UI & Components
1. **Zero AI mobile templates.** No fake `"Good morning, Alex!"`, random gradient orbs over plain scaffolds, dummy metrics pills, or ungrounded stock badges.
2. **Spring physics & continuous geometry.** Tune springs and custom canvas paths cleanly rather than popping abrupt states; dispose every `AnimationController`, `TextEditingController`, `FocusNode`, and timer cleanly.
3. **Token-driven Light/Dark parity.** Read colors from semantic theme roles (`ColorScheme`), never hardcoded blacks/whites that break theme toggles.
4. **Touch targets & constraint safety.** Give small handles `44–48dp` effective hitboxes, wrap long strings (`ellipsis`), respect `SafeArea` and keyboard insets, and adapt cleanly across Phone, Tablet, and Desktop breakpoints.

## 3. Audit Workflow & Static Check

Run the local audit script before finishing any copy, web, or mobile change:

```bash
python3 scripts/audit_ai_slop.py <path-to-file-or-dir>
```

Then execute the project's real build and runtime checks:

1. **Writing**: Verify 0 matches from `audit_ai_slop.py` and re-read out loud for rhythm variation.
2. **Web**: Run typecheck, lint, clean build (`rm -rf .next out && npm run build`), inspect rendered screenshots at `1512x868`, `2560x1350`, `375x812`, check Dark/Light parity, and verify live `og:image` / `twitter:image` headers.
3. **Mobile**: Run formatter, static analyzer (`--fatal-infos`), widget/UI tests across compact/wide bounds, and verify rendered screenshots before shipping.

Apply every rule silently. Do not announce guidelines in user-facing UI copy or final prose.
