---
okf_version: 0.2
type: documentation
title: Reference Material Index
timestamp: "2026-08-13T12:00:00Z"
topics: ["dsom", "documentation", "diataxis", "reference"]
resource: "/docs/reference/index.md"
sources: [{author: "Harisfazillah Jamel (LinuxMalaysia)", id: dsom-core-spec, resource: "/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md", title: "Deep State of Mind (DSOM) Governance Architecture", type: architecture_spec, url: "https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/docs/governance/DSOM-TRI-PHASIC-COGNITIVE-ARCHITECTURE.md"}, {author: Google Cloud Platform, id: google-okf-v02-spec, resource: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md", title: "Google Cloud Open Knowledge Format (OKF) v0.2 Specification", type: external_spec, url: "https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md"}]
status: stable
generated: {by: "agent/dsom-subagent-01", timestamp: "2026-08-13T12:00:00Z"}
stale_after: "2027-01-01"
spec_version: "0.2"
concept_id: index
---
# DSOM reference material

Welcome to the **Deep State of Mind (DSOM) Reference Material** quadrant, structured according to the **Diátaxis Framework**.

## Information-oriented reference

Reference material provides **highly structured, key factual information** detailing arguments, environment variables, dependencies, inputs, outputs, and programmatic interfaces for *every single Python tool* in the repository.

- **[generate_sitemaps.py](generate_sitemaps.md):** Dynamic sitemap and robots.txt generator.
- **[openwiki_emulator.py](openwiki_emulator.md):** Zero-dependency pure Python OpenWiki emulator CLI.
- **[tools/mcp/server.py](mcp_server.md):** FastMCP server implementation exposing the Palace.
- **[apply_okf_frontmatter.py](apply_okf_frontmatter.md):** OKF YAML frontmatter compliance and enforcement script.
- **[refactor_okf.py](refactor_okf.md):** OKF frontmatter batch re-ordering and UTF-8 validation tool.
- **[bench_brain.py](bench_brain.md):** Spatial context memory access throughput benchmark.
- **[dsom_token_auditor.py](dsom_token_auditor.md):** Tiktoken-based token optimisation and audit calculator.
- **[mkdocs_hooks.py](mkdocs_hooks.md):** Custom MkDocs page hooks for link rewriting and path normalization.
- **[Reference Attested Computation: Monthly AI Budget Pacing Gate](attested-computation-budget-cap-example.md):** Runnable OKF v0.2 Attested Computation contract paired with `tools/analytics/attest_budget_reference.py`.

---
*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-08-14*
*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*
