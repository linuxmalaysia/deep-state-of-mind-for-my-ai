---
name: sod-palace-sync
version: "1.0.0"
description: "The Reanimation (Start of Day) ritual to load the workspace context and establish the day's tasks."
topics: ["sod", "palace", "sync", "git", "ritual"]
author: "Harisfazillah Jamel (LinuxMalaysia)"
license: "GPL-3.0-or-later"
okf_version: 0.2
type: agent_skill
status: stable
stale_after: "2027-12-31"
title: sod-palace-sync
timestamp: "2026-12-31T06:16:00Z"
resource: "/.agents/skills/sod-palace-sync/SKILL.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", title: "Deep State of Mind (DSOM) Governance Architecture", type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"}, {author: Google Cloud Platform, id: google-okf-v02-spec, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", type: external_spec, url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"}]
spec_version: "0.2"
concept_id: sod_palace_sync
generated: {by: "Google Antigravity", timestamp: "2026-12-31T06:16:00Z"}
verified: true
---
# 🌅 SOD Palace Sync (Reanimation)

## When to use this skill

Use this skill when the user declares "Start of Day" (SOD), "Wake up", "Reanimate", or initiates a new working session.

## Instructions

1. **Low-Tier Fast-Boot (First on Smaller Models):** Read `.agents/brain/low_tier_llm_onboarding_brief.md` first when running on smaller or faster models so anti-drift traps and exact verification commands load in a single `< 4,000`-token read.
2. **Spatial Memory & Anchor Retrieval (Rule 32):** Read `.agents/brain/state-antigravity.md`, `.agents/brain/checkpoint_summary.txt`, the latest `.agents/brain/hibernation-notes-*.txt` (if present), and `.agents/brain/palace_registry.md`. Exclude `.agents/brain/jules_pr_history.md` from boot reads.
3. **Task & Repo Check (Rule 24):** Review `.agents/brain/task.md` (read-only unless authorised by the user), export `GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never`, and check `git status -sb && git log --oneline -n 5`.
4. **Daily Mechanical Ritual (Optional):** Run `bash tools/sod-palace.sh` (Linux/WSL2) or `.\tools\sod-palace.ps1` (Windows) when a full pre-flight sync is requested.
5. **Confirm Reanimation:** State: "Sovereign State Synchronised. Awaiting instructions."

## Architecture & Implementation

If `tools/sod-palace.ps1` or `tools/sod-palace.sh` are missing, agents must reconstruct them with the following logic:

1. **Git Pull:** Perform a `git pull --rebase origin main` to sync local state.
2. **Pre-flight Audit:** Execute `tools/audit-pre-flight.ps1` (or the equivalent Linux checks).
3. **Registry Check:** Check that `.agents/brain/palace_registry.md` exists.
4. **Reanimation Manifest:** Execute `.\tools\reanimate.ps1` to bundle the workspace context into a timestamped `sod_manifest_<date>.txt` file.
5. **Prompt User:** Instruct the human to upload the newly generated manifest and initialise the AI via the DSOM protocol.

*(Note: On Linux/macOS, `sod-palace.sh` wraps `ansible-playbook playbooks/dsom/sod-palace.yml` with `ANSIBLE_NOCOWS=1`.)*

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
