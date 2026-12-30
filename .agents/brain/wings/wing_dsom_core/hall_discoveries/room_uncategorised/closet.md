---
okf_version: 0.2
type: discovery_log
title: Uncategorised Discoveries
timestamp: "2026-06-19T14:00:00Z"
description: Distilled knowledge for Uncategorised Discoveries
topics: ["dsom", "documentation"]
resource: "/.agents/brain/wings/wing_dsom_core/hall_discoveries/room_uncategorised/closet.md"
sources: [{id: dsom-core-spec, title: "Deep State of Mind (DSOM) Governance Architecture", author: "Harisfazillah Jamel (LinuxMalaysia)", resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", type: architecture_spec}, {id: google-okf-v02-spec, title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", author: Google Cloud Platform, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", type: external_spec}]
status: stable
generated: {by: Google Antigravity, timestamp: "2026-12-31T00:00:00Z"}
stale_after: "2027-12-31"
spec_version: "0.2"
concept_id: room_uncategorised
verified: true
---
# 🚪 Closet: Room Uncategorised (The Discovery Hall)

This closet captures commits that did not map to a core Palace Room — primarily governance scaffolding, PDF builds, GitBook infrastructure, and `.github/` configurations.

---

## 🗂️ Categories of Uncategorised Commits

### 📄 Sovereign Book PDF Builds
- `build_sovereign_book.sh` evolved through v2.2→v3.11.
- Final stable build: `DSOM_Sovereign_Brain_20260129_0634.pdf` (LuaLaTeX, Noto Color Emoji).
- Key fix: LuaLaTeX chosen over XeLaTeX for emoji stability.
- Metadata neutralised to bypass AI content filter false positives.

### 🏛️ GitBook & Documentation Infrastructure
- `book.json` / `book.toml` initialised for GitBook publishing.
- `.gitbook.yaml` configured for cloud and local sync.
- `SUMMARY.md` continuously updated to index all 19+ artifacts.
- `mkdocs.yml` added for MkDocs multi-platform publishing.
- `tools-and-automation/` markdown docs created for GitBook integration.

### 🔒 .github/ Governance
- `copilot-instructions.md` enforces UK English and brain artifact references.
- `.github/prompts/dsom-reanimate.prompt.md` — workspace-level SOD trigger.
- `ISSUE_TEMPLATE/` bug report and feature request forms established.
- `PULL_REQUEST_TEMPLATE.md` requiring DSOM CRISP compliance.

### ⚙️ Ansible Config
- `ansible.cfg` — `result_format=yaml` + `stdout_callback=default` (fixed deprecated `yaml` callback for ansible-core 2.13+).
- `2026-04-05`: Deprecated YAML callback replaced. Phase: Ansible Environment Bootstrap/v6.2.0.

### ⚠️ Uncategorisation Law
> Items here should be reviewed periodically. If a pattern emerges (e.g., 3+ commits in one category), promote it to a dedicated Room.

---
## 🔗 Retrieval Reference
- **Backfill Proposal:** `.agents/brain/palace_update_proposal_2026-04-08_1214.md` (room_uncategorised section)

---
*Last Refined: 2026-04-08 | Backfill: Full History | Hall: hall_discoveries | Wing: wing_dsom_core*

- [2026-07-27] Added dsom-state-sync skill.
- [2026-07-27] Added Rule 24 Defensive Credential Handling Mandate.
- [2026-07-27] Implemented automated PR state sync via Semantic Compaction (action_update_dsom.py).
- [2026-08-02] GitHub Pages Alignment: Updated documentation references from GitBook to GitHub Pages. Cross-ref: palace_update_proposal_2026-08-02_0048.md (b5f42ae).
- [2026-12-31] Upgraded frontmatter to full OKF v0.2 compliance and added sovereign signature.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
