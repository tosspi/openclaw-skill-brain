# Brain - OpenClaw Skill

Local hybrid search engine for OpenClaw agents.

## Installation

```bash
# Via OpenClaw
openclaw skill install brain

# Or manually
git clone https://github.com/tosspi/openclaw-skill-brain.git
cd openclaw-skill-brain
cp -r skills/brain ~/.openclaw/workspace/skills/
```

## Requirements

- Python 3.8+
- Ollama with `nomic-embed-text`

```bash
ollama pull nomic-embed-text
```

## Quick Start

```bash
# Initialize
python3 ~/.openclaw/workspace/skills/brain/brain_cli.py init

# Add content
python3 ~/.openclaw/workspace/skills/brain/brain_cli.py put my-note note.md

# Search
python3 ~/.openclaw/workspace/skills/brain/brain_cli.py query "your question"
```

## Documentation

See [skills/brain/SKILL.md](skills/brain/SKILL.md) for detailed usage.

## License

MIT License
