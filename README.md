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
| `motion-graphics` | Generate programmatic videos & frame-by-frame animations via Pillow and FFmpeg | [`skills/motion-graphics`](skills/motion-graphics) |
| `audio-transcription` | Local MP3/WAV/M4A transcription & SRT subtitles with OpenAI Whisper | [`skills/audio-transcription`](skills/audio-transcription) |
| `test-case-generator` | Analyze codebases and generate idiomatic unit, integration, and edge-case tests | [`skills/test-case-generator`](skills/test-case-generator) |

## Installation

Install all skills or pick individual modules using the Skills CLI:

```bash
npx skills add aryankumar06/claude-code-skills
```

Or copy an individual skill module manually:

```bash
git clone https://github.com/aryankumar06/claude-code-skills.git

# Claude Code (personal or project)
cp -r claude-code-skills/skills/<skill-name> ~/.claude/skills/

# Codex / Open Agent Skills
cp -r claude-code-skills/skills/<skill-name> ~/.agents/skills/
```

## Authoring Standard

- Every skill directory name under `skills/` matches its `name` field in `SKILL.md` frontmatter.
- Keep `SKILL.md` under 500 lines and place heavy checklists, vocabularies, or guides one level deep inside `references/`.
- Keep all scripts and paths self-contained relative to each skill folder.

## License

See [LICENSE.txt](LICENSE.txt).
