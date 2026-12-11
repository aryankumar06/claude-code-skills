# Agent Skills Collection

Modular, self-contained skills for Claude Code, Codex, and compatible AI coding agents. Each skill lives in its own directory under `skills/` with a self-contained `SKILL.md`, `README.md`, and progressive-disclosure `references/` or `scripts/`.

## Repository Structure

```text
claude-code-skills/
├── README.md
├── LICENSE.txt
└── skills/
    ├── audio-transcription/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    ├── kill-ai-slop/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    ├── motion-graphics/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    └── test-case-generator/
        ├── README.md
        └── SKILL.md
```

## Available Skills

| Skill | Purpose | Path |
| --- | --- | --- |
| `kill-ai-slop` | Remove AI slop across websites, mobile UI (Flutter/RN/SwiftUI/Compose), and writing copy | [`skills/kill-ai-slop`](skills/kill-ai-slop) |
| `motion-graphics` | Generate programmatic videos and frame-by-frame animations via Pillow and FFmpeg | [`skills/motion-graphics`](skills/motion-graphics) |
| `audio-transcription` | Local MP3/WAV/M4A transcription and SRT subtitles with OpenAI Whisper | [`skills/audio-transcription`](skills/audio-transcription) |
| `test-case-generator` | Analyze codebases and write idiomatic unit, integration, and edge-case tests | [`skills/test-case-generator`](skills/test-case-generator) |

## Installation

Install all skills or pick individual modules using the Skills CLI:

```bash
npx skills add aryankumar06/claude-code-skills
```

Or install one skill manually:

```bash
git clone https://github.com/aryankumar06/claude-code-skills.git

# Claude Code (personal or project)
cp -r claude-code-skills/skills/kill-ai-slop ~/.claude/skills/

# Codex / Open Agent Skills
cp -r claude-code-skills/skills/kill-ai-slop ~/.agents/skills/
```

## Authoring Standard

- Each skill directory name under `skills/` matches its `name` field in `SKILL.md` frontmatter.
- `SKILL.md` stays concise (under 500 lines) with heavy guides, banned vocabularies, and checklists stored one level deep inside `references/`.
- Scripts and relative links are self-contained inside each skill module.

## License

See [LICENSE.txt](LICENSE.txt).
