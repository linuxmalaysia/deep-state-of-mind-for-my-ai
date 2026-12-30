---
okf_version: 0.2
type: architecture_concept
title: Clean Architecture
timestamp: "2026-06-19T14:00:00Z"
description: Distilled knowledge for Clean Architecture
topics: ["dsom", "brain", "concept"]
resource: "/.agents/brain/wings/wing_dsom_core/hall_facts/room_clean_architecture/closet.md"
sources: [{id: dsom-core-spec, title: "Deep State of Mind (DSOM) Governance Architecture", author: "Harisfazillah Jamel (LinuxMalaysia)", resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", type: architecture_spec}, {id: google-okf-v02-spec, title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", author: Google Cloud Platform, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", type: external_spec}]
status: stable
generated: {by: Google Antigravity, timestamp: "2026-12-31T00:00:00Z"}
stale_after: "2027-12-31"
spec_version: "0.2"
concept_id: room_clean_architecture
verified: true
---
# 🚪 Closet: Room Clean Architecture (The Skeleton)

This closet contains the **distilled architectural truths** for the **DSOM** framework. It enforces the **Inward Dependency Rule** and ensures **Sovereign Portability**.

---

## 🏛️ Layered Separation (Concentric Circles)

1. **Entities (Sovereign Core):** Pure domain logic (e.g., `SitemapNode`). No external awareness.
2. **Use Cases (Interactors):** Orchestration and data flow logic.
3. **Interface Adapters:** Translators (JSON builders, CLI controllers).
4. **Frameworks & Drivers (The Edge):** Volatile tools: Podman, RHEL, SQL, Ansible Playbooks.

---

## ⚖️ The Dependency Law
*   **Source code dependencies MUST only point inwards.** 
*   Outer layers (Drivers) can touch Inner layers (Entities), but **Entities NEVER know about the Drivers**.
*   This ensures that the project remains portable: we can swap Podman for Kubernetes or Python for Node.js without touching the **Entity Truth**.

---

## 🔗 Retrieval Reference (The Drawer)
- **Primary Drawer:** [walkthrough.md:L161-174](../../../../walkthrough.md#L161-L174)
- **Detailed Design:** [walkthrough.md:L225-L230](../../../../walkthrough.md#L225-L230)

---
*Last Refined: 2026-04-08 | Hall: hall_facts | Wing: wing_dsom_core*

- [2026-12-31] Replaced Windows-only file links with verified relative paths, upgraded frontmatter to full OKF v0.2, and added sovereign signature.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
