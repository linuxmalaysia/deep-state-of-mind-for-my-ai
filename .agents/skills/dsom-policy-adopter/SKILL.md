---
name: dsom-policy-adopter
version: "1.0.0"
description: "Automatically ingests an external research paper or policy document (PDF/Markdown) and formally integrates it into the DSOM framework governance and core rules."
topics: ["policy", "governance", "pdf", "ingestion", "compliance", "okf"]
author: "Harisfazillah Jamel (LinuxMalaysia)"
license: "GPL-3.0-or-later"
okf_version: 0.2
type: skill
status: stable
stale_after: "2027-12-31"
title: DSOM Policy Adopter
timestamp: "2026-12-31T00:35:00Z"
resource: "/.agents/skills/dsom-policy-adopter/SKILL.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", title: "Deep State of Mind (DSOM) Governance Architecture", type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"}, {author: Google Cloud Platform, id: google-okf-v02-spec, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", type: external_spec, url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"}]
spec_version: "0.2"
concept_id: dsom_policy_adopter
generated: {by: "Google Antigravity", timestamp: "2026-12-31T00:35:00Z"}
verified: true
---
# DSOM Policy Adopter Skill

**Purpose**: To seamlessly ingest external architectural or governance documents and integrate them into the DSOM repository strictly adhering to the Triple-Ledger Synchronization Mandate and Core Rules.

## Prerequisites

- The user has provided an absolute path to a document (e.g., PDF or Markdown).
- If the document is a PDF, the AI should use the view_file or pdf-text-extractor tool to read the contents first.

## Execution Workflow

1. **Ingest & Extract**
   - Read the provided document in its entirety.
   - Extract the core architectural principles, rules, and actionable constraints that apply to the DSOM ecosystem.
   - **Contextual Tailoring**: Actively filter and modify the extracted constraints to fit the specific architecture of the current project (e.g., mapping remote execution steps to local T1 Windows / T2 WSL2 node configurations, removing irrelevant technology references).

2. **Draft Governance Document (OKF v0.2, Per-File Validation)**
   - Create a dedicated, highly-structured Markdown file in the `docs/governance/` directory.
   - Start at line 1, column 1 with BOM-free OKF v0.2 YAML frontmatter (`okf_version: 0.2`, `description:` immediately before `topics:`, `sources` with `url`, `status: stable`, `generated`, `stale_after`, `spec_version: "0.2"`, `concept_id`, boolean `verified: true`).
   - Validate the new file via `tools/apply_okf_frontmatter.py` (`validate_okf_v02_metadata()`) and `sh tools/validate-okf.sh`. Never run bulk `--require-okf-v02` rewrites across untouched legacy `docs/governance/` files (Rule 6).
   - Format the document under Generative Engine Optimisation (GEO) standards: Standard UK English, H2 headings, 200–400 word chunks, Mermaid diagrams where useful, and Markdown links (never bare URLs, avoiding `MD034`).

3. **Core Engine Injection (`AGENTS.md` & `.agents/AGENTS.md`)**
   - Distil the most actionable constraints from the new policy.
   - Inject these constraints directly as a new numbered Core Rule into `.agents/AGENTS.md`. Update rule and entry-point counts in root `AGENTS.md` plus foreign gateways (`.cursorrules`, `CLAUDE.md`, `.github/copilot-instructions.md`).
   - Enforce Rule 23 byte caps: check `wc -c AGENTS.md .agents/AGENTS.md` (`AGENTS.md <= 4,000 B`, `.agents/AGENTS.md <= 16,000 B`).

4. **Omni-Documentation Sync, Signature & Lint (Rules 13 & 14)**
   - **Rule 13 (Signature via `uv run`):** Run `uv run .agents/skills/dsom-signature-injector/scripts/inject.py <new_or_edited_file>` (never bare `python`) and refresh footer `YYYY-MM-DD` dates. When updating `HISTORY.md` or `START-HERE.md` footer dates, check `VALID_FOOTER_LINES` in `tests/test_okf_adoption_guide_cross_skill_sync.py`.
   - **Rule 14 (Omni-Doc Sync):** Map the new governance document into `SUMMARY.md`, `mkdocs.yml`, `START-HERE.md` (Zero-Clone table, Diátaxis Compass with valid `MD051` anchor where ` & ` maps to `--`, and numbered Entry Point), and `llms.txt`.
   - **Lint Gate:** Run `npx --no-install markdownlint <new_and_edited_files>` and confirm zero errors (including zero `MD051` and `MD034`).

5. **Triple-Ledger Synchronization (Rule 8)**
   - **README.md:** Add a link to the new `docs/governance/` file in the "Key Documents" table and update entry-point counts.
   - **CHANGELOG.md:** Add an entry under `## [Unreleased]` -> `### Added` describing the new governance policy and rule addition.
   - **HISTORY.md:** Append a chronological `- [YYYY-MM-DD]:` entry before `*End of Current Ledger` detailing the architectural integration and exact files modified.

6. **Defensive GitOps (Rules 4, 7, 24)**
   - Export `GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never`.
   - Stage only explicit task files (never `git add .`), commit with a Conventional Commit message (for example `docs(governance): adopt [Policy Name]`), run `git pull --rebase origin main`, and push to active remotes.

7. **Closure & Walkthrough**
   - Report the completed adoption to the user with exact commit hashes, gate outputs, and a `[DSOM EPISODIC RECORD]` block (Rule 18).

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
