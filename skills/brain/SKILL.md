# Brain - Local Hybrid Search for OpenClaw

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A local-first hybrid search engine for OpenClaw agents. Combines keyword search, vector embeddings, and RRF fusion - all running locally without API keys.

## Features

- **Hybrid Search**: Keyword + Vector + RRF fusion
- **Local Embeddings**: Ollama `nomic-embed-text` (free, no API key)
- **SQLite Storage**: Zero configuration, single file
- **Brain-Agent Loop**: Read before responding, write after learning
- **4-Layer Deduplication**: Source, similarity, type, page cap

## Requirements

- Python 3.8+
- Ollama with `nomic-embed-text` model
- OpenClaw

## Installation

```bash
# Install Ollama and pull model
ollama pull nomic-embed-text

# The skill will be installed automatically by OpenClaw
```

## Usage

### From OpenClaw

The skill exposes these tools to your agent:

```yaml
Tools:
  - brain_init: Initialize database
  - brain_put: Add/update a page
  - brain_get: Retrieve a page
  - brain_search: Keyword search
  - brain_query: Hybrid search
  - brain_stats: Show statistics
  - brain_list: List pages
```

### Direct CLI Usage

```bash
# Initialize
python3 skills/brain/brain_cli.py init

# Add content
echo "# My Note\n\nContent here" > note.md
python3 skills/brain/brain_cli.py put my-note note.md

# Search
python3 skills/brain/brain_cli.py query "your question"

# Stats
python3 skills/brain/brain_cli.py stats
```

## Architecture

```
Keyword Search (SQLite) ──┐
                          ├── RRF Fusion ── 4-Layer Dedup ── Results
Vector Search (Ollama) ───┘
```

## Page Format

```markdown
---
type: concept
title: My Note
tags: [tag1, tag2]
---

# Compiled Truth
Main content here.

---

2024-01-15 | Timeline event
```

## Configuration

Environment variables:
- `BRAIN_DB_PATH`: Database path (default: `~/.local/share/brain/brain.db`)
- `OLLAMA_URL`: Ollama API URL (default: `http://localhost:11434`)
- `OLLAMA_MODEL`: Embedding model (default: `nomic-embed-text`)

## License

MIT License
