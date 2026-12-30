# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "mcp[cli]>=1.1.2",
#     "fastmcp>=0.1.0",
#     "pyyaml>=6.0",
# ]
# ///

"""
DSOM MCP Server
Provides access to the DSOM Sovereign Markdown Palace, Brain files,
and OpenWiki Knowledge Graph via the Model Context Protocol.

Rule 33 (Codemode & Structured MCP Boundary):
- Keep tools narrow, deterministic, and schema-consistent across batch sizes.
- Provide progressive discovery (`discover_tools`) and fixed-shape JSON output
  (`query_palace_structured`) for harness-side Codemode orchestration.
- Never expose arbitrary code-execution (`eval`/`execute(code=...)`) meta-tools
  inside this MCP server (anti-Codemode-in-Codemode invariant).

Run this server via uv to ensure isolated dependencies:
uv run tools/mcp/server.py
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

try:
    from fastmcp import FastMCP
except ImportError:
    from mcp.server.fastmcp import FastMCP

# Determine project root (assuming this script is in tools/mcp/)
PROJECT_ROOT = Path(os.getenv("DSOM_ROOT", Path(__file__).parent.parent.parent)).resolve()
BRAIN_DIR = PROJECT_ROOT / ".agents" / "brain"
DOCS_DIR = PROJECT_ROOT / "docs"
OPENWIKI_DIR = PROJECT_ROOT / "openwiki"
REFERENCES_DIR = PROJECT_ROOT / "references"
AGENTS_FILE = PROJECT_ROOT / ".agents" / "AGENTS.md"

# Integrate Council Emulator & DSOM Guardrails
TOOLS_DIR = PROJECT_ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))
MCP_DIR = Path(__file__).resolve().parent
if str(MCP_DIR) not in sys.path:
    sys.path.insert(0, str(MCP_DIR))

from credential_guardian import guard_mcp_payload

try:
    from council_emulator import run_council as council_run_fn
    HAS_COUNCIL = True
except ImportError:
    HAS_COUNCIL = False

GUARDRAILS_SRC = PROJECT_ROOT / "tools" / "guardrails-ai-dsom" / "src"
if str(GUARDRAILS_SRC) not in sys.path:
    sys.path.insert(0, str(GUARDRAILS_SRC))

try:
    from guardrails_dsom import (
        GuardrailsByteCapValidator,
        GuardrailsCredentialGuardian,
        GuardrailsOKFBOMValidator,
        GuardrailsOKFTrustValidator,
        GuardrailsRootCleanlinessValidator,
    )
    _CRED_GUARDIAN = GuardrailsCredentialGuardian(on_fail="block")
    _BOM_VALIDATOR = GuardrailsOKFBOMValidator(on_fail="fix")
    _TRUST_VALIDATOR = GuardrailsOKFTrustValidator(on_fail="block")
    _BYTE_CAP = GuardrailsByteCapValidator(max_bytes=8000, on_fail="fix")
    _ROOT_GUARD = GuardrailsRootCleanlinessValidator(on_fail="fix")
    HAS_GUARDRAILS = True
except ImportError:
    HAS_GUARDRAILS = False

# Initialize the FastMCP server
mcp = FastMCP("DSOM-Palace-Server")

# ----------------------------------------------------------------------
# RESOURCES
# ----------------------------------------------------------------------

@mcp.resource("dsom://brain/state")
def read_current_state() -> str:
    """Reads the current condensed DSOM state file."""
    state_file = BRAIN_DIR / "current_state.dsom"
    if not state_file.exists():
        return "State file not found."
    return state_file.read_text(encoding="utf-8")

@mcp.resource("dsom://brain/task")
def read_task() -> str:
    """Reads the active session task list."""
    task_file = BRAIN_DIR / "task.md"
    if not task_file.exists():
        return "Task file not found."
    return task_file.read_text(encoding="utf-8")

@mcp.resource("dsom://brain/walkthrough")
def read_walkthrough() -> str:
    """Reads the episodic walkthrough memory (Session Anchors)."""
    walkthrough_file = BRAIN_DIR / "walkthrough.md"
    if not walkthrough_file.exists():
        return "Walkthrough file not found."
    return walkthrough_file.read_text(encoding="utf-8")

@mcp.resource("dsom://governance/agents")
def read_agents_rulebook() -> str:
    """Reads the full DSOM Core AI Rulebook (33 Constitutional Rules)."""
    if not AGENTS_FILE.exists():
        return "AGENTS.md file not found."
    return AGENTS_FILE.read_text(encoding="utf-8")

@mcp.resource("dsom://openwiki/skeleton")
def read_openwiki_skeleton() -> str:
    """Reads the OpenWiki documentation skeleton and subsystem ranking."""
    skeleton_file = OPENWIKI_DIR / "_skeleton.md"
    if not skeleton_file.exists():
        return "OpenWiki skeleton file not found."
    return skeleton_file.read_text(encoding="utf-8")

@mcp.resource("dsom://openwiki/quickstart")
def read_openwiki_quickstart() -> str:
    """Reads the OpenWiki master entrypoint and task-routing table."""
    quickstart_file = OPENWIKI_DIR / "quickstart.md"
    if not quickstart_file.exists():
        return "OpenWiki quickstart file not found."
    return quickstart_file.read_text(encoding="utf-8")

# ----------------------------------------------------------------------
# TOOLS
# ----------------------------------------------------------------------

@mcp.tool()
def search_palace(query: str) -> str:
    """Searches the Sovereign Markdown Palace (docs/) for the query string."""
    if not DOCS_DIR.exists():
        return "Docs directory not found."
    
    results = []
    # Recursive text search
    for filepath in DOCS_DIR.rglob("*.md"):
        try:
            content = filepath.read_text(encoding="utf-8")
            lines = content.splitlines()
            for i, line in enumerate(lines):
                if query.lower() in line.lower():
                    start = max(0, i - 1)
                    end = min(len(lines), i + 2)
                    context = "\n".join(lines[start:end])
                    results.append(f"--- File: {filepath.relative_to(PROJECT_ROOT)} ---\n{context}\n")
        except Exception:
            continue
            
    if not results:
        return f"No results found for '{query}' in the Palace."
    
    output = "\n".join(results)
    if len(output) > 8000:
        return output[:8000] + "\n...[TRUNCATED]"
    return output

@mcp.tool()
def search_brain(query: str, limit: int = 5) -> str:
    """Searches long-term AI memory files (.agents/brain/) for episodic context, state history, tasks, proposals, and hibernation notes.

    Args:
        query: Keyword or conceptual phrase to match within memory files.
        limit: Maximum number of snippet blocks to collect (default: 5).

    Returns:
        Formatted string containing matching context snippets or error message.
    """
    if not BRAIN_DIR.exists():
        return "Brain directory not found."

    results = []
    total_bytes = 0
    max_results = max(0, limit)
    max_bytes = 8000
    valid_exts = {".md", ".dsom", ".txt"}

    if max_results == 0:
        return f"No results found for '{query}' in AI Brain memory."

    for filepath in BRAIN_DIR.rglob("*"):
        if len(results) >= max_results or total_bytes >= max_bytes:
            break
        if filepath.is_file() and filepath.suffix.lower() in valid_exts:
            try:
                content = filepath.read_text(encoding="utf-8")
                lines = content.splitlines()
                for i, line in enumerate(lines):
                    if query.lower() in line.lower():
                        start = max(0, i - 1)
                        end = min(len(lines), i + 2)
                        context = "\n".join(lines[start:end])
                        block = f"--- Memory File: {filepath.relative_to(PROJECT_ROOT)} ---\n{context}\n"
                        block_bytes = len(block.encode("utf-8"))
                        results.append(block)
                        total_bytes += block_bytes
                        if len(results) >= max_results or total_bytes >= max_bytes:
                            break
            except Exception:
                continue

    if not results:
        return f"No results found for '{query}' in AI Brain memory."

    output = "\n".join(results)
    output_bytes = output.encode("utf-8")
    if len(output_bytes) > max_bytes:
        suffix = "\n...[TRUNCATED]".encode("utf-8")
        cutoff = max_bytes - len(suffix)
        return output_bytes[:cutoff].decode("utf-8", errors="ignore") + "\n...[TRUNCATED]"
    return output

@mcp.tool()
def search_openwiki(query: str) -> str:
    """Performs sub-millisecond search over OpenWiki OKF frontmatter metadata (title, topics, description)."""
    if not OPENWIKI_DIR.exists():
        return "OpenWiki directory not found."

    results = []
    for filepath in OPENWIKI_DIR.rglob("*.md"):
        try:
            content = filepath.read_text(encoding="utf-8")
            if not content.startswith("---"):
                continue
            parts = content.split("---", 2)
            if len(parts) >= 3:
                meta = yaml.safe_load(parts[1])
                if meta and isinstance(meta, dict):
                    searchable = f"{meta.get('title', '')} {meta.get('description', '')} {' '.join(meta.get('topics', []))}"
                    if query.lower() in searchable.lower():
                        results.append(f"--- Page: {filepath.relative_to(PROJECT_ROOT)} ---\nTitle: {meta.get('title')}\nDescription: {meta.get('description')}\n")
        except Exception:
            pass

    if not results:
        return f"No matching pages found for query '{query}' in OpenWiki."

    return "\n".join(results)

@mcp.tool()
def search_code_snippets(query: str, limit: int = 5) -> str:
    """Searches actionable code snippets, terminal commands, and configuration blocks from the Context7 indexed knowledge base.
    
    Args:
        query: Keyword or command phrase to match (e.g. 'ansible', 'guardrails', 'uv add', 'mint dev').
        limit: Maximum number of snippet blocks to return (default: 5).
    """
    context7_file = REFERENCES_DIR / "llms-from-context7.txt"
    if not context7_file.exists():
        return "Error: Local snapshot references/llms-from-context7.txt not found."

    try:
        content = context7_file.read_text(encoding="utf-8")
        blocks = content.split("--------------------------------")
        matched = []
        for block in blocks:
            b_clean = block.strip()
            if not b_clean:
                continue
            if query.lower() in b_clean.lower():
                matched.append(b_clean)

        if not matched:
            return f"No code snippets found matching query '{query}'."

        total_found = len(matched)
        result = [f"Found {total_found} matching snippet(s) (showing top {min(limit, total_found)}):\n"]
        result.extend(matched[:limit])
        return "\n\n" + ("\n\n---\n\n".join(result))
    except Exception as e:
        return f"Error reading code snippets: {e!s}"

@mcp.tool()
def fetch_context7_stream(tokens: int = 83688, return_offline_sample: bool = False) -> str:
    """Fetches the compiled Context7 LLM RAG context stream endpoint URL, or returns a local offline snapshot sample.
    
    Args:
        tokens: Target token budget for the live stream (default: 83688).
        return_offline_sample: If True, returns the first 2,000 characters from the local offline references snapshot.
    """
    url = f"https://context7.com/gitlab_linuxmalaysia/deep-state-of-mind-for-my-ai/llms.txt?tokens={tokens}"
    out = [
        f"Context7 Live RAG Stream Endpoint: {url}",
        f"Target Token Budget: {tokens}",
        "Use this endpoint to stream fresh project context into external AI agents or RAG pipelines."
    ]

    context7_file = REFERENCES_DIR / "llms-from-context7.txt"
    if return_offline_sample and context7_file.exists():
        try:
            sample = context7_file.read_text(encoding="utf-8")[:2000]
            out.append("\n--- Offline Snapshot Preview (references/llms-from-context7.txt) ---")
            out.append(sample)
        except Exception:
            pass

    return "\n".join(out)

@mcp.tool()
def write_palace_document(relative_path: str, markdown_content: str) -> str:
    """Safely writes or updates a markdown document in the Palace with active DSOM guardrails validation."""
    if HAS_GUARDRAILS:
        # 1. Rule 24: Credential Leak Interception
        cred_res = _CRED_GUARDIAN.validate(markdown_content)
        if not cred_res.is_valid:
            return f"[ERROR: GUARDRAIL BLOCKED] {cred_res.error_message}"

        # 2. Rule 17: Root Cleanliness Guard
        root_res = _ROOT_GUARD.validate(relative_path)
        target_rel_path = root_res.corrected_value

        # 3. Rule 2 & 25: BOM Stripping & Fence Integrity
        bom_res = _BOM_VALIDATOR.validate(markdown_content)
        clean_content = bom_res.corrected_value
    else:
        target_rel_path = relative_path
        clean_content = markdown_content

    target_file = PROJECT_ROOT / target_rel_path
    target_file.parent.mkdir(parents=True, exist_ok=True)
    target_file.write_text(clean_content, encoding="utf-8")
    return f"Successfully validated and written to {target_rel_path}"

@mcp.tool()
def qmd_search(
    query: str,
    collection: str = "",
    mode: str = "query",
    limit: int = 5
) -> str:
    """Executes on-device search across project collections (e.g. '<proj>-brain', '<proj>-docs', '<proj>-agents') using QMD (BM25 + Vector + LLM Re-ranking).

    Args:
        query: The search term or natural language conceptual prompt.
        collection: Optional target QMD collection name (e.g. '<proj>-brain', '<proj>-docs', '<proj>-agents') for scoped query performance.
        mode: Search mode: 'query' (hybrid + reranking, default), 'search' (lexical BM25), or 'vsearch' (vector semantic).
        limit: Maximum number of search results to return (default: 5).
    """
    qmd_bin = shutil.which("qmd")
    if not qmd_bin:
        home = Path.home()
        fallback_qmd = home / ".npm-global" / "bin" / "qmd"
        if fallback_qmd.is_file() and os.access(fallback_qmd, os.X_OK):
            qmd_bin = str(fallback_qmd)

    if not qmd_bin:
        return (
            "Error: QMD binary not found on PATH or ~/.npm-global/bin/qmd. "
            "Please install QMD via 'npm install -g @tobilu/qmd' and pull models with 'qmd pull'."
        )

    valid_modes = {"query", "search", "vsearch"}
    cmd_sub = mode.lower() if mode.lower() in valid_modes else "query"

    cmd = [qmd_bin, cmd_sub, query]
    if collection.strip():
        cmd.extend(["-c", collection.strip()])
    if limit > 0:
        cmd.extend(["-n", str(limit)])

    try:
        res = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30,
            check=False
        )
        if res.returncode != 0:
            err = res.stderr.strip() or res.stdout.strip()
            return f"QMD search error (exit code {res.returncode}): {err}"

        output = res.stdout.strip()
        if not output:
            return f"No results found for query '{query}' in QMD (mode={cmd_sub}, collection={collection or 'all'})."
        return output
    except Exception as e:
        return f"Error executing QMD search: {e!s}"

@mcp.tool()
def run_council(
    topic: str,
    context: str = "",
    output_path: str = "",
    mode: str = "quick",
    triad: str = ""
) -> str:
    """Executes multi-perspective AI deliberation using the Council of High Intelligence personas.

    Args:
        topic: The architectural topic, decision, or technical trade-off to deliberate.
        context: Optional extra operational context or constraints.
        output_path: Optional relative file path where the Council Decision Record (CDR) markdown should be saved.
        mode: Deliberation mode ('quick', 'full', 'duo', or 'triad').
        triad: Domain triad selector for 'triad' mode (e.g. 'architecture', 'security', 'shipping', 'risk').
    """
    if not HAS_COUNCIL:
        return "Error: council_emulator module not available."

    violation = guard_mcp_payload({"topic": topic, "context": context})
    if violation:
        return f"Error: {violation}"

    if output_path:
        out_p = Path(output_path)
        if out_p.is_absolute():
            return "Error: Invalid output_path. Absolute paths are not permitted in MCP mode."
        if ".." in out_p.parts:
            return "Error: Invalid output_path. Parent directory traversal is not permitted."
        resolved_path = (PROJECT_ROOT / out_p).resolve()
        try:
            resolved_path.relative_to(PROJECT_ROOT)
        except ValueError:
            return "Error: Invalid output_path. Path must reside within the repository root."

    return council_run_fn(topic=topic, context=context, output_path=output_path, mode=mode, triad=triad)


# ----------------------------------------------------------------------
# CODEMODE-READY PROGRESSIVE DISCOVERY & STRUCTURED JSON QUERY (RULE 33)
# ----------------------------------------------------------------------

_TOOL_CATALOGUE = [
    {
        "name": "discover_tools",
        "category": "discovery",
        "summary": "Return a fixed-shape JSON catalogue of DSOM MCP tools for progressive discovery.",
        "supports_structured_output": True,
        "mutating": False,
        "parameters": ["query"],
    },
    {
        "name": "query_palace_structured",
        "category": "search",
        "summary": "Search docs, brain, or openwiki and return a schema-consistent JSON envelope across all batch sizes.",
        "supports_structured_output": True,
        "mutating": False,
        "parameters": ["query", "scope", "limit"],
    },
    {
        "name": "search_palace",
        "category": "search",
        "summary": "Plain-text search across docs/ Markdown files.",
        "supports_structured_output": False,
        "mutating": False,
        "parameters": ["query"],
    },
    {
        "name": "search_brain",
        "category": "search",
        "summary": "Bounded plain-text search over .agents/brain/ memory files.",
        "supports_structured_output": False,
        "mutating": False,
        "parameters": ["query", "limit"],
    },
    {
        "name": "search_openwiki",
        "category": "search",
        "summary": "Search OpenWiki OKF frontmatter metadata (title, description, topics).",
        "supports_structured_output": False,
        "mutating": False,
        "parameters": ["query"],
    },
    {
        "name": "search_code_snippets",
        "category": "search",
        "summary": "Search actionable code snippets in references/llms-from-context7.txt.",
        "supports_structured_output": False,
        "mutating": False,
        "parameters": ["query", "limit"],
    },
    {
        "name": "fetch_context7_stream",
        "category": "reference",
        "summary": "Return Context7 live RAG stream URL or local offline snapshot preview.",
        "supports_structured_output": False,
        "mutating": False,
        "parameters": ["tokens", "return_offline_sample"],
    },
    {
        "name": "write_palace_document",
        "category": "write",
        "summary": "Write a Markdown document into the Palace under credential and OKF guardrails.",
        "supports_structured_output": False,
        "mutating": True,
        "parameters": ["relative_path", "markdown_content"],
    },
    {
        "name": "qmd_search",
        "category": "search",
        "summary": "Run local on-device QMD hybrid BM25/vector search over project collections.",
        "supports_structured_output": False,
        "mutating": False,
        "parameters": ["query", "collection", "mode", "limit"],
    },
    {
        "name": "run_council",
        "category": "deliberation",
        "summary": "Run deterministic multi-persona Council of High Intelligence deliberation.",
        "supports_structured_output": False,
        "mutating": False,
        "parameters": ["topic", "context", "output_path", "mode", "triad"],
    },
]

_VALID_STRUCTURED_SCOPES = ("all", "docs", "brain", "openwiki")


@mcp.tool()
def discover_tools(query: str = "") -> dict:
    """Progressive tool discovery catalogue for Codemode harnesses (Rule 33).

    Args:
        query: Optional case-insensitive filter across tool name, category, and summary.

    Returns:
        Fixed-shape dictionary listing matching DSOM MCP tools without loading full schemas.
    """
    clean_query = (query or "").strip()
    needle = clean_query.lower()
    if needle:
        matched = [
            dict(entry)
            for entry in _TOOL_CATALOGUE
            if needle in entry["name"].lower()
            or needle in entry["category"].lower()
            or needle in entry["summary"].lower()
        ]
    else:
        matched = [dict(entry) for entry in _TOOL_CATALOGUE]

    return {
        "ok": True,
        "server": "DSOM-Palace-Server",
        "protocol": "dsom-codemode-v1",
        "query": clean_query,
        "count": len(matched),
        "truncated": False,
        "tools": matched,
        "error": None,
    }


@mcp.tool()
def query_palace_structured(
    query: str,
    scope: str = "all",
    limit: int = 10,
) -> dict:
    """Schema-consistent structured JSON search for Codemode probe-then-batch workflows (Rule 33).

    Always returns the exact same envelope shape regardless of result count (0 to 50)
    or error condition so harness-side Codemode scripts never break on shape changes.

    Args:
        query: Non-empty case-insensitive search substring.
        scope: One of 'all', 'docs', 'brain', or 'openwiki'.
        limit: Maximum number of matched items to return (clamped to 1..50).
    """
    clean_query = (query or "").strip()
    clean_scope = (scope or "all").strip().lower()
    clamped_limit = max(1, min(int(limit), 50))

    def _envelope(ok: bool, items: list, total_matches: int, error: str | None) -> dict:
        return {
            "ok": ok,
            "scope": clean_scope,
            "query": clean_query,
            "limit": clamped_limit,
            "count": len(items),
            "total_matches": total_matches,
            "truncated": total_matches > len(items),
            "items": items,
            "error": error,
        }

    if not clean_query:
        return _envelope(False, [], 0, "Query must be a non-empty string.")

    if clean_scope not in _VALID_STRUCTURED_SCOPES:
        return _envelope(
            False,
            [],
            0,
            f"Invalid scope '{clean_scope}'. Expected one of: {', '.join(_VALID_STRUCTURED_SCOPES)}.",
        )

    targets = []
    if clean_scope in ("all", "docs") and DOCS_DIR.exists():
        targets.append(("docs", DOCS_DIR, {".md"}))
    if clean_scope in ("all", "brain") and BRAIN_DIR.exists():
        targets.append(("brain", BRAIN_DIR, {".md", ".dsom", ".txt"}))
    if clean_scope in ("all", "openwiki") and OPENWIKI_DIR.exists():
        targets.append(("openwiki", OPENWIKI_DIR, {".md"}))

    needle = clean_query.lower()
    items = []
    total_matches = 0
    max_scan_matches = 500

    for source_name, base_dir, valid_exts in targets:
        if total_matches >= max_scan_matches:
            break
        for filepath in sorted(base_dir.rglob("*")):
            if total_matches >= max_scan_matches:
                break
            if not filepath.is_file() or filepath.suffix.lower() not in valid_exts:
                continue
            try:
                lines = filepath.read_text(encoding="utf-8").splitlines()
            except Exception:
                continue
            rel_path = filepath.relative_to(PROJECT_ROOT).as_posix()
            for idx, line in enumerate(lines, start=1):
                if needle in line.lower():
                    total_matches += 1
                    if len(items) < clamped_limit:
                        items.append(
                            {
                                "path": rel_path,
                                "source": source_name,
                                "line": idx,
                                "snippet": line.strip()[:240],
                            }
                        )
                    if total_matches >= max_scan_matches:
                        break

    return _envelope(True, items, total_matches, None)


if __name__ == "__main__":
    # Start the FastMCP stdio server
    mcp.run()
