#!/bin/bash

# ==============================================================================
# Protocol    : Deep State of Mind (DSOM) For My AI
# Author      : Harisfazillah Jamel (LinuxMalaysia)
# Timestamp   : 2026-12-31
# License     : GNU General Public License v3.0
# Standard    : UK English | DBP-standard Bahasa Melayu Malaysia (Piawai)
# ==============================================================================
set -euo pipefail
# ==============================================================================
# 🏛️ DSOM Palace Sync Tool v2.0
#
# Author:  Harisfazillah Jamel (LinuxMalaysia)
# Partner: Generated with assistance from Google Antigravity
# License: GNU GPL v3.0 or later
#
# Description:
#   Reads the git commit history and generates an OKF v0.2 Palace Update
#   Proposal mapping each commit to the relevant Palace Room.
#   The AI then reviews this proposal and updates the corresponding closet.md files.
#
# Modes:
#   Default (EOD Batch): Reads commits since the last sync marker.
#   --backfill          : Reads the FULL git history from day zero.
#   --since <ref>       : Reads commits since a specific Git revision or date.
#   --output <path>     : Writes proposal to custom path without updating marker.
#
# Usage:
#   bash tools/palace-sync.sh                      # EOD batch sync
#   bash tools/palace-sync.sh --backfill           # Full history backfill
#   bash tools/palace-sync.sh --since HEAD~10      # Custom revision range
# ==============================================================================

# --- Colors ---
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
MAGENTA='\033[0;35m'
DARKGRAY='\033[1;30m'
NC='\033[0m'

VERSION="v2.0"
MODE="eod"
SINCE_OVERRIDE=""
OUTPUT_OVERRIDE=""

# --- Parse arguments ---
while [ $# -gt 0 ]; do
    case "$1" in
        --backfill) MODE="backfill" ;;
        --since)
            shift
            SINCE_OVERRIDE="${1:-}"
            ;;
        --output)
            shift
            OUTPUT_OVERRIDE="${1:-}"
            ;;
        --help)
            echo "Usage: bash tools/palace-sync.sh [--backfill] [--since <ref>] [--output <path>]"
            echo ""
            echo "  (no args)         EOD Batch: sync commits since last run"
            echo "  --backfill        Full scan: sync entire git history"
            echo "  --since <ref>     Scan commits in <ref>..HEAD (or --since=<date>)"
            echo "  --output <path>   Write proposal to <path> and leave sync marker untouched"
            exit 0
            ;;
    esac
    shift
done

# --- Setup ---
REPO_ROOT=$(git rev-parse --show-toplevel 2>/dev/null || true)
if [ -z "${REPO_ROOT}" ]; then
    echo -e "${RED}[ERROR] Not in a Git repository.${NC}"
    exit 1
fi

BRAIN_DIR="$REPO_ROOT/.agents/brain"
PALACE_DIR="$BRAIN_DIR/wings"
REGISTRY="$BRAIN_DIR/palace_registry.md"
MARKER_FILE="$BRAIN_DIR/.palace-sync-marker"
DATE_STAMP=$(date +"%Y-%m-%d")
TIME_STAMP=$(date +"%Y-%m-%d_%H%M")
ISO_TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
PROPOSAL_FILE="${OUTPUT_OVERRIDE:-$BRAIN_DIR/palace_update_proposal_${TIME_STAMP}.md}"

echo -e "${CYAN}======================================================================"
echo -e "  🏛️ DSOM Palace Sync Tool — $VERSION"
echo -e "  Mode: $(echo $MODE | tr '[:lower:]' '[:upper:]')"
echo -e "  Date: $DATE_STAMP"
echo -e "======================================================================${NC}"
echo ""

# --- Path-to-Room Mapping Function ---
# Returns: "WING|HALL|ROOM" for a given file path
map_path_to_room() {
    local filepath="$1"

    # Council of High Intelligence governance, personas, emulator, and tests
    if echo "$filepath" | grep -qiE "council"; then
        echo "wing_dsom_core|hall_facts|room_council_governance"
        return
    fi

    # Ansible/Infrastructure (aligned to room_sovereign_fabric_v9_8)
    if echo "$filepath" | grep -qE "^(playbooks|inventory|roles|vault)/|^ansible\.cfg$"; then
        echo "wing_dsom_core|hall_events|room_sovereign_fabric_v9_8"
        return
    fi

    # Brain artifacts
    if echo "$filepath" | grep -qE "^\.agents/brain/"; then
        echo "wing_dsom_core|hall_events|room_brain_artifacts"
        return
    fi

    # Ledger files
    if echo "$filepath" | grep -qE "^(CHANGELOG|HISTORY)\.md$"; then
        echo "wing_dsom_core|hall_events|room_ledger"
        return
    fi

    # Tooling, CI workflows, scripts, tests, and build/lint configs
    if echo "$filepath" | grep -qE "^(tools|scripts|tests|\.github)/|^(package(-lock)?\.json|pyproject\.toml|uv\.lock|\.markdownlint\.json|\.readthedocs\.yaml|render\.yaml)$"; then
        echo "wing_dsom_core|hall_facts|room_tooling"
        return
    fi

    # DSOM Protocol governance, skills, rules, workflows, gateways, templates, references, and docs
    if echo "$filepath" | grep -qE "^(\.agents/(skills|rules|workflows|AGENTS\.md)|docs/|docs-source/|templates/|references/)|^(AGENTS|CLAUDE|README|SUMMARY|START-HERE|LEGAL-NOTICE|SECURITY)\.md$|^(llms\.txt|mkdocs\.yml|plugin\.json|mcp\.json|\.cursorrules)$"; then
        echo "wing_dsom_core|hall_facts|room_dsom_protocol"
        return
    fi

    # Fallback
    echo "wing_dsom_core|hall_discoveries|room_uncategorised"
}

# --- Determine git log range ---
if [ -n "$SINCE_OVERRIDE" ]; then
    if git -C "$REPO_ROOT" rev-parse --verify "${SINCE_OVERRIDE}^{commit}" >/dev/null 2>&1; then
        echo -e "${YELLOW}🔍 Custom range: scanning commits since ${SINCE_OVERRIDE}...${NC}"
        GIT_LOG_ARGS="${SINCE_OVERRIDE}..HEAD"
        SINCE_LABEL="$SINCE_OVERRIDE"
    else
        echo -e "${YELLOW}🔍 Custom date range: scanning commits since ${SINCE_OVERRIDE}...${NC}"
        GIT_LOG_ARGS="--since=${SINCE_OVERRIDE}"
        SINCE_LABEL="$SINCE_OVERRIDE"
    fi
elif [ "$MODE" = "backfill" ]; then
    echo -e "${YELLOW}📚 Backfill mode: scanning FULL git history...${NC}"
    GIT_LOG_ARGS=""
    SINCE_LABEL="the beginning of the project"
else
    if [ -f "$MARKER_FILE" ]; then
        LAST_HASH=$(cat "$MARKER_FILE" | tr -d '[:space:]')
        if [[ $LAST_HASH =~ ^[0-9a-f]{40}$ ]]; then
            echo -e "${YELLOW}🔍 EOD mode: scanning commits since last sync (${LAST_HASH:0:7})...${NC}"
            GIT_LOG_ARGS="${LAST_HASH}..HEAD"
            SINCE_LABEL="$LAST_HASH"
        else
            echo -e "${YELLOW}⚠️  Marker file contains invalid hash. Running full scan...${NC}"
            GIT_LOG_ARGS=""
            SINCE_LABEL="re-initialisation"
        fi
    else
        echo -e "${YELLOW}⚠️  No sync marker found. Running full scan for first-time setup...${NC}"
        GIT_LOG_ARGS=""
        SINCE_LABEL="the beginning (first run)"
    fi
fi

echo ""

# --- Collect git log ---
COMMIT_LOG=$(git -C "$REPO_ROOT" log $GIT_LOG_ARGS \
    --pretty=format:"%H|%as|%s" \
    --name-only \
    --diff-filter=ACMR \
    2>/dev/null || true)

if [ -z "$COMMIT_LOG" ]; then
    echo -e "${GREEN}✅ No new commits to process since ${SINCE_LABEL}.${NC}"
    echo -e "   The Palace is already up to date."
    exit 0
fi

CURRENT_HEAD=$(git -C "$REPO_ROOT" rev-parse HEAD)

# --- Parse commits and build proposal ---
echo -e "${CYAN}📝 Building Palace Update Proposal...${NC}"

{
    echo "---"
    echo "okf_version: 0.2"
    echo "type: spatial_manifest"
    echo "title: \"🏛️ Palace Update Proposal ($DATE_STAMP)\""
    echo "timestamp: \"$ISO_TIMESTAMP\""
    echo "description: \"Automated Palace room sync proposal generated during EOD ritual.\""
    echo "topics: [\"dsom\", \"palace-sync\", \"spatial-memory\", \"proposal\", \"okf\"]"
    echo "resource: \"/.agents/brain/$(basename "$PROPOSAL_FILE")\""
    echo "sources: [{author: \"Harisfazillah Jamel (LinuxMalaysia)\", id: palace-registry, resource: \"/.agents/brain/palace_registry.md\", title: \"Palace Registry: Sovereign Retrieval Map\", type: architecture_concept, url: \"https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/.agents/brain/palace_registry.md\"}]"
    echo "status: draft"
    echo "generated: {by: \"tools/palace-sync.sh\", timestamp: \"$ISO_TIMESTAMP\"}"
    echo "stale_after: \"$DATE_STAMP\""
    echo "spec_version: \"0.2\""
    echo "concept_id: palace_update_proposal_${TIME_STAMP//-/_}"
    echo "verified: false"
    echo "---"
    echo "# 🏛️ Palace Update Proposal"
    echo ""
    echo "> **Generated:** $TIME_STAMP  "
    echo "> **Mode:** $(echo $MODE | tr '[:lower:]' '[:upper:]')  "
    echo "> **Scope:** Commits since $SINCE_LABEL  "
    echo "> **Status:** PENDING AI REVIEW — Do not commit until closets are updated."
    echo ""
    echo "---"
    echo ""
    echo "## 📋 Instructions for AI"
    echo ""
    echo "For each entry below:"
    echo "1. Read the **Commit Subject** and **Files Changed**."
    echo "2. Navigate to the **Target Closet** path listed."
    echo "3. Add a concise, high-density entry to that closet's knowledge summary."
    echo "4. Cross-link back to this proposal file's date for audit trail."
    echo "5. Update \`palace_registry.md\` if a new Room was created."
    echo ""
    echo "---"
    echo ""
} > "$PROPOSAL_FILE"

# --- Process each commit ---
declare -A ROOM_COMMITS  # associative array: room -> list of commits

CURRENT_HASH=""
CURRENT_DATE=""
CURRENT_MSG=""
CURRENT_FILES=()

process_commit() {
    if [ -z "$CURRENT_HASH" ]; then return; fi

    declare -A ROOMS_SEEN

    for f in "${CURRENT_FILES[@]}"; do
        MAPPING=$(map_path_to_room "$f")
        IFS='|' read -r wing hall room <<< "$MAPPING"
        ROOM_KEY="$wing/$hall/$room"

        if [ -z "${ROOMS_SEEN[$ROOM_KEY]+x}" ]; then
            ROOMS_SEEN[$ROOM_KEY]=1
            ROOM_COMMITS["$ROOM_KEY"]+="### \`${CURRENT_HASH:0:7}\` — $CURRENT_DATE\n"
            ROOM_COMMITS["$ROOM_KEY"]+="**Subject:** $CURRENT_MSG\n"
            ROOM_COMMITS["$ROOM_KEY"]+="**Files:** "
        fi

        ROOM_COMMITS["$ROOM_KEY"]+=" \`$f\`"
    done

    for ROOM_KEY in "${!ROOMS_SEEN[@]}"; do
        IFS='/' read -r wing hall room <<< "$ROOM_KEY"
        CLOSET_PATH="wings/$wing/$hall/$room/closet.md"
        ROOM_COMMITS["$ROOM_KEY"]+="\n**Target Closet:** \`.agents/brain/$CLOSET_PATH\`\n\n"
    done
}

while IFS= read -r line; do
    # Detect commit line (hash|date|message)
    if echo "$line" | grep -qE "^[0-9a-f]{40}\|"; then
        process_commit
        CURRENT_HASH=$(echo "$line" | cut -d'|' -f1)
        CURRENT_DATE=$(echo "$line" | cut -d'|' -f2)
        CURRENT_MSG=$(echo "$line" | cut -d'|' -f3-)
        CURRENT_FILES=()
    elif [ -n "$line" ]; then
        CURRENT_FILES+=("$line")
    fi
done <<< "$COMMIT_LOG"
process_commit  # process last commit

# --- Write grouped output to proposal ---
if [ ${#ROOM_COMMITS[@]} -eq 0 ]; then
    echo "*(No file changes detected in the commit range.)*" >> "$PROPOSAL_FILE"
else
    for ROOM_KEY in $(echo "${!ROOM_COMMITS[@]}" | tr ' ' '\n' | sort); do
        IFS='/' read -r wing hall room <<< "$ROOM_KEY"
        {
            echo "## 🚪 Room: \`$room\`"
            echo "> **Wing:** \`$wing\` | **Hall:** \`$hall\`"
            echo ""
            echo -e "${ROOM_COMMITS[$ROOM_KEY]}"
            echo "---"
            echo ""
        } >> "$PROPOSAL_FILE"
    done
fi

# --- Append AI handshake instructions ---
{
    echo ""
    echo "## ✅ Post-Review Checklist"
    echo ""
    echo "- [ ] All closets updated with new knowledge"
    echo "- [ ] \`palace_registry.md\` updated if new Rooms were created"
    echo "- [ ] This proposal file committed to Git alongside closet updates"
    echo ""
    echo "---"
    echo "*Generated by palace-sync.sh $VERSION | DSOM Protocol v11.0*"
    echo ""
    echo "---"
    echo "*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | $DATE_STAMP*"
    echo "*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*"
} >> "$PROPOSAL_FILE"

# --- Update sync marker ---
if [ -z "$OUTPUT_OVERRIDE" ]; then
    echo "$CURRENT_HEAD" > "$MARKER_FILE"
fi

# --- Summary ---
ROOM_COUNT=${#ROOM_COMMITS[@]}
echo ""
echo -e "${GREEN}======================================================================"
echo -e "  ✅ Palace Update Proposal generated."
echo -e "======================================================================"
echo -e "  📄 File:  $(basename $PROPOSAL_FILE)"
echo -e "  🚪 Rooms: $ROOM_COUNT Rooms affected"
echo -e "  📍 Path:  $PROPOSAL_FILE"
echo -e ""
echo -e "  NEXT STEP: Ask your AI to review this proposal and update"
echo -e "  the corresponding closet.md files in .agents/brain/wings/"
echo -e "======================================================================${NC}"
echo ""
