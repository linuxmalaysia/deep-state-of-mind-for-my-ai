---
okf_version: 0.2
type: documentation
title: "Reference: mcp_server.md"
timestamp: "2026-12-31T00:30:00Z"
description: "Reference documentation for the consolidated DSOM FastMCP server (tools/mcp/server.py), including Rule 33 Codemode structured JSON tools."
topics: ["dsom", "reference", "mcp", "fastmcp", "codemode"]
resource: "/docs/reference/mcp_server.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", title: "Deep State of Mind (DSOM) Governance Architecture", type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"}, {author: Google Cloud Platform, id: google-okf-v02-spec, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", type: external_spec, url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"}]
status: stable
generated: {by: Google Antigravity, timestamp: "2026-12-31T00:30:00Z"}
stale_after: "2027-12-31"
spec_version: "0.2"
concept_id: mcp_server
verified: true
---
# tools/mcp/server.py reference

FastMCP Model Context Protocol (MCP) server implementation for the DSOM Palace.

## Description

The `server.py` utility exposes the Sovereign Markdown Palace, active brain assets, and local OpenWiki knowledge indexes directly to AI clients. It serves context via standard JSON-RPC over `stdio`.

## Script path

`tools/mcp/server.py`

## CLI signature

```bash
uv run tools/mcp/server.py

```

## Environment variables

- **DSOM_ROOT:** Overrides project base directory path. Defaults to parent of script path.

## Resources exposed

AI clients can subscribe to and read these standardised read-only streams:
- **dsom://brain/state:** Output of condensed system state `current_state.dsom`.
- **dsom://brain/task:** Real-time session checklists inside `.agents/brain/task.md`.
- **dsom://brain/walkthrough:** Episodic session walkthrough records.
- **dsom://governance/agents:** Complete 33 Sovereign AI constitutional rules.
- **dsom://openwiki/skeleton:** Subsystem structural hierarchy ranking file.
- **dsom://openwiki/quickstart:** Interactive routing table and system entry-points.

## Tools registered

AI clients can execute these tools dynamically:

- **discover_tools(query):** Progressive fixed-schema JSON tool catalogue for Codemode harnesses (Rule 33).
- **query_palace_structured(query, scope, limit):** Schema-consistent JSON search over `docs`, `brain`, and `openwiki` returning an invariant envelope across all batch sizes (`0..50` items).
- **search_palace(query):** Text search across `docs/` Markdown files.
- **search_brain(query, limit):** Direct text search over `.agents/brain/` persistent long-term AI memory files (`.md`, `.dsom`, `.txt`).
- **qmd_search(query, collection, mode, limit):** On-device hybrid vector/lexical search with QMD across project collections (`<proj>-brain`, `<proj>-docs`, `<proj>-agents`).
- **search_openwiki(query):** Sub-millisecond OKF metadata search.
- **search_code_snippets(query, limit):** Actionable code snippet lookup over `references/llms-from-context7.txt`.
- **fetch_context7_stream(tokens, return_offline_sample):** Retrieves URL pointers to external pre-indexed token streams or local offline preview.
- **write_palace_document(relative_path, markdown_content):** Guarded Markdown write protected by `credential_guardian.py` and OKF guardrails.
- **run_council(topic, context, output_path, mode, triad):** Deterministic multi-persona Council of High Intelligence deliberation.

## Dependencies

- **mcp[cli]:** Model Context Protocol Python library.
- **fastmcp:** Modern FastMCP helper wrapper.
- **pyyaml:** YAML loader configuration parser.


---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
