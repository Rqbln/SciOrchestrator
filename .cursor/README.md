# Cursor setup (this repository)

Canonical skill source: [`skills/sci-orchestrator/`](../skills/sci-orchestrator/).

Cursor discovers project skills under `.cursor/skills/`. This folder contains a **symlink** so the editor loads the same files without duplicating them:

```
.cursor/skills/sci-orchestrator  →  ../../skills/sci-orchestrator
```

## First-time / after clone

```bash
./scripts/setup-cursor.sh
```

## Use in chat

Ask the agent to use **sci-orchestrator**, or open a `.tex` / `.bib` file (project rule applies automatically).

## Optional: all projects

```bash
./scripts/setup-cursor.sh --global
```

Installs a symlink in `~/.cursor/skills/sci-orchestrator` pointing at this repo’s skill folder.
