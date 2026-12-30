---
okf_version: 0.2
type: documentation
title: "DSOM Codemode & Structured MCP Design Standard"
timestamp: "2026-12-31T00:30:00Z"
description: "Governance specification adopting Armin Ronacher's Codemode and Brain-vs-Hands boundary into DSOM: harness-side sandboxed orchestration, CLI-first execution, schema-consistent JSON MCP outputs, progressive tool discovery, and the anti-Codemode-in-Codemode invariant."
topics: ["dsom", "codemode", "mcp", "architecture", "governance", "structured-output"]
resource: "/docs/governance/DSOM-CODEMODE-AND-MCP-DESIGN-STANDARD.md"
sources:
  - id: ronacher-codemode-2026
    title: "What is Codemode"
    author: "Armin Ronacher"
    resource: "https://lucumr.pocoo.org/2026/10/6/codemode/"
    url: "https://lucumr.pocoo.org/2026/10/6/codemode/"
    type: external_article
  - id: cloudflare-code-mode
    title: "Code Mode"
    author: "Cloudflare"
    resource: "https://blog.cloudflare.com/code-mode/"
    url: "https://blog.cloudflare.com/code-mode/"
    type: external_article
  - id: dsom-mcp-architecture
    title: "DSOM-MCP-ARCHITECTURE.md — Model Context Protocol Native Server"
    author: "Harisfazillah Jamel (LinuxMalaysia)"
    resource: "/docs/governance/DSOM-MCP-ARCHITECTURE.md"
    url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-MCP-ARCHITECTURE.md"
    type: architecture_spec
status: stable
generated: {by: "Google Antigravity", timestamp: "2026-12-31T00:30:00Z"}
stale_after: "2027-12-31"
spec_version: "0.2"
concept_id: dsom_codemode_and_mcp_design_standard
verified: true
---
# DSOM Codemode & Structured MCP Design Standard

> **Rule 33 Foundation:** Keep orchestration in the trusted harness ("Brain"), keep deterministic scripts and playbooks in the execution environment ("Hands"), and make every DSOM MCP tool schema-consistent, progressively discoverable, and free of nested code-eval wrappers.

## Why Does DSOM Adopt the Brain-vs-Hands Boundary?

Armin Ronacher's analysis of Codemode ("What is Codemode", 6 October 2026) sharpens an architectural line that aligns directly with DSOM's Three-Pillar model (**AIOps Mind**, **GitOps Record**, **Modular Executor**). Every agentic workflow spans two separate trust zones with distinct filesystems and capabilities:

- **The Brain (Agent Harness):** Runs on the trusted orchestrator host (for example Google Antigravity, Pi, Claude Desktop, or Cursor). It manages the LLM context window, multimodal media injection (`read` / `view_image`), subagent spawning, in-harness classifiers or image models, session transcript storage (`store()`), and sandboxed Codemode execution (such as QuickJS inside WASM with no network, no filesystem, no timers, and bounded RAM).
- **The Hands (Execution Environment):** Runs CLI tools, `uv run` Python scripts, Bash/PowerShell rituals, Ansible playbooks, or sandboxed Linux containers (WSL2, Podman, or Gondolin microVMs). Models compose CLI commands well because reinforcement learning teaches filesystem state transitions (`cmd > file`), and DSOM's Rule 16 and Rule 22 make these scripts idempotent and auditable in Git.

```mermaid
flowchart LR
    subgraph Brain ["Brain (Trusted Agent Harness)"]
        LLM["LLM Context Window"]
        CM["Sandboxed Codemode Runtime (No FS / No Net / Bounded Concurrency)"]
        MEDIA["Native Harness APIs (Multimodal Read, Subagents, Session Store)"]
        LLM <--> CM
        CM --> MEDIA
    end

    subgraph Hands ["Hands (Execution Environment: WSL2 / Podman / Ansible)"]
        CLI["CLI & uv run Rituals"]
        MCP["Consolidated DSOM FastMCP (tools/mcp/server.py)"]
        PALACE["Sovereign Palace (docs/ & .agents/brain/)"]
        CLI --> PALACE
        MCP --> PALACE
    end

    CM -->|"Fixed-Schema JSON-RPC (stdio)"| MCP
    CM -->|"Bounded Shell Tool Calls"| CLI
```

Codemode bridges both sides cleanly. Rather than stuffing 2,000-line intermediate tool outputs into the LLM context window, the Brain writes a small script in its sandbox to probe `5–10` items, fan out bounded concurrent calls (for example max `4` concurrent executions), filter results in code, and return only a compact summary or transcript snapshot to the LLM.

## When Must DSOM Use CLI Scripts vs. Native Harness Tools vs. Codemode?

Selecting the wrong execution layer wastes context tokens or weakens isolation. Follow this routing matrix across DSOM repositories:

| Workload | Authoritative Layer | DSOM Rationale |
| :--- | :--- | :--- |
| Deterministic repo mutations, OKF normalisation, Git rituals, Ansible deploys | **Hands — CLI / `uv run` scripts** | Auditable, idempotent, zero harness lock-in, works offline in WSL2 and Termux (Rules 16, 22, 27). |
| Multimodal image inspection, subagent spawning, in-harness classifiers | **Brain — Native harness tools / Codemode APIs** | Shell pipes (`cat`) cannot inject binary images into LLM protocol frames or coordinate harness-owned subagents. |
| Probe-then-batch fan-out across 10–100 issues, docs, or MCP calls | **Brain — Sandboxed Codemode** | Avoids flooding the LLM context window with intermediate payloads while enforcing Rule 10 byte-capped summaries. |
| Palace search, brain lookup, Council deliberation, progressive tool discovery | **Hands — Consolidated FastMCP (`tools/mcp/server.py`)** | Local zero-network `stdio` server returning fixed-schema JSON envelopes for both direct LLM calls and Codemode scripts. |

## What Are the Four Codemode-Ready MCP Server Design Laws?

Armin Ronacher identifies four concrete failure modes when Codemode harnesses call legacy MCP servers. Every DSOM FastMCP server (`tools/mcp/server.py` and downstream domain servers) must obey all four laws:

1. **Structured JSON Content (`outputSchema` / typed `dict`):** Expose machine-parseable JSON responses (not only human-formatted ASCII prose) so Codemode scripts parse fields reliably without brittle regex scraping. In `tools/mcp/server.py`, `discover_tools` and `query_palace_structured` return deterministic JSON objects directly.
2. **Schema Consistency Across Batch Sizes:** Never mutate a tool's return schema based on result count or ad-hoc token-saving heuristics. If a `5`-item probe returns `{"ok": true, "count": 5, "truncated": false, "items": [...], "error": null}`, a `50`-item batch or `0`-item miss must return the exact same top-level and item keys. Changing shape under load breaks probe-then-batch Codemode scripts silently.
3. **Composable Progressive Tool Discovery:** Codemode harnesses often hide MCP tool schemas from the initial system prompt to save context tokens. DSOM MCP servers must provide a lightweight `discover_tools(query="")` tool returning a fixed-shape catalogue of available tool names, categories, summaries, mutability flags, and structured-output support.
4. **No Codemode-in-Codemode Inside MCP Servers:** Never expose an arbitrary `execute(code="...")` or `eval` meta-tool inside a DSOM MCP server. Nesting a code-execution runtime inside MCP forces double JSON escaping, confuses smaller models, prevents inner scripts from calling outer harness tools, and widens the execution attack surface. Let the outer harness own Codemode; keep MCP tools narrow, typed, and composable.

## How Does DSOM Handle Binary Payloads and Codemode Durability Limits?

Codemode is not a universal replacement for durable operational automation, and DSOM enforces two explicit boundary rules:

- **No Large Binary Blobs Over MCP JSON-RPC:** MCP does not transport large binaries efficiently. Pass verified relative file paths inside the repository or workspace (never raw base64 payloads or unsafe `..` traversal paths) so the harness can load images natively (`read` / `view_image`) or hand files to local CLI tools.
- **Idempotent Durability Stays in GitOps and Ansible:** Ephemeral Codemode loops lack built-in crash-recovery checkpoints today (a gap Ronacher notes may eventually require durable workflow snapshots or deterministic languages like Starlark). Therefore, Codemode is ideal for read-heavy triage, classification, search fan-out, and synthesis, while state-changing deployments and multi-step mutations must still execute through idempotent `uv run` scripts, Ansible playbooks, and atomic Git commits (Rules 4 and 22).

## How Does `tools/mcp/server.py` Implement This Standard Today?

The upstream DSOM FastMCP server ([tools/mcp/server.py](../../tools/mcp/server.py)) preserves backwards compatibility for existing plain-text tools while adding two Codemode-native structured JSON tools:

- **`discover_tools(query: str = "") -> dict`:** Returns `{"ok": true, "server": "DSOM-Palace-Server", "protocol": "dsom-codemode-v1", "query": "...", "count": N, "truncated": false, "tools": [...], "error": null}` for progressive discovery without bloating the initial prompt.
- **`query_palace_structured(query: str, scope: str = "all", limit: int = 10) -> dict`:** Queries `docs`, `brain`, `openwiki`, or `all` and guarantees an invariant envelope `{"ok": bool, "scope": str, "query": str, "limit": int, "count": int, "total_matches": int, "truncated": bool, "items": [{"path": str, "source": str, "line": int, "snippet": str}], "error": str | null}` across all result sizes (`0` to `50` items).

### Probe-then-Batch Example (Harness-Side Codemode)

```javascript
// Step 1: Progressive discovery inside the harness Codemode sandbox
const catalogue = await tools.mcp__dsom__discover_tools({ query: "structured" });

// Step 2: Probe 5 items to inspect exact schema
const probe = await tools.mcp__dsom__query_palace_structured({
  query: "okf_version",
  scope: "docs",
  limit: 5,
});

// Step 3: Batch query with guaranteed identical JSON shape
const batch = await tools.mcp__dsom__query_palace_structured({
  query: "okf_version",
  scope: "all",
  limit: 25,
});
return { found: batch.total_matches, sample: batch.items.slice(0, 5).map(i => i.path) };
```

## SOURCES

- [Armin Ronacher, *What is Codemode* (6 October 2026)](https://lucumr.pocoo.org/2026/10/6/codemode/) — Brain-vs-Hands architecture, harness-side Codemode sandboxes, and MCP structured-output requirements.
- [Cloudflare, *Code Mode*](https://blog.cloudflare.com/code-mode/) — Origin of the Codemode terminology and programmatic tool composition pattern.
- [DSOM-MCP-ARCHITECTURE.md](DSOM-MCP-ARCHITECTURE.md) — Native DSOM Model Context Protocol architecture.
- [tools/mcp/README.md](../../tools/mcp/README.md) — Consolidated DSOM FastMCP server reference.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
