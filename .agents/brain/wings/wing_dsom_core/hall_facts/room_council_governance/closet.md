---
okf_version: 0.2
type: governance_concept
title: "Council Governance"
timestamp: "2026-12-13T13:40:00Z"
description: "Distilled knowledge for the Council of High Intelligence: adoption, zero-binary emulator, FastMCP binding, and the Harisfazillah Jamel persona."
topics: ["council", "deliberation", "persona", "governance", "dsom"]
resource: "/.agents/brain/wings/wing_dsom_core/hall_facts/room_council_governance/closet.md"
sources:
  - id: council-adoption-proposal
    title: "Council of High Intelligence DSOM Adoption Proposal"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/docs/governance/COUNCIL-OF-HIGH-INTELLIGENCE-DSOM-ADOPTION-PROPOSAL.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/COUNCIL-OF-HIGH-INTELLIGENCE-DSOM-ADOPTION-PROPOSAL.md"
    type: architecture_spec
  - id: council-persona-harisfazillah
    title: "Council Persona Specification: Harisfazillah Jamel"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/docs/reference/COUNCIL-PERSONA-HARISFAZILLAH-JAMEL.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/reference/COUNCIL-PERSONA-HARISFAZILLAH-JAMEL.md"
    type: reference
spec_version: "0.2"
concept_id: room_council_governance
status: stable
stale_after: "2027-06-13"
generated: {by: "Google Antigravity", timestamp: "2026-12-13T13:40:00Z"}
verified: false
---
# 🚪 Closet: Room Council Governance (The Deliberation Chamber)

This closet holds the distilled knowledge for the **Council of High Intelligence**: multi-persona deliberation that produces Council Decision Records (CDRs) for architectural choices.

---

## 🏛️ What the Council Is

- A deliberation framework of analytical persona lenses mapped to the Tri-Phasic Mind (Active, Twilight, Deep).
- Output is a **CDR** with OKF v0.2 frontmatter and evidence tags: `[FACT]`, `[INFERENCE]`, `[ASSUMPTION]`.
- CDRs carry a *simulated deliberation* disclaimer: the emulator applies deterministic persona rules and does not call live models.

## ⚙️ Implementation

| Component | Path | Notes |
|:---|:---|:---|
| Zero-binary emulator (Rule 27) | `tools/council_emulator.py` | Modes: `quick`, `full`, `duo`, `triad`. Cached evaluation, bypassed for oversized input (PR #112). |
| FastMCP tool | `run_council` in `tools/mcp/server.py` | Path traversal and containment guards on `output_path`. |
| Skill | `.agents/skills/council-of-high-intelligence/SKILL.md` | Member roster and triad definitions. |
| Persona prompt | `.agents/skills/council-of-high-intelligence/agents/council-harisfazillah.md` | Portable agent prompt for the owner persona. |
| Tests | `tests/test_council_emulator.py` | Mode validation, triad precedence, CDR format. |

## 🔺 Triads

- **Generic:** `architecture`, `security`, `shipping`, `risk`.
- **Owner domains (added 2026-11-05):** `sovereignty`, `enterprise-infrastructure`, `public-sector-tech`.
- An explicit triad takes precedence over topic-keyword matching.

## 📅 Evolution Timeline

- `2026-09-19`: Adoption proposal authored (Entry Point 24).
- `2026-09-19`: Emulator CLI and `run_council` MCP tool (PR #100).
- `2026-11-05`: Harisfazillah Jamel inducted as a permanent Council member, with the three owner-domain triads.
- `2026-11-11` (PR #112, merged): Evaluation caching with normalised inputs; bypass for oversized topic, context, and YAML metadata.

---

## 🔗 Retrieval Reference (The Drawer)

- **Chronological Drawer:** [walkthrough.md](../../../../walkthrough.md) (2026-09-19 session anchors).
- **PR Ledger:** [jules_pr_history.md](../../../../jules_pr_history.md) (entries 13 and 18).
- **Proposal:** `.agents/brain/palace_update_proposal_2026-11-06_0425.md`.

---
*Created: 2026-12-13 | Hall: hall_facts | Wing: wing_dsom_core*


---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-13*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
