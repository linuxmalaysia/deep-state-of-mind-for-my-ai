---
okf_version: 0.2
type: documentation
title: "Open Knowledge Format (OKF) Adoption Guide: The Foundational Context Engine for DSOM"
timestamp: "2026-08-20T23:00:00Z"
description: "The authoritative guide for human engineers and AI agents to understand, implement, and adopt the Open Knowledge Format (OKF v0.2) within the Deep State of Mind (DSOM) protocol."
topics: ["okf", "dsom", "documentation", "context-engineering", "progressive-disclosure", "llm-wiki"]
resource: "file:///references/OKF-ADOPTION-GUIDE.md"
sources: [{author: Google Cloud Data Analytics Engineering, id: google-okf-v02-spec, resource: 'https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md',
  title: Google Cloud Open Knowledge Format (OKF) v0.2 Specification, type: external_spec}]
spec_version: "0.2"
generated: {at: '2026-10-04T12:00:00Z', by: google-jules}
verified: true
status: stable
stale_after: "2027-10-04T00:00:00Z"
---
# 🌐 Open Knowledge Format (OKF) Adoption Guide: The Foundational Context Engine for DSOM

## Executive Summary & Core Concept

Introduced by Google Cloud’s Data Cloud team in June 2026, the **Open Knowledge Format (OKF)** is an open, vendor-neutral specification designed to resolve the fundamental "context problem" in autonomous AI agent systems.

Historically, AI agents struggle when deployed in real-world software and infrastructure engineering environments because institutional knowledge—such as system runbooks, database schemas, architectural decision records (ADRs), and operational playbooks—is fragmented across disparate wikis, databases, ticketing platforms, and code comments. Traditional Retrieval-Augmented Generation (RAG) attempts to bridge this gap by slicing raw text into floating-point vector embeddings. However, RAG is stateless, computationally expensive, subject to vector collision, and prone to severe attention dilution (the "lost-in-the-middle" phenomenon) within large language model (LLM) context windows.

OKF formalises the **"LLM-wiki" paradigm** into a standardised, Git-native representation. Rather than introducing proprietary runtimes, complex database schemas, or heavy binary SDKs, OKF represents curated organisational knowledge as a structured directory of UTF-8 Markdown files initialised with semantic YAML frontmatter.

---

## 🚀 Why OKF is the Core Engine that Makes DSOM Work & Fast

The **Deep State of Mind (DSOM)** protocol relies on OKF as its primary context engineering standard. OKF transforms passive documentation into an active, machine-readable **Spatial Memory Palace** (`.agents/brain/` and `.agents/skills/`), delivering four critical performance advantages:

```text
┌─────────────────────────────────────────────────────────────────────────┐
│                      Sovereign AI Workspace (DSOM)                      │
│                                                                         │
│  ┌───────────────────────┐                    ┌──────────────────────┐  │
│  │   Spatial Memory      │                    │  Agent Skill Library │  │
│  │   (.agents/brain/)    │                    │   (.agents/skills/)  │  │
│  │  YAML Frontmatter +   │                    │   YAML Frontmatter + │  │
│  │  Markdown Closets     │                    │   Executable SOPs    │  │
│  └───────────┬───────────┘                    └──────────┬───────────┘  │
│              │                                           │              │
│              └─────────────────────┬─────────────────────┘              │
│                                    ▼                                    │
│                    ┌───────────────────────────────┐                    │
│                    │     OKF Frontmatter Index     │                    │
│                    │    (okf_version, type, title, │                    │
│                    │     timestamp, topics, etc.)  │                    │
│                    └───────────────┬───────────────┘                    │
│                                    │                                    │
│       ┌────────────────────────────┼────────────────────────────┐       │
│       ▼                            ▼                            ▼       │
│  ┌───────────────┐          ┌───────────────┐          ┌───────────────┐│
│  │ Progressive   │          │ Zero-Loss     │          │ Multi-Agent   ││
│  │ Disclosure    │          │ Reanimation   │          │ MCP Server    ││
│  │ (~98% Token   │          │ (Instant      │          │ (FastMCP /    ││
│  │ Compression)  │          │ Re-alignment) │          │ OpenWiki)     ││
│  └───────────────┘          └───────────────┘          └───────────────┘│
└─────────────────────────────────────────────────────────────────────────┘
```

### 1. Project Target: 98%+ Token & Cost Compression Ratio
Loading raw source code, exhaustive database dumps, or thousands of lines of unformatted documentation into an LLM prompt consumes hundreds of thousands of context tokens, draining API budgets and degrading reasoning quality. In DSOM, OKF YAML frontmatter allows AI agents to scan lightweight metadata blocks (~50 tokens per file) to locate exact information before selectively reading deep content. As an engineering target, this compresses initial prompt overhead by over 98%.

### 2. Progressive Disclosure via Directory Index Routers
Instead of dumping an entire repository into active memory, OKF uses hierarchical `index.md` files at directory roots. An AI agent reads the root `index.md` first to build a topographical map of available domains, traversing deeper into specific concept files only when required for immediate execution.

### 3. Zero-Loss Persistent Memory & Instant Reanimation
By maintaining session walkthrough anchors (`task.md`, `walkthrough.md`, `palace_registry.md`) structured with OKF frontmatter, AI digital twins (such as Google Jules, Google Antigravity, Claude, and Copilot) reanimate instantly with full historical mental state across chat session resets or machine reboots.

### 4. The Artifact Pyramid & Zero-Cost Context Prediction
OKF knowledge bundles in DSOM stratify knowledge into an ontological pyramid:
* **Layer 1 (L1) - Strategic Synthesis:** High-level executive summaries and operational playbooks (for Orchestrator agents).
* **Layer 2 (L2) - Focused Analysis:** Deep domain-specific investigations and architecture maps (for Worker agents).
* **Layer 3 (L3) - Raw Dossiers:** Unaltered transcripts, raw telemetry, and code references (for Validator agents).

To enable zero-cost context prediction, every L1 and L2 document appends a structured `SOURCES` block at the bottom of its Markdown body, pairing Markdown links with single-line target descriptions. This allows agents to evaluate relevance without triggering additional filesystem reads.

---

## 📋 OKF Technical Specification & Conformance Rules

### OKF v0.1 Core Frontmatter Fields

Every non-reserved Markdown concept document inside an OKF knowledge bundle MUST begin with a valid YAML frontmatter block enclosed by triple dashes (`---`) at line 1, column 1. Note that DSOM enforces a specific OKF profile requiring mandatory `okf_version`, `type`, `title`, `timestamp`, and `topics` fields.

| Field | Type | Required in DSOM Profile? | Description / Example |
| :--- | :--- | :--- | :--- |
| `okf_version` | `float` / `string` | **Yes** | Specification version (e.g., `0.2` or `"0.2"`). |
| `type` | `string` | **Yes** | Semantic document category (`agent_skill`, `documentation`, `governance_protocol`, `architecture_concept`, `system_audit`). |
| `title` | `string` | **Yes** | Human- and machine-readable title of the document. |
| `timestamp` | `string` | **Yes** | ISO 8601 UTC timestamp of creation or last major revision (`"2026-08-20T23:00:00Z"`). |
| `topics` | `list[string]` | **Yes** | Array of lower-case semantic tags for zero-cost discovery (`["dsom", "okf", "governance"]`). |
| `description` | `string` | Optional | Concise 1-2 sentence summary used for semantic routing and LLM discovery. |
| `resource` | `string` | Optional | Canonical URI or file path identifier (`"file:///references/OKF-ADOPTION-GUIDE.md"`). |

### Frontmatter Invariants & Formatting Rules

1. **Line 1 Column 1 Invariant:** The opening `---` fence MUST start at byte index 0 (no Byte Order Mark / BOM, no leading whitespace or newlines).
2. **Key Ordering & Field Placement:** The first three keys MUST always be `okf_version`, `type`, and `title`, followed by `timestamp`, `topics`, `description`, and `resource`. In skill files processed by compliance scripts, `topics` immediately follows `description` or `timestamp`.
3. **Quoting Rules for YAML Special Characters:** String values containing colons (`:`), brackets (`[`/`]`), braces (`{`/`}`), commas (`,`), emojis, or timestamps MUST be double-quoted (e.g. `title: "Open Knowledge Format (OKF) Guide"`).
4. **Preservation of Raw Timestamps:** Compliance tools like `tools/apply_okf_frontmatter.py` utilize PyYAML custom loaders (`CustomLoader`) to preserve raw string timestamps without converting them into native Python `datetime` objects.

### Reserved Filenames

The OKF specification reserves two explicit filenames at any hierarchical directory level:
* **`index.md`:** Serves as a directory router and progressive disclosure listing. It contains no frontmatter (except the bundle-root `index.md`, which MAY declare `okf_version: "0.2"`).
* **`log.md`:** Maintains a chronological ledger of updates organized in reverse-chronological order under ISO 8601 date headings (e.g., `## 2026-08-20`).

### OKF v0.2 Trust Signals & Provenance

OKF v0.2 extends v0.1 by adding opt-in trust and provenance metadata fields in YAML frontmatter to allow autonomous agents to verify agent-generated content and maintain lifecycle hygiene:

| OKF v0.2 Field | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `sources` | `list[map]` / `list[string]` | Structured array of origin URLs, file paths, or specs used to synthesize this document. | `[{id: "google-okf-v02-spec", title: "OKF v0.2 Spec", resource: "https://..."}]` |
| `generated` | `map` / `string` | Author, compiler, model identity and ISO 8601 UTC creation timestamp. | `{by: "google-jules", at: "2026-10-04T12:00:00Z"}` |
| `verified` | `list[map]` / `boolean` | Independent audit assertions and timestamps of verification. | `[{by: "human/harisfazillah", at: "2026-10-04T14:30:00Z"}]` |
| `status` | `string` | Document lifecycle state (`draft`, `stable`, `deprecated`). | `"stable"` |
| `stale_after` | `string` | ISO 8601 UTC date when this knowledge must be re-evaluated. | `"2027-10-04T00:00:00Z"` |

### OKF v0.2 Attested Computations (Verifiable AI Knowledge)

When AI agents answer complex analytical questions—such as calculating fiscal revenue, cluster CPU utilization, or memory allocations—knowing what a metric means is only half the battle. We also need to guarantee that the value was produced using the exact, sanctioned computation rather than agent improvisation.

In OKF v0.2, this challenge is solved through **Attested Computations** (`type: Attested Computation`).

#### What is an Attested Computation?

An Attested Computation carries a sanctioned, deterministic way to compute a value. Instead of embedding raw SQL, shell scripts, or python code directly inside narrative text, OKF separates definition from execution contract:
1. **Runtime Binding:** The `runtime` property (e.g. `bigquery`, `postgres`, `dbt`, `python`, `bash`) defines precisely how parameters are bound and interpreted.
2. **Reusability:** A single computation can back multiple metrics, dashboards, and operational playbooks across the organisation.
3. **Independent Trust:** Each computation maintains its own `verified`, `stale_after`, and `attester` state, allowing metrics to verify independently.

#### The 6-Step Mechanical Execution & Attestation Lifecycle

OKF v0.2 separates specification from runtime execution in 6 clear steps:
1. **Discover:** Agents locate the computation via `type: Attested Computation` or via links from narrative metric docs.
2. **Load:** The agent reads the contract frontmatter and computation block.
3. **Parameterize:** The agent supplies valid values for declared `parameters` (e.g., `cluster_id: "prod-01"`).
4. **Execute:** The executor runs the bound computation and returns an evidence receipt (e.g., job ID, executed SQL/script, and result set).
5. **Attest:** The agent or system runs the deterministic (no-LLM) attester script over the receipt to verify that the query executed matches the sanctioned computation without unauthorized modifications.
6. **Gate:** The system surfaces the verified result or blocks stale/failing computations.

#### Verification vs. Attestation

It is crucial to distinguish between doc-level verification and runtime attestation:
* **Doc-Level Verification (`verified`):** Confirms that the metric definition matches business policy (stored in the document bundle, updated periodically).
* **Runtime Attestation (`attester`):** Confirms that a specific runtime execution produced the value correctly (per-call, evaluating an un-stored execution receipt).

---

## 🛠️ Step-by-Step OKF Adoption Guide for Humans & AI Agents

Follow this 6-step SOP to adopt OKF across any new or existing codebase:

### Step 1: Establish Knowledge Bundle Structure
Organise knowledge assets into distinct, logical directories alongside source code:
```text
.agents/
├── brain/                   <-- Spatial Memory Palace (okf_version: 0.2)
│   ├── index.md             <-- Directory Router
│   ├── log.md               <-- Chronological Update Ledger
│   └── wings/               <-- Domain Closets
└── skills/                  <-- Executable Agent Capabilities (type: agent_skill)
    ├── index.md
    └── okf-frontmatter-injector/
        └── SKILL.md
```

### Step 2: Inject & Audit OKF Frontmatter
Run the automated compliance tool across your target documentation directory:
```bash
# Execute native Python OKF frontmatter injector (enforcing OKF v0.2 trust profile)
uv run python tools/apply_okf_frontmatter.py --require-okf-v02 docs/

# Run zero-dependency POSIX bash validator
sh tools/validate-okf.sh
```

### Step 3: Implement Progressive Disclosure Directory Routers
Place an `index.md` file in each major subdirectory to list concept files and their descriptions:
```markdown
# Database Schemas Directory

* [orders.md](orders.md) - Orders table schema and relational joins.
* [customers.md](customers.md) - Customer profile definitions and GDPR compliance constraints.
```

### Step 4: Record Chronological Change History in `log.md`
When an AI agent or developer modifies knowledge nodes, append an entry to `log.md`:
```markdown
# Knowledge Bundle Change Log

## 2026-10-04
* **Updated:** `docs/OKF-ADOPTION-GUIDE.md` - Upgraded to OKF v0.2 trust profile with explicit examples.
```

### Step 5: Enforce OKF in CI/CD Workflows
Integrate automated OKF compliance testing into your GitHub Actions workflow (`.github/workflows/docs-ci.yml`):
```yaml
- name: Verify OKF Frontmatter Compliance
  run: |
    sh tools/validate-okf.sh
    uv run python tools/apply_okf_frontmatter.py --require-okf-v02 docs/
    git diff --exit-code -- docs/
```

### Step 6: Connect OKF to FastMCP & Native OpenWiki
Bridge your OKF knowledge graph directly to AI clients (Cursor, Claude Desktop, VSCode) via DSOM's FastMCP server:
```bash
# Start DSOM FastMCP Server
uv run tools/mcp/server.py

# Query OpenWiki Knowledge Graph
uv run python tools/openwiki_emulator.py --search "OKF"
```

---

## 💡 Concrete Code Examples & YAML Templates

### Example 1: OKF v0.2 Agent Skill (`.agents/skills/audit-cluster/SKILL.md`)
```yaml
---
okf_version: 0.2
type: agent_skill
title: audit-cluster-health
timestamp: "2026-10-04T12:00:00Z"
description: "Executes cluster health diagnostics and extracts node telemetry."
topics: ["infrastructure", "telemetry", "health-check"]
resource: "file:///.agents/skills/audit-cluster/SKILL.md"
spec_version: "0.2"
generated:
  by: "google-jules"
  at: "2026-10-04T12:00:00Z"
status: "stable"
stale_after: "2027-10-04T00:00:00Z"
---

# 🔍 Cluster Health Audit Skill

## Instructions
1. Run diagnostic script: `tools/audit-pre-flight.sh`
2. Verify output and report status to user.
```

### Example 2: OKF v0.2 Governance Blueprint with Provenance (`docs/governance/SAMPLE-POLICY.md`)
```yaml
---
okf_version: 0.2
type: governance_protocol
concept_id: "zero_trust_agent_hardening"
title: "Zero-Trust Agent Hardening Policy"
timestamp: "2026-10-04T12:00:00Z"
description: "Codifies strict zero-trust sandbox rules and least-privilege token access for autonomous AI subagents."
topics: ["security", "zero-trust", "agent-hardening", "dsom", "okf"]
resource: "file:///docs/governance/SAMPLE-POLICY.md"
spec_version: "0.2"
sources:
  - id: "nist-sp-800-207"
    title: "NIST Special Publication 800-207: Zero Trust Architecture"
    resource: "https://csrc.nist.gov/publications/detail/sp/800-207/final"
    url: "https://csrc.nist.gov/publications/detail/sp/800-207/final"
generated:
  by: "google-antigravity"
  timestamp: "2026-10-04T12:00:00Z"
verified: true
status: "stable"
stale_after: "2027-10-04"
---

# 🛡️ Zero-Trust Agent Hardening Policy

## Policy Enforcement
Autonomous subagents must operate under isolated Git worktrees and have read-only access to root credentials.
```

---

## 🧪 Verification & Testing

Verify that your repository maintains complete OKF compliance and zero broken links by running the full test suite and relative link validator:

```bash
# Validate OKF v0.2 frontmatter parity without modifying files
uv run --with pyyaml python tools/apply_okf_frontmatter.py --check docs/governance

# Run full pytest suite including OKF compliance tests
uv run --with pytest --with pyyaml --with mcp==1.2.1 --with fastmcp --with pydantic-settings python -m pytest

# Validate relative documentation links across Diátaxis docs
uv run python tools/check_docs_links.py
```

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-08-20*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
