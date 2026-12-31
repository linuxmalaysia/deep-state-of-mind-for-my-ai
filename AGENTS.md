---
okf_version: 0.2
type: documentation
title: "The Agent Registry & DSOM Gateway"
timestamp: "2026-08-08T12:00:00Z"
description: "Sovereign root gateway redirecting AI agents to the full rulebook in .agents/AGENTS.md and spatial memory in .agents/brain/."
topics: ["dsom", "documentation", "gateway"]
resource: "file:///AGENTS.md"
sources:
  - id: dsom-core-spec
    title: "Deep State of Mind (DSOM) Governance Architecture"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"
    type: architecture_spec
  - id: google-okf-v02-spec
    title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification"
    author: "Google Cloud Platform"
    resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"
    url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"
    type: external_spec
spec_version: "0.2"
concept_id: agents_root_gateway
status: stable
stale_after: "2027-12-24"
generated: {by: "Google Antigravity", timestamp: "2026-12-24T11:00:00Z"}
verified: true
---
# AI Agent Registry & Sovereign Gateway

> **Entry Point:** This root gateway stays under 4 KB so AI platforms never truncate injected rules. Read the full 33-rule constitution in [`.agents/AGENTS.md`](.agents/AGENTS.md) and spatial memory in [`.agents/brain/`](.agents/brain/).

## Mechanical Boot Sequence

1. **Genesis Read:** [`.agents/AGENTS.md`](.agents/AGENTS.md) (33 laws, Cognitive Twin persona, CLI auth, DTS 0.1 output standard).
2. **Memory Restoration:** `.agents/brain/` (`low_tier_llm_onboarding_brief.md` first for fast/smaller models, then `state-antigravity.md`, `task.md`, `walkthrough.md`, `palace_registry.md`, `active_context_manifest.md`). Exclude `jules_pr_history.md` from boot reads.
3. **Master Onboarding Map:** [`START-HERE.md`](START-HERE.md) (26 entry points and Diátaxis compass).

## Core Principles

| Principle | Description |
| :--- | :--- |
| **Zero-Global / Spatial Memory** | No global state. Operational memory lives in `.agents/brain/`. |
| **Open Knowledge Format (OKF)** | All `.md` files use BOM-free OKF v0.2 frontmatter with `topics:` immediately after `description:`. |
| **Atomic Git Commits** | Stage files explicitly and commit one logical unit at a time. Never run `git commit -am`. |
| **Omni-Documentation Sync** | New governance documents must be registered in `SUMMARY.md` (for GitBook navigation), `mkdocs.yml` (for MkDocs/GitHub Pages navigation), `START-HERE.md`, and `llms.txt`. |
| **Sovereign Signatures** | Every markdown or readable script modified by an AI must be processed via `dsom-signature-injector`. |
| **Single-Writer Memory (Rule 32)** | Read all ledgers in `.agents/brain/`, write only to your assigned ledger (`state-antigravity.md` for Antigravity). |

## Key Directories

- `.agents/skills/` — OKF-compliant executable skill SOPs (discover via `topics:` metadata).
- `.agents/workflows/` — Multi-agent orchestration workflows (`SUBAGENT-ORCHESTRATION-WORKFLOW.md`).
- `docs/` — Sovereign Markdown Palace (Diátaxis quadrants and `docs/governance/`).
- `tools/` — Cross-platform ritual scripts (`.sh`/`.ps1`), FastMCP server (`tools/mcp/server.py`), and validators.
- `openwiki/` — Optional just-in-time generated evidence index (do not hand-edit).

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
