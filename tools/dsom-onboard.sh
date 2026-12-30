#!/usr/bin/env bash

# ==============================================================================
# Protocol    : Deep State of Mind (DSOM) For My AI
# Author      : Harisfazillah Jamel (LinuxMalaysia)
# Timestamp   : 2026-12-31
# License     : GNU General Public License v3.0
# Standard    : UK English | DBP-standard Bahasa Melayu Malaysia (Piawai)
# ==============================================================================
# Universal DSOM v0.2 / v11.0 Framework Onboarding Bootstrap Script
# Bootstraps any repository with the lean 6-Pillar DSOM v0.2 downstream
# footprint (Rule 28), Universal Gateway Matrix, Single-Writer OKF v0.2 brain
# scaffold (Rule 32), and FastMCP server wiring. Supports zero-network genesis
# via --local-source (e.g. local clone or WSL2 DrvFs path).
#
# Usage:
#   bash tools/dsom-onboard.sh
#   bash tools/dsom-onboard.sh --local-source /path/to/deep-state-of-mind-for-my-ai
#   bash tools/dsom-onboard.sh --full --no-ansible
# ==============================================================================

set -euo pipefail

export GIT_TERMINAL_PROMPT=0
export GCM_INTERACTIVE=never

MODE="lean"
LOCAL_SOURCE=""
USE_ANSIBLE="auto"

while [ $# -gt 0 ]; do
    case "$1" in
        --full) MODE="full" ;;
        --lean) MODE="lean" ;;
        --no-ansible) USE_ANSIBLE="no" ;;
        --local-source)
            shift
            LOCAL_SOURCE="${1:-}"
            ;;
        --help)
            echo "Usage: bash tools/dsom-onboard.sh [--lean|--full] [--local-source <path>] [--no-ansible]"
            echo ""
            echo "  --lean                 Default. Copy 6-pillar DSOM v0.2 downstream footprint (Rule 28)."
            echo "  --full                 Copy full upstream tools, playbooks/dsom, docs, and .agents."
            echo "  --local-source <path>  Zero-network genesis from a local or DrvFs DSOM baseline directory."
            echo "  --no-ansible           Force native Bash engine even when ansible-playbook is installed."
            exit 0
            ;;
        *)
            echo "ERROR: Unknown argument: $1" >&2
            exit 1
            ;;
    esac
    shift
done

echo "============================================================"
echo "      🚀 Universal DSOM v0.2 Onboarding Initiated ($MODE)"
echo "============================================================"

# Verify git repository
if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "ERROR: You must run this script from inside a git repository."
    echo "Run 'git init' first if this is a new project."
    exit 1
fi

TARGET_DIR="$(pwd)"
TIMESTAMP=$(date +%Y-%m-%d)
ISO_TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)
STALE_AFTER=$(date -u -d "+365 days" +%Y-%m-%d 2>/dev/null || echo "2027-12-31")
TIME_SUFFIX=$(date +%H%M%S)
TMP_BRANCH="dsom-onboarding-${TIMESTAMP}-${TIME_SUFFIX}"

echo "[1/5] Preparing Git workspace..."
if git rev-parse --verify HEAD >/dev/null 2>&1; then
    if ! git diff-index --quiet HEAD -- 2>/dev/null; then
        echo "WARNING: Uncommitted changes detected. Stashing transient state..."
        git stash
    fi
fi

git checkout -b "$TMP_BRANCH"

copy_with_conflict_guard() {
    local src_root="$1"
    local rel_file="$2"
    local src_file="$src_root/$rel_file"
    local dest_file="$TARGET_DIR/$rel_file"

    if [ ! -f "$src_file" ]; then
        return 0
    fi

    mkdir -p "$(dirname "$dest_file")"
    if [ -f "$dest_file" ]; then
        local base_name
        base_name="$(basename "$rel_file")"
        local dir_name
        dir_name="$(dirname "$rel_file")"
        if [[ "$base_name" == .* && "$base_name" != *.*.* ]]; then
            cp "$src_file" "${dest_file}-${TIMESTAMP}"
            echo "  [CONFLICT] Preserved target file. Saved incoming as ${rel_file}-${TIMESTAMP}"
        elif [[ "$base_name" == *.* ]]; then
            local ext="${base_name##*.}"
            local stem="${base_name%.*}"
            local conflict_path="${dir_name}/${stem}-${TIMESTAMP}.${ext}"
            conflict_path="${conflict_path#./}"
            cp "$src_file" "$TARGET_DIR/$conflict_path"
            echo "  [CONFLICT] Preserved target file. Saved incoming as ${conflict_path}"
        else
            cp "$src_file" "${dest_file}-${TIMESTAMP}"
            echo "  [CONFLICT] Preserved target file. Saved incoming as ${rel_file}-${TIMESTAMP}"
        fi
    else
        cp "$src_file" "$dest_file"
        echo "  [ADDED] $rel_file"
    fi
}

seed_okf_v02_brain() {
    local brain_dir="$TARGET_DIR/.agents/brain"
    mkdir -p "$brain_dir"

    if [ ! -f "$brain_dir/task.md" ]; then
        cat > "$brain_dir/task.md" <<EOF
---
okf_version: 0.2
type: task_ledger
title: "🗺️ DSOM Task List"
timestamp: "$ISO_TIMESTAMP"
description: "Active session task ledger for this DSOM repository."
topics: ["dsom", "tasks", "okf-v02"]
resource: "/.agents/brain/task.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/.agents/AGENTS.md", title: "The Core AI Rulebook (DSOM)", type: documentation, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/.agents/AGENTS.md"}]
status: stable
generated: {by: "tools/dsom-onboard.sh", timestamp: "$ISO_TIMESTAMP"}
stale_after: "$STALE_AFTER"
spec_version: "0.2"
concept_id: dsom_task_ledger
verified: false
---
- \`[x]\` Onboard DSOM v0.2 lean baseline via \`tools/dsom-onboard.sh\`.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | $TIMESTAMP*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
EOF
        echo "  [SEEDED] .agents/brain/task.md"
    fi

    if [ ! -f "$brain_dir/walkthrough.md" ]; then
        cat > "$brain_dir/walkthrough.md" <<EOF
---
okf_version: 0.2
type: walkthrough_ledger
title: "🗺️ DSOM Session Walkthrough"
timestamp: "$ISO_TIMESTAMP"
description: "Chronological session anchor ledger for this DSOM repository."
topics: ["dsom", "walkthrough", "memory", "okf-v02"]
resource: "/.agents/brain/walkthrough.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/.agents/AGENTS.md", title: "The Core AI Rulebook (DSOM)", type: documentation, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/.agents/AGENTS.md"}]
status: stable
generated: {by: "tools/dsom-onboard.sh", timestamp: "$ISO_TIMESTAMP"}
stale_after: "$STALE_AFTER"
spec_version: "0.2"
concept_id: dsom_walkthrough_ledger
verified: false
---
# DSOM Session Walkthrough

## 🏁 Session Anchor: $TIMESTAMP — DSOM v0.2 Genesis Onboarding

- Initialised 6-pillar downstream DSOM v0.2 scaffold and Single-Writer spatial memory.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | $TIMESTAMP*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
EOF
        echo "  [SEEDED] .agents/brain/walkthrough.md"
    fi

    if [ ! -f "$brain_dir/state-antigravity.md" ]; then
        cat > "$brain_dir/state-antigravity.md" <<EOF
---
okf_version: 0.2
type: ledger
title: "🛸 Antigravity State Ledger (Single-Writer)"
timestamp: "$ISO_TIMESTAMP"
description: "Single-Writer state ledger owned exclusively by Google Antigravity under Rule 32."
topics: ["antigravity", "state", "single-writer", "ledger", "dsom"]
resource: "/.agents/brain/state-antigravity.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/.agents/AGENTS.md", title: "The Core AI Rulebook (DSOM)", type: documentation, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/.agents/AGENTS.md"}]
status: stable
generated: {by: "tools/dsom-onboard.sh", timestamp: "$ISO_TIMESTAMP"}
stale_after: "$STALE_AFTER"
spec_version: "0.2"
concept_id: state_antigravity
verified: false
---
# 🛸 Antigravity State Ledger (Single-Writer)

- **Writer:** Google Antigravity only (Rule 32, Read-All / Write-Mine).
- **Onboarded:** $TIMESTAMP via \`tools/dsom-onboard.sh\` ($MODE mode).

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | $TIMESTAMP*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
EOF
        echo "  [SEEDED] .agents/brain/state-antigravity.md"
    fi

    if [ ! -f "$brain_dir/palace_registry.md" ]; then
        cat > "$brain_dir/palace_registry.md" <<EOF
---
okf_version: 0.2
type: architecture_concept
title: "🏛️ Palace Registry: Sovereign Retrieval Map"
timestamp: "$ISO_TIMESTAMP"
description: "Spatial index of the Sovereign Markdown Palace for this DSOM repository."
topics: ["dsom", "brain", "palace", "okf-v02"]
resource: "/.agents/brain/palace_registry.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/.agents/AGENTS.md", title: "The Core AI Rulebook (DSOM)", type: documentation, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/.agents/AGENTS.md"}]
status: stable
generated: {by: "tools/dsom-onboard.sh", timestamp: "$ISO_TIMESTAMP"}
stale_after: "$STALE_AFTER"
spec_version: "0.2"
concept_id: palace_registry
verified: false
---
# 🏛️ Palace Registry: Sovereign Retrieval Map

## Single-Writer Brain Ledgers (Rule 32)

| Ledger | Writer | Status |
| :--- | :--- | :--- |
| \`task.md\`, \`walkthrough.md\` | Human lead session | ACTIVE |
| \`state-antigravity.md\` | Google Antigravity | ACTIVE |
| \`state-openhand.md\` | OpenHands | ABSENT (create only if OpenHands joins) |

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | $TIMESTAMP*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
EOF
        echo "  [SEEDED] .agents/brain/palace_registry.md"
    fi
}

echo "[2/5] Resolving execution engine and baseline source..."
PLAYBOOK_DIR="/tmp/dsom-onboard-${TIMESTAMP}-$$"
mkdir -p "$PLAYBOOK_DIR"
trap 'rm -rf "$PLAYBOOK_DIR"' EXIT

DSOM_REPO_URL="https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai.git"

if [ "$USE_ANSIBLE" = "auto" ] && command -v ansible-playbook >/dev/null 2>&1; then
    echo " -> Ansible detected. Executing onboard-dsom.yml..."
    PLAYBOOK_FILE="$PLAYBOOK_DIR/onboard-dsom.yml"

    if [ -n "$LOCAL_SOURCE" ] && [ -f "$LOCAL_SOURCE/playbooks/dsom/onboard-dsom.yml" ]; then
        cp "$LOCAL_SOURCE/playbooks/dsom/onboard-dsom.yml" "$PLAYBOOK_FILE"
    elif command -v curl >/dev/null 2>&1; then
        curl -fsSL "https://raw.githubusercontent.com/linuxmalaysia/deep-state-of-mind-for-my-ai/main/playbooks/dsom/onboard-dsom.yml" -o "$PLAYBOOK_FILE"
    elif command -v wget >/dev/null 2>&1; then
        wget -qO "$PLAYBOOK_FILE" "https://raw.githubusercontent.com/linuxmalaysia/deep-state-of-mind-for-my-ai/main/playbooks/dsom/onboard-dsom.yml"
    fi

    export ANSIBLE_NOCOWS=1
    EXTRA_ARGS=(-e "timestamp=${TIMESTAMP}" -e "dsom_mode=${MODE}")
    if [ -n "$LOCAL_SOURCE" ]; then
        EXTRA_ARGS+=(-e "local_source=${LOCAL_SOURCE}")
    fi
    ansible-playbook "$PLAYBOOK_FILE" "${EXTRA_ARGS[@]}"
else
    echo " -> Running Native Pure-Bash DSOM v0.2 Engine..."
    if [ -n "$LOCAL_SOURCE" ]; then
        if [ ! -d "$LOCAL_SOURCE" ]; then
            echo "ERROR: --local-source directory not found: $LOCAL_SOURCE" >&2
            exit 1
        fi
        SOURCE_DIR="$LOCAL_SOURCE"
        echo " -> Zero-Network Genesis using local source: $SOURCE_DIR"
    else
        SOURCE_DIR="$PLAYBOOK_DIR/dsom-main"
        git clone --depth 1 "$DSOM_REPO_URL" "$SOURCE_DIR" >/dev/null 2>&1
    fi

    echo "[3/5] Copying DSOM v0.2 Architecture with Conflict Resolution..."
    if [ "$MODE" = "full" ]; then
        for DIR in "tools" "playbooks/dsom" "docs" ".agents"; do
            if [ -d "$SOURCE_DIR/$DIR" ]; then
                while IFS= read -r FILE; do
                    copy_with_conflict_guard "$SOURCE_DIR" "$FILE"
                done < <(cd "$SOURCE_DIR" && find "$DIR" -type f ! -path '*/__pycache__/*' | sort)
            fi
        done
        ROOT_FILES=(".gitattributes" ".markdownlint.json" ".markdownlintignore" ".cursorrules" "CLAUDE.md" ".github/copilot-instructions.md" "README.md" "CHANGELOG.md" "HISTORY.md" "SUMMARY.md" "START-HERE.md" "AGENTS.md" "llms.txt")
    else
        # Lean 6-Pillar Downstream Footprint (Rule 28) + Universal Gateway Matrix
        ROOT_FILES=(
            "AGENTS.md"
            "CLAUDE.md"
            ".cursorrules"
            ".github/copilot-instructions.md"
            ".gitattributes"
            ".markdownlint.json"
            ".markdownlintignore"
            ".agents/AGENTS.md"
            ".agents/mcp_config.json.example"
            "tools/apply_okf_frontmatter.py"
            "tools/verify_dsom_okf.py"
            "tools/validate-okf.sh"
            "tools/palace-sync.sh"
            "tools/palace-sync.ps1"
            "tools/reanimate.sh"
            "tools/hibernation.sh"
            "tools/audit-pre-flight.sh"
            "tools/privacy-guardian.sh"
            "tools/mcp/server.py"
            "tools/mcp/credential_guardian.py"
            "tools/mcp/README.md"
        )
    fi

    for FILE in "${ROOT_FILES[@]}"; do
        copy_with_conflict_guard "$SOURCE_DIR" "$FILE"
    done

    echo "[4/5] Seeding Single-Writer OKF v0.2 Brain Scaffold..."
    seed_okf_v02_brain
fi

echo "[5/5] Finalising..."
echo ""
echo "============================================================"
echo "      ✅ DSOM v0.2 Onboarding Architecture Synchronised"
echo "============================================================"
echo ""
echo "NEXT STEPS & ACTION REQUIRED:"
echo "------------------------------"
echo "1. Inspect branch changes: git status"
echo "2. Validate OKF v0.2:      uv run --with pyyaml python tools/apply_okf_frontmatter.py --check --require-okf-v02 .agents/brain/"
echo "3. Stage explicitly:       git add AGENTS.md CLAUDE.md .cursorrules .github/copilot-instructions.md .agents/ tools/ .gitattributes .markdownlint.json .markdownlintignore"
echo "4. Commit atomically:      git commit -m 'chore(dsom): onboard DSOM v0.2 lean baseline'"
echo "5. Merge when ready:       git checkout main && git merge $TMP_BRANCH"
echo ""
echo "SOVEREIGN AI & MCP INTEGRATION:"
echo "------------------------------"
echo "• Local FastMCP Server (uv run — see .agents/mcp_config.json.example):"
echo "  uv run --with fastmcp --with pyyaml --with pydantic python tools/mcp/server.py"
echo "• Windows/WSL2 Dual-Tier Registration:"
echo "  Register the matching workspace UUID under ~/.gemini/config/projects/ and C:\\Users\\<User>\\.gemini\\config\\projects\\."
echo "============================================================"
