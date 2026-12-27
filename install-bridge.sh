#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="${SCRIPT_DIR}/skills"

PLATFORM="antigravity"
TARGET_DIR=""
MODE="bridge-only"
DRY_RUN=0

BRIDGE_SKILLS=(
  "sitaka-orchestra"
  "autoresearch-sitaka"
  "brainstorming-research-ideas"
  "creative-thinking-for-research"
  "ara-compiler"
  "ara-research-manager"
  "ara-rigor-reviewer"
  "academic-plotting"
  "presenting-conference-talks"
)

usage() {
  cat <<'EOF'
Usage: ./install-bridge.sh [OPTIONS]

Sync curated Sitaka x Orchestra skills to your AI coding agent skills directory.

Options:
  --platform <name>   Target platform: antigravity | claude | codex | cursor | agents (default: antigravity)
  --target <dir>      Custom skills destination directory (overrides --platform)
  --bridge-only       Install only the 9 bridge + domain-agnostic Orchestra skills (default; use if Sitaka is already installed)
  --all               Install all 21 skills (12 Sitaka + 8 Orchestra + 1 bridge router)
  --dry-run           Preview actions without modifying any files
  -h, --help          Show this help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --platform)
      PLATFORM="${2:-}"
      shift 2
      ;;
    --target)
      TARGET_DIR="${2:-}"
      shift 2
      ;;
    --bridge-only)
      MODE="bridge-only"
      shift
      ;;
    --all)
      MODE="all"
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [[ -z "${TARGET_DIR}" ]]; then
  case "${PLATFORM}" in
    antigravity) TARGET_DIR="${HOME}/.gemini/config/skills" ;;
    claude)      TARGET_DIR="${HOME}/.claude/skills" ;;
    codex)       TARGET_DIR="${HOME}/.codex/skills" ;;
    cursor)      TARGET_DIR="${HOME}/.cursor/skills" ;;
    agents)      TARGET_DIR="${HOME}/.agents/skills" ;;
    *)
      echo "Unsupported platform: ${PLATFORM}" >&2
      exit 1
      ;;
  esac
fi

if [[ "${MODE}" == "all" ]]; then
  mapfile -t SELECTED < <(find "${SKILLS_SRC}" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | sort)
else
  SELECTED=("${BRIDGE_SKILLS[@]}")
fi

TS="$(date +%Y%m%d_%H%M%S)"
echo "Mode:        ${MODE} (${#SELECTED[@]} skills)"
echo "Destination: ${TARGET_DIR}"
[[ "${DRY_RUN}" -eq 1 ]] && echo "Dry-run:     YES (no changes will be written)"

if [[ "${DRY_RUN}" -eq 0 ]]; then
  mkdir -p "${TARGET_DIR}"
fi

for skill in "${SELECTED[@]}"; do
  src="${SKILLS_SRC}/${skill}"
  dst="${TARGET_DIR}/${skill}"
  if [[ ! -d "${src}" ]]; then
    echo "ERROR: Missing source skill: ${src}" >&2
    exit 1
  fi
  if [[ -e "${dst}" ]]; then
    bak="${dst}.bak.${TS}"
    if [[ "${DRY_RUN}" -eq 1 ]]; then
      echo "  [dry-run] backup ${dst} -> ${bak}"
    else
      mv "${dst}" "${bak}"
      echo "  [backup]  ${dst} -> ${bak}"
    fi
  fi
  if [[ "${DRY_RUN}" -eq 1 ]]; then
    echo "  [dry-run] copy ${skill} -> ${dst}"
  else
    cp -r "${src}" "${dst}"
    echo "  [synced]  ${skill}"
  fi
done

echo "Done."
