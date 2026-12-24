---
okf_version: 0.2
type: documentation
title: DSOM Automated State Sync
timestamp: "2026-07-27T00:00:00Z"
description: "Governance rules for Semantic Compaction via GitHub Actions."
topics: ["compaction", "state", "action", "github"]
resource: "/docs/governance/DSOM-AUTOMATED-STATE-SYNC.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", title: "Deep State of Mind (DSOM) Governance Architecture", type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"}, {author: Google Cloud Platform, id: google-okf-v02-spec, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", type: external_spec, url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"}]
spec_version: "0.2"
---
# DSOM Automated State Sync

> [!NOTE]
> **Legacy Notice (DSOM v0.2):** `current_state.dsom` and `OPENAI_API_KEY` compaction are legacy v0.1 mechanisms superseded by Rule 32 Single-Writer ledgers (`state-*.md`) and provider-agnostic OKF v0.2 workflows.


## 1. Vectorized Memory Tiering

Instead of pushing an entire project history into every prompt, DSOM categorises information into distinct operational layers:
*   **Active Layer**: Houses only the immediate, high-priority variables for the current task.
*   **Compressed Layer**: Stores foundational rules and past decisions as dense, key-value indices (`.agents/brain/current_state.dsom`).
*   **Archival Layer**: Offloads long-term data to the Git history and Sovereign Markdown Palace.

## 2. Semantic Compaction (Token Distillation)

DSOM applies a "distillation loop" using an automated GitHub Action. 
When a Pull Request is merged, `.github/workflows/dsom-pr-sync.yml` triggers `.github/scripts/action_update_dsom.py`.
This script calls an LLM (e.g. OpenAI) to review the PR diff and update `.agents/brain/current_state.dsom` strictly in OKF v0.1 format, eliminating redundant conversational fluff and appending only critical architectural decisions.

## 3. Configuration

- Ensure the `OPENAI_API_KEY` secret is available to the GitHub Action.
- The state is persisted in `.agents/brain/current_state.dsom`.


---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-08-14*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
