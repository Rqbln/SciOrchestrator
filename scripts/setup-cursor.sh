#!/usr/bin/env bash
# Wire SciOrchestrator for Cursor: project skill symlink (+ optional global install).
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILL_SRC="${REPO_ROOT}/skills/sci-orchestrator"
PROJECT_LINK="${REPO_ROOT}/.cursor/skills/sci-orchestrator"
GLOBAL_DIR="${HOME}/.cursor/skills"
GLOBAL_LINK="${GLOBAL_DIR}/sci-orchestrator"

usage() {
  echo "Usage: $0 [--global]"
  echo "  default   symlink .cursor/skills/sci-orchestrator -> skills/sci-orchestrator"
  echo "  --global  also symlink ~/.cursor/skills/sci-orchestrator (all projects)"
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

if [[ ! -f "${SKILL_SRC}/SKILL.md" ]]; then
  echo "error: missing ${SKILL_SRC}/SKILL.md" >&2
  exit 1
fi

mkdir -p "${REPO_ROOT}/.cursor/skills"
ln -sfn "../../skills/sci-orchestrator" "${PROJECT_LINK}"
echo "OK: ${PROJECT_LINK} -> skills/sci-orchestrator"

if [[ "${1:-}" == "--global" ]]; then
  mkdir -p "${GLOBAL_DIR}"
  ln -sfn "${SKILL_SRC}" "${GLOBAL_LINK}"
  echo "OK: ${GLOBAL_LINK} -> ${SKILL_SRC}"
fi

echo "Reload the Cursor window if the skill does not appear immediately."
