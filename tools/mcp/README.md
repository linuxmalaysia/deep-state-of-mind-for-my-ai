---
okf_version: 0.2
type: reference
title: DSOM Sovereign FastMCP Server Reference
timestamp: "2026-12-31T00:00:00Z"
description: "Reference for the consolidated Pure-Python FastMCP server (tools/mcp/server.py), credential guardian, uv runtime invocation, and downstream split-server boundaries."
topics: ["dsom", "fastmcp", "mcp", "tooling", "security", "uv"]
resource: "/tools/mcp/README.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-upstream-harmonisation-spec, resource: "/docs/governance/DSOM-PROTOCOL-EVOLUTION-AND-UPSTREAM-HARMONISATION-SPECIFICATION.md", title: "Deep State of Mind (DSOM) Protocol Evolution & Upstream Harmonisation Specification", type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-PROTOCOL-EVOLUTION-AND-UPSTREAM-HARMONISATION-SPECIFICATION.md"}]
status: stable
generated: {by: Google Antigravity, timestamp: "2026-12-31T00:00:00Z"}
stale_after: "2027-12-31"
spec_version: "0.2"
concept_id: dsom_fastmcp_server_reference
verified: true
---
# DSOM Sovereign FastMCP Server Reference

Upstream `deep-state-of-mind-for-my-ai` ships a consolidated, zero-Node.js Pure-Python FastMCP server executed via `uv run` (Rule 16 and Rule 27).

## Architectural Decision (Consolidated Upstream vs. Split Field Servers)

- **Upstream baseline (`tools/mcp/server.py`):** Consolidates Sovereign Palace search, brain search, OpenWiki metadata search, Context7 code snippet lookup, local QMD search, deterministic Council deliberation, and guarded writes behind one stdio server declared in `mcp.json`.
- **Credential barrier (`tools/mcp/credential_guardian.py`):** Runs a stdlib secret regex gate on `write_palace_document` even when external validator packages are absent.
- **Codemode-ready structured JSON (Rule 33):** Exposes `discover_tools` and `query_palace_structured` with fixed JSON envelopes across all batch sizes and forbids embedded `eval`/`execute(code=...)` meta-tools. See [DSOM-CODEMODE-AND-MCP-DESIGN-STANDARD.md](../../docs/governance/DSOM-CODEMODE-AND-MCP-DESIGN-STANDARD.md).
- **Downstream optional extensions:** Environment-specific servers that hold client tokens or internal APIs (`gitlab_server.py`, `inferens_council.py`, standalone `qmd_server.py`) live in downstream operational repositories with `chmod 600 .env` secret isolation (Rule 24 and Rule 28).

## Exposed MCP Resources

| Resource URI | Source | Purpose |
| :--- | :--- | :--- |
| `dsom://brain/state` | `.agents/brain/current_state.dsom` | Condensed operational state |
| `dsom://brain/task` | `.agents/brain/task.md` | Active task ledger |
| `dsom://brain/walkthrough` | `.agents/brain/walkthrough.md` | Chronological session anchors |
| `dsom://governance/agents` | `.agents/AGENTS.md` | Core AI rulebook |
| `dsom://openwiki/skeleton` | `openwiki/_skeleton.md` | OpenWiki subsystem skeleton |
| `dsom://openwiki/quickstart` | `openwiki/quickstart.md` | OpenWiki quickstart router |

## Exposed MCP Tools

| Tool | Purpose |
| :--- | :--- |
| `discover_tools` | Progressive fixed-schema JSON tool catalogue for Codemode harnesses (Rule 33) |
| `query_palace_structured` | Schema-consistent JSON search across `docs`, `brain`, and `openwiki` (`0..50` items) |
| `search_palace` | Full-text search across `docs/` |
| `search_brain` | Bounded memory search across `.agents/brain/` |
| `search_openwiki` | Frontmatter metadata search across `openwiki/` |
| `search_code_snippets` | Actionable code snippet retrieval from Context7 indexes |
| `fetch_context7_stream` | Returns Context7 RAG URL or local offline snapshot |
| `write_palace_document` | Guarded Markdown write protected by `credential_guardian.py` |
| `qmd_search` | Hybrid BM25/vector search over local QMD collections |
| `run_council` | Deterministic multi-persona Council of High Intelligence deliberation |

## Quick Start (`uv run`)

Copy `.agents/mcp_config.json.example` into your client MCP config, or test directly via stdio:

```bash
uv run --with fastmcp --with pyyaml --with pydantic python tools/mcp/server.py
```

## Security Invariants (Rule 24)

- Never commit API keys, GitLab tokens, or personal credentials to `.agents/mcp_config.json.example` or `mcp.json`.
- Store downstream secrets only in gitignored `.env` files restricted to `chmod 600`.
- Keep `tools/mcp/server.py` executable without global `pip` installs or `node_modules`.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
