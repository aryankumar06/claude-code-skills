# Motion Graphics Skill

Generate programmatic motion graphics and animated videos using Python, FFmpeg, and Pillow. Ideal for intro videos, data visualizations, animated diagrams, and kinetic text animations.

## Quick Start

### Installation

```bash
git clone https://github.com/aryankumar06/claude-code-skills.git
cp -r claude-code-skills/skills/motion-graphics ~/.claude/skills/
```

Or install directly with the Skills CLI:

```bash
npx skills add aryankumar06/claude-code-skills --skill motion-graphics
```

### Usage

```bash
cd skills/motion-graphics
python scripts/generate_motion.py
```

## Bundled Resources

- [SKILL.md](SKILL.md): Core workflow and quality guidelines
- [scripts/generate_motion.py](scripts/generate_motion.py): Template script for frame-by-frame Pillow + FFmpeg rendering
- [references/techniques.md](references/techniques.md): Detailed FFmpeg filters, interpolation, and Matplotlib workflows

## Requirements

- **Python 3.7+**
- **Pillow** (`pip install pillow`)
- **FFmpeg** (`brew install ffmpeg` / `apt install ffmpeg`, encoding with `-pix_fmt yuv420p`)
- **Matplotlib** (optional, for data-driven animations)
