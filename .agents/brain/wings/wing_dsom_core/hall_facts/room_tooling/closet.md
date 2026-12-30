---
okf_version: 0.2
type: tooling_registry
title: Tooling Registry
timestamp: "2026-06-19T14:00:00Z"
description: Distilled knowledge for Tooling Registry
topics: ["dsom", "documentation"]
resource: "/.agents/brain/wings/wing_dsom_core/hall_facts/room_tooling/closet.md"
sources: [{id: dsom-core-spec, title: "Deep State of Mind (DSOM) Governance Architecture", author: "Harisfazillah Jamel (LinuxMalaysia)", resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", type: architecture_spec}, {id: google-okf-v02-spec, title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", author: Google Cloud Platform, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", type: external_spec}]
status: stable
generated: {by: Google Antigravity, timestamp: "2026-12-31T00:00:00Z"}
stale_after: "2027-12-31"
spec_version: "0.2"
concept_id: room_tooling
verified: true
---
# 🚪 Closet: Room Tooling (The Workshop)

This closet documents the **Sovereign Toolchain** — all scripts that operationalize the DSOM protocol on Linux and Windows.

---

## 🛠️ Tool Inventory & Evolution

| Tool | Current Version | Platform | Purpose |
|---|---|---|---|
| `reanimate.sh/.ps1` | v2.2 / v2.0 | Bash/PS | Generates SOD manifest including Palace Registry [14] |
| `hibernation.sh/.ps1` | v2.1 / v2.0 | Bash/PS | EOD Sovereign Save with Palace Spatial Reflection |
| `palace-sync.sh/.ps1` | v1.0 | Bash/PS | Maps git commits → Palace Rooms, generates proposals |
| `reanimate-claude.sh/.ps1` | v2.0 | Bash/PS | 9-section manifest for Claude.ai handover |
| `audit-pre-flight.sh/.ps1` | v5.0 | Bash/PS | Pre-session environment integrity check |
| `git-ritual.sh/.ps1` | v1.0 | Bash/PS | SOD/EOD atomic commit helper |
| `check-usage.sh` / `CheckUsage.ps1` | v8.6 | Bash/PS | Token usage estimator with age column |
| `privacy-guardian.sh/.ps1` | v1.0 | Bash/PS | Blocks secrets/PII from manifests |
| `init-brain.sh/.ps1` | v1.0 | Bash/PS | Initialises `.agents/brain/` scaffold |
| `template-reset.sh/.ps1` | v1.0 | Bash/PS | Project scaffolding reset |
| `build_sovereign_book.sh` | v3.11 | Bash | LuaLaTeX PDF generator for the Sovereign Brain |
| `setup-dsom-control-node.sh` | v1.0 | Bash | Linux control node provisioner |
| `checkpoint.sh/.ps1` | v1.0 | Bash/PS | Mid-task rapid save automation |
| `sod-palace.sh/.ps1` | v1.0 | Bash/PS | SOD Ritual automation |
| `eod-palace.sh/.ps1` | v1.0 | Bash/PS | EOD Ritual automation |
| `dsom-onboard.sh/.ps1` | v1.0 | Bash/PS | Repository adoption/grafting engine |
| `openwiki_emulator.py` | v1.0 | Python | Native zero-dependency OpenWiki compiler & self-healing Mermaid validator |
| `generate_sitemaps.py` | v1.0 | Python | Automated sitemap & SEO asset generation (GitHub Pages, Read the Docs, GitBook) |
| `server.py` | v1.0 | Python | Native FastMCP Model Context Protocol server for Sovereign Markdown Palace |

## 📚 Documentation (The Encyclopedia)

The following high-fidelity guides are stored in `docs/tools/`:

- `HOWTO-SOD-PALACE.md` | `HOWTO-EOD-PALACE.md` | `HOWTO-PALACE-SYNC.md`
- `HOWTO-CHECKPOINT.md` | `HOWTO-GIT-RITUAL.md` | `HOWTO-HIBERNATION.md`
- `HOWTO-REANIMATE.md` | `HOWTO-REANIMATE-CLAUDE.md` | `HOWTO-AUDIT-PRE-FLIGHT.md`
- `HOWTO-PRIVACY-GUARDIAN.md` | `HOWTO-INIT-BRAIN.md` | `HOWTO-DSOM-ONBOARD.md`
- `HOWTO-TEMPLATE-RESET.md` | `HOWTO-SETUP-WSL-ALMALINUX.md` | `HOWTO-SETUP-DSOM-CONTROL-NODE.md`
- `HOWTO-CHECKUSAGE.md` | `HOWTO-CHECKUSAGE-LINUX.md` | `HOWTO-BUILD-SOVEREIGN-BOOK.md`
- `HOWTO-GENERATE-WALKTHROUGH.md`
- `HOWTO-OPENWIKI.md` | `HOWTO-MCP-SERVER.md`

## 🗝️ Key Design Laws

- **No blind `git add .`** — All tools use selective staging (`git add -u`).
- **Bash-first:** Every tool has a Linux bash version. PowerShell provides Windows parity.
- **Python-first and Zero-Binary (Rule 16 & Rule 27):** Core compiling and schema operations must be written in pure Python using `uv run` to ensure complete, zero-binary cross-platform portability.
- **Standalone Documents:** One feature per document for maximum AI/Human density.
- **Palace-aware (v2.1+):** `hibernation.sh` triggers `palace-sync.sh` before the Sovereign Save.
- **`set -euo pipefail`** enforced in all bash scripts since v6.1.

## 📅 Evolution Timeline

- `2026-01-07`: `init-brain.sh`, `audit-pre-flight.sh`, `reanimate.sh` v1.4 initialised.
- `2026-01-08`: `privacy-guardian.sh`, `template-reset.sh` added.
- `2026-01-11`: Claude.ai support via `reanimate-claude.sh`.
- `2026-01-16`: Full Windows PowerShell parity for all tools. `set -e` injected. `hibernation.sh` v1.0.
- `2026-03-09`: `git-ritual.sh/.ps1` added. `audit-pre-flight` v5.0.
- `2026-03-10`: `CheckUsage.ps1` v8.0→v8.6 — age column, accurate token estimate, ASCII-safe.
- `2026-03-24`: `check-usage.sh` bash version added.
- `2026-03-29`: `hibernation.sh/.ps1` → v2.0, `reanimate.sh/.ps1` → v2.1/v2.0, `reanimate-claude` → v2.0.
- `2026-04-08`: **The Great Documentation Sprint.** `palace-sync.sh/.ps1` v1.0, `checkpoint.ps1`, `sod-palace.ps1`, `eod-palace.ps1` added. 18 HOWTO guides generated.
- `2026-08-05`: **MCP Server Release.** FastMCP server implemented in `tools/mcp/server.py`.
- `2026-08-09`: **OpenWiki Zero-Binary Release.** Node-based openwiki replaced with native Python emulator `tools/openwiki_emulator.py`.

---

## 🧭 Distilled Jules Turndown Lessons (2026-12-31)

- **Relative Documentation Links:** Replace absolute GitHub URLs in `mkdocs.yml` and docs with relative paths to keep MkDocs and Render builds warning-free (Jules sessions `953684032961260099` and `2765033707433388428`, `2026-08-06`–`14`).
- **Render Blueprint Preference:** Manage Render static sites declaratively through `render.yaml` Blueprint config (Jules session `953684032961260099`, `2026-08-06`).
- **Toolchain Milestones (Aug–Dec 2026):** Added `tools/guardrails-ai-dsom/`, `tools/build_mintlify_mdx.py`, `scripts/sync_docs.py`, `tools/fetch_context7_snapshot.py`, `tools/council_emulator.py`, `tools/verify_dsom_okf.py`, `tools/mcp/credential_guardian.py`, `tools/analytics/budget_executor_reference.py`, `tools/analytics/attest_budget_reference.py`, and upgraded `palace-sync` to v2.0.

---

## 🔗 Retrieval Reference

- **Tooling History in Drawer:** [CHANGELOG.md](../../../../../../CHANGELOG.md)
- **Tool Encyclopedia:** [docs/tools/](../../../../../../docs/tools/)
- **Backfill Proposal:** `.agents/brain/palace_update_proposal_2026-04-08_1214.md`

---
*Last Refined: 2026-08-12 | Backfill: Full History | Hall: hall_facts | Wing: wing_dsom_core*

- [2026-08-02] GitHub Pages Alignment: Tool scripts updated (hibernation.sh and others). Cross-ref: palace_update_proposal_2026-08-02_0048.md (b5f42ae).
- [2026-08-12] Added sitemap, openwiki emulator, and MCP server tools to the Tooling Registry.
- [2026-12-31] Distilled Jules turndown lessons (relative doc links and Render Blueprint preference), summarised Aug–Dec 2026 tooling milestones, replaced Windows-only links with verified relative paths, and upgraded frontmatter to full OKF v0.2.
- [2026-12-31] Added Codemode-ready structured JSON MCP tools (`discover_tools`, `query_palace_structured`) to `tools/mcp/server.py`, upgraded `tools/dsom-onboard.sh` and `playbooks/dsom/onboard-dsom.yml` to lean v0.2 zero-network onboarding, and aligned `.markdownlint.json` with OKF.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
