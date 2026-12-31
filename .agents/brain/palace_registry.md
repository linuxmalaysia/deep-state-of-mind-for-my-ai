---
okf_version: 0.2
type: architecture_concept
title: "🏛️ Palace Registry: Sovereign Retrieval Map"
timestamp: "2026-12-31T00:00:00Z"
description: "Spatial index of the Sovereign Markdown Palace: wings, halls, rooms, Single-Writer brain ledgers, and the proposal review queue."
topics: ["dsom", "brain", "concept"]
resource: "/.agents/brain/palace_registry.md"
sources: [{author: Harisfazillah Jamel (LinuxMalaysia), id: dsom-core-spec, resource: /docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md,
  title: Deep State of Mind (DSOM) Governance Architecture, type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"}, {author: Google Cloud Platform, id: google-okf-v02-spec, resource: 'https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md',
  title: Google Cloud Open Knowledge Format (OKF) v0.2 Specification, type: external_spec, url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"}]
spec_version: "0.2"
concept_id: palace_registry
status: stable
stale_after: "2027-12-31"
generated: {by: "Google Antigravity", timestamp: "2026-12-31T00:00:00Z"}
verified: true
---
# 🏛️ Palace Registry: Sovereign Retrieval Map

This registry serves as the index (Open Knowledge Format (OKF) v0.2 compliant) for the AI to "walk" the **Sovereign Markdown Palace**. It defines the wings, halls, and rooms that provide specialised context retrieval beyond the chronological walkthrough. For full documentation on the architecture and rituals, see the [Sovereign Markdown Palace Protocol](../../docs/governance/DIGITAL-SOVEREIGNTY-OPERATIONAL-MODEL-PALACE.md).

---

## 🏗️ Wings & Halls

### 1. `wing_dsom_core`

**The architectural and philosophical engine of the framework.**

| Hall | Content Type | Status |
| :--- | :--- | :--- |
| `hall_facts` | Core Laws, Clean Architecture, CRISP Mandate, Tooling | ACTIVE |
| `hall_events` | Major Phase Milestones, EOD Manifests, Ledger, Brain | ACTIVE |
| `hall_preferences` | Architect Persona, Linguistic Rules | STANDBY |
| `hall_discoveries` | Breakthroughs, uncategorised commits | ACTIVE |

---

## 🚪 Active Rooms

### Wing: `wing_dsom_core` → `hall_facts`

- **Room: `room_clean_architecture`**
  *Path:* `hall_facts/room_clean_architecture/closet.md`
  *Context:* The concentric skeleton of the project (Inward Dependency Rule).

- **Room: `room_crisp_strategy`**
  *Path:* `hall_facts/room_crisp_strategy/closet.md`
  *Context:* The operational filter for all AI interaction (Context/Review/Iteration/Single/Partnership).

- **Room: `room_dsom_protocol`**
  *Path:* `hall_facts/room_dsom_protocol/closet.md`
  *Context:* Core protocol docs — SOD/EOD rituals, RITUAL-OF-TRANSITION, AI-MASTER-PROTOCOL laws, README/SUMMARY evolution, Tri-Phasic Mind model, Council of High Intelligence proposal, and DSOM Protocol Evolution & Upstream Harmonisation Specification.

- **Room: `room_tooling`** *(NEW — Backfill 2026-04-08)*
  *Path:* `hall_facts/room_tooling/closet.md`
  *Context:* Full toolchain evolution from `reanimate.sh` v1.4 (2026-01-08) to `palace-sync` v2.0 (2026-12-31), FastMCP, OpenWiki, Guardrails, and OKF verifiers.

- **Room: `room_council_governance`** *(NEW — 2026-12-13)*
  *Path:* `hall_facts/room_council_governance/closet.md`
  *Context:* Council of High Intelligence: adoption proposal, zero-binary emulator, `run_council` MCP tool, triads, and the Harisfazillah Jamel persona.

---

### Wing: `wing_dsom_core` → `hall_events`

- **Room: `room_sovereign_fabric_v9_8`**
  *Path:* `hall_events/room_sovereign_fabric_v9_8/closet.md`
  *Context:* 19-node Elasticsearch/Kibana fabric + Ansible infrastructure (v6.2.x roles/playbooks).

- **Room: `room_brain_artifacts`** *(NEW — Backfill 2026-04-08)*
  *Path:* `hall_events/room_brain_artifacts/closet.md`
  *Context:* Evolution of `.agents/brain/` — task.md, walkthrough.md, state-antigravity.md, Palace structure, hibernation notes, jules_pr_history.md, and jules_to_antigravity_migration.md.

- **Room: `room_ledger`** *(NEW — Backfill 2026-04-08)*
  *Path:* `hall_events/room_ledger/closet.md`
  *Context:* CHANGELOG.md + HISTORY.md version milestones from v1.0.0 (2025-09-16) to Palace v1.0 (2026-04-08).

---

### Wing: `wing_dsom_core` → `hall_discoveries`

- **Room: `room_uncategorised`** *(NEW — Backfill 2026-04-08)*
  *Path:* `hall_discoveries/room_uncategorised/closet.md`
  *Context:* PDF sovereign books, GitBook/MkDocs infrastructure, .github governance, ansible.cfg fixes.

---

## 🧾 Single-Writer Brain Ledgers (Rule 32)

| Ledger | Writer | Status |
| :--- | :--- | :--- |
| `low_tier_llm_onboarding_brief.md` | Google Antigravity (frontier sync) | ACTIVE (compact anti-drift brief for lower-tier LLMs) |
| `task.md`, `walkthrough.md` | Human lead session | ACTIVE |
| `state-antigravity.md` | Google Antigravity | ACTIVE (created 2026-12-13) |
| `state-openhand.md`, `task-openhand.md`, `walkthrough-openhand.md` | OpenHands | ABSENT (create only when OpenHands joins) |
| `jules_pr_history.md` | Google Jules (via PR branches) | ARCHIVAL (Jules turndown 2026-12-31) |
| `current_state.dsom` | CI (`dsom-pr-sync.yml`) | AUTO-GENERATED |

---

## 📥 Proposal Review Queue

- **Batch Reconciliation (2026-12-31):** All 28 legacy pre-2026-08-21 `palace_update_proposal_*.md` files (`2026-04-08_1214` through `2026-08-21_2200`, excluding already-reviewed `2026-08-02_0048`) are formally reconciled and archived in this registry. Their historical milestones are captured in `walkthrough.md`, `CHANGELOG.md`, `HISTORY.md`, and the updated `wings/` closets. The raw proposal files stay unmodified on disk to preserve historical audit fidelity and pinned regression fixtures (`tests/test_okf_frontmatter_bom_reorder.py`).
- **Hand-Written Record (`2026-11-06_0425`):** Retained as historical Council handover archive; distilled into `room_council_governance/closet.md` on `2026-12-13`.
- **Skipped Windows-Only Proposals (2026-12-31):** Inspected `palace_update_proposal_2026-08-22_2315.md` (33 commits) and `palace_update_proposal_2026-08-23_0755.md` (11 commits) on the read-only Windows mirror (`/mnt/d/Users/LinuxMalaysia/Projects/deep-state-of-mind-for-my-ai/.agents/brain/`). All 44/44 commits are already merged in `main`; both files used `palace-sync.ps1` v1.0 (`topics:` before `description:`, >70% `room_uncategorised`). Import skipped; their milestones are distilled into `room_dsom_protocol/closet.md` and `room_tooling/closet.md`.
- **Routing Upgrade (`palace-sync` v2.0, 2026-12-31):** `tools/palace-sync.sh` and `tools/palace-sync.ps1` now emit full BOM-free OKF v0.2 frontmatter, route `*council*` to `room_council_governance`, target `room_sovereign_fabric_v9_8`, map `.agents/skills/`, `.agents/rules/`, `.agents/workflows/`, `AGENTS.md`, `START-HERE.md`, `llms.txt`, `templates/`, and `references/` to `room_dsom_protocol`, and map `tests/`, `scripts/`, `.github/`, and build configs to `room_tooling`.

---

## 📜 Retrieval Protocol: "Walking the Palace"

1. **Initialise:** AI reads `palace_registry.md` at session start.
2. **Scout:** Identify relevant Wings and Rooms for the current task.
3. **Query:** Load the `closet.md` (summary) for quick context.
4. **Drill Down:** If precision is needed, follow links to the **Chronological Drawer** (`walkthrough.md`).

### Quick-Reference: Task → Room Mapping

| If working on... | Walk to... |
| :--- | :--- |
| Council Deliberation & Personas | `hall_facts/room_council_governance` |
| Governance & Protocol laws | `hall_facts/room_dsom_protocol` |
| Shell scripts & tools | `hall_facts/room_tooling` |
| Architecture decisions | `hall_facts/room_clean_architecture` |
| AI interaction style | `hall_facts/room_crisp_strategy` |
| Elasticsearch/Ansible infra | `hall_events/room_sovereign_fabric_v9_8` |
| Brain files (task/walkthrough) | `hall_events/room_brain_artifacts` |
| Version history | `hall_events/room_ledger` |
| PDF/GitBook/misc | `hall_discoveries/room_uncategorised` |

---
*Last Human Audit: 2026-04-08 | Last AI Reconciliation: 2026-12-31 (Google Antigravity) | Protocol Version: Palace v2.0 | Rooms: 9*

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
