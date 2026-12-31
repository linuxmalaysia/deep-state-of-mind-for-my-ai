---
name: eod-palace-sync
version: "1.0.0"
description: "The Hibernation (End of Day) ritual to externalise memory into the Palace and push to Git."
topics: ["eod", "palace", "sync", "git", "ritual"]
author: "Harisfazillah Jamel (LinuxMalaysia)"
license: "GPL-3.0-or-later"
okf_version: 0.2
type: agent_skill
status: stable
stale_after: "2027-12-31"
title: eod-palace-sync
timestamp: "2026-12-31T06:16:00Z"
resource: "/.agents/skills/eod-palace-sync/SKILL.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", title: "Deep State of Mind (DSOM) Governance Architecture", type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"}, {author: Google Cloud Platform, id: google-okf-v02-spec, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", type: external_spec, url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"}]
spec_version: "0.2"
concept_id: eod_palace_sync
generated: {by: "Google Antigravity", timestamp: "2026-12-31T06:16:00Z"}
verified: true
---
# 🌙 EOD Palace Sync (Hibernation)

## When to use this skill

Use this skill when the user declares "End of Day" (EOD), "Save memory", or requests to update the palace and hibernate the agent.

## Instructions

1. **Project-Scoped Multi-Conversation Audit (Rule 119):** When closing the day across project conversations, query `ListConversations` filtered strictly by the active `projectId` (never inspect unrelated projects). Check every unarchived sibling thread's artifacts and transcripts against `main` even when `RUN_STATUS_IDLE`, and log unmerged carry-overs in `.agents/brain/hibernation-notes-YYYY-MM-DD.txt`.
2. **Walkthrough & Ledger Sync (Rule 32):** Append dated accomplishments, tested commands, and E2E results to `.agents/brain/walkthrough.md` (preserving `# DSOM Native MCP Architecture Complete`), update `.agents/brain/state-antigravity.md` (Antigravity's single-writer ledger), and update `.agents/brain/task.md` (keeping completed `[x]` entries and footer date `>= timestamp`).
3. **Anchor & Low-Tier Brief Refresh:** Update `.agents/brain/checkpoint_summary.txt` with a concise `[MENTAL ANCHOR]`. When major rules, traps, or gates change, refresh `.agents/brain/low_tier_llm_onboarding_brief.md` while keeping it strictly `< 4,000` `cl100k_base` tokens and `0` `markdownlint` errors.
4. **Palace & Triple-Ledger Sync:** Update affected `closet.md` rooms (OKF v0.2) and check `README.md`, `CHANGELOG.md`, and `HISTORY.md` (Rule 8) match completed milestones.
5. **Pre-Push Gates & Defensive GitOps (Rules 4, 7, 24):** Run `sh tools/validate-okf.sh` and `npx --no-install markdownlint` on changed `.md` files. Export `GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never`, stage files explicitly (never `git add .`), commit atomically, rebase on `origin/main`, and push — or run `bash tools/eod-palace.sh` (Linux/WSL2) or `.\tools\eod-palace.ps1` (Windows).
6. **Optional Non-Destructive Archiving:** After pushing, report any older idle conversations in the same `projectId` and offer to archive them (`UpdateConversation` with `archived: true`, never delete, excluding the active thread) only after explicit user confirmation.

## Architecture & Implementation

If `tools/eod-palace.ps1` or `tools/eod-palace.sh` are missing, agents must reconstruct them with the following logic:

1. **Validation:** Check that `.agents/brain/task.md` has completed tasks (`[x]`), and `.agents/brain/walkthrough.md` contains today's `yyyy-MM-dd` anchor.
2. **Summary Verification:** Check that `.agents/brain/checkpoint_summary.txt` exists. If it does not, output a massive terminal warning instructing the user to prompt the AI to generate it.
3. **Palace Sync:** Run `.\tools\palace-sync.ps1` to generate any update proposals.
4. **Staging:** `git add` the core artifacts: `task.md`, `walkthrough.md`, `palace_registry.md`, `checkpoint_summary.txt`, and `implementation_plan.md`.
5. **Commit & Push:** Execute `git commit -m "eod: <contents of checkpoint_summary>"` and `git push origin main`.

*(Note: On Linux/macOS, `eod-palace.sh` wraps `ansible-playbook playbooks/dsom/eod-palace.yml` with `ANSIBLE_NOCOWS=1`.)*

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
