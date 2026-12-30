"""
Unit tests for the DSOM FastMCP Server (tools/mcp/server.py).

Verifies that:
1. FastMCP server instance initializes correctly with project root pathing.
2. FastMCP resource functions (`read_current_state`, `read_task`, `read_walkthrough`, `read_openwiki_skeleton`) execute without errors.
3. FastMCP `search_openwiki()` tool returns formatted string output.
"""
import pathlib
import subprocess
import sys
import unittest
from unittest.mock import patch

# Ensure tools/mcp is on Python path
REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools" / "mcp"))

import server  # type: ignore


class McpServerResourceTests(unittest.TestCase):
    """Test FastMCP resource endpoint read functions."""

    def test_read_task_returns_string(self):
        content = server.read_task()
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)

    def test_read_walkthrough_returns_string(self):
        content = server.read_walkthrough()
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)

    def test_read_openwiki_skeleton_returns_string(self):
        content = server.read_openwiki_skeleton()
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)

    def test_search_openwiki_tool_executes(self):
        results = server.search_openwiki("dsom")
        self.assertIsInstance(results, str)
        self.assertGreater(len(results), 0)

    def test_search_brain_tool_executes(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_root = pathlib.Path(tmpdir)
            tmp_brain = tmp_root / ".agents" / "brain"
            tmp_brain.mkdir(parents=True, exist_ok=True)
            (tmp_brain / "memory.md").write_text("# Memory\nThis file contains dsom state history.\n", encoding="utf-8")

            with patch.object(server, "PROJECT_ROOT", tmp_root), patch.object(server, "BRAIN_DIR", tmp_brain):
                results = server.search_brain("dsom")
                self.assertIsInstance(results, str)
                self.assertGreater(len(results), 0)
                self.assertIn("Memory File:", results)
                self.assertIn("dsom state history", results)

                results_zero = server.search_brain("dsom", limit=0)
                self.assertIn("No results found", results_zero)

    def test_search_code_snippets(self):
        results = server.search_code_snippets("ansible", limit=2)
        self.assertIsInstance(results, str)
        self.assertIn("ansible", results.lower())

    def test_fetch_context7_stream(self):
        res = server.fetch_context7_stream(return_offline_sample=True)
        self.assertIn("https://context7.com/gitlab_linuxmalaysia/deep-state-of-mind-for-my-ai", res)
        self.assertIn("Offline Snapshot Preview", res)

    def test_write_palace_document_blocks_credentials(self):
        leak_content = "This contains a secret: ghp_123456789012345678901234567890123456"
        res = server.write_palace_document("docs/test_secret.md", leak_content)
        self.assertIn("[ERROR: GUARDRAIL BLOCKED]", res)

    def test_run_council_tool_executes(self):
        topic = "Zero Binary Architecture Adoption"
        res = server.run_council(topic=topic, mode="quick")
        self.assertIsInstance(res, str)
        self.assertIn("Council Decision Record", res)
        self.assertIn(topic, res)

    def test_run_council_rejects_absolute_output_path(self):
        res = server.run_council(topic="Test", output_path="/tmp/evil_cdr.md")
        self.assertIn("Error: Invalid output_path. Absolute paths are not permitted", res)

    def test_run_council_rejects_parent_traversal_path(self):
        res = server.run_council(topic="Test", output_path="../evil_cdr.md")
        self.assertIn("Error: Invalid output_path. Parent directory traversal is not permitted", res)

    @patch("shutil.which", return_value="/usr/bin/qmd")
    @patch("subprocess.run")
    def test_qmd_search_invocation_and_output(self, mock_run, mock_which):
        mock_run.return_value = subprocess.CompletedProcess(
            args=["/usr/bin/qmd", "query", "architecture", "-c", "oss-docs", "-n", "3"],
            returncode=0,
            stdout="qmd://oss-docs/architecture.md:1:10\nMatch content",
            stderr=""
        )
        res = server.qmd_search(query="architecture", collection="oss-docs", mode="query", limit=3)
        mock_run.assert_called_once_with(
            ["/usr/bin/qmd", "query", "architecture", "-c", "oss-docs", "-n", "3"],
            capture_output=True,
            text=True,
            timeout=30,
            check=False
        )
        self.assertEqual(res, "qmd://oss-docs/architecture.md:1:10\nMatch content")

    @patch("shutil.which", return_value="/usr/bin/qmd")
    @patch("subprocess.run")
    def test_qmd_search_modes_and_parameters(self, mock_run, mock_which):
        mock_run.return_value = subprocess.CompletedProcess(args=[], returncode=0, stdout="Result", stderr="")

        res_bm25 = server.qmd_search(query="podman", collection="oss-docs", mode="search", limit=1)
        self.assertEqual(res_bm25, "Result")
        self.assertEqual(mock_run.call_args_list[0].args[0], ["/usr/bin/qmd", "search", "podman", "-c", "oss-docs", "-n", "1"])

        res_vec = server.qmd_search(query="sovereign governance", collection="oss-agents", mode="vsearch", limit=2)
        self.assertEqual(res_vec, "Result")
        self.assertEqual(mock_run.call_args_list[1].args[0], ["/usr/bin/qmd", "vsearch", "sovereign governance", "-c", "oss-agents", "-n", "2"])

        res_brain = server.qmd_search(query="episodic memory", collection="oss-brain", mode="query", limit=3)
        self.assertEqual(res_brain, "Result")
        self.assertEqual(mock_run.call_args_list[2].args[0], ["/usr/bin/qmd", "query", "episodic memory", "-c", "oss-brain", "-n", "3"])

    @patch("shutil.which", return_value="/usr/bin/qmd")
    @patch("subprocess.run")
    def test_qmd_search_nonzero_exit_error_distinct_from_results(self, mock_run, mock_which):
        mock_run.return_value = subprocess.CompletedProcess(
            args=["/usr/bin/qmd", "query", "invalid"],
            returncode=1,
            stdout="",
            stderr="Collection 'invalid' not found"
        )
        res = server.qmd_search(query="invalid", mode="query")
        self.assertIn("QMD search error (exit code 1): Collection 'invalid' not found", res)
        self.assertNotIn("qmd://", res)

    @patch("shutil.which", return_value=None)
    @patch("pathlib.Path.is_file", return_value=False)
    def test_qmd_search_binary_missing_fallback(self, mock_is_file, mock_which):
        res = server.qmd_search(query="test")
        self.assertIn("Error: QMD binary not found", res)

    def test_discover_tools_returns_fixed_schema_and_filters(self):
        expected_top_keys = {"ok", "server", "protocol", "query", "count", "truncated", "tools", "error"}
        expected_tool_keys = {"name", "category", "summary", "supports_structured_output", "mutating", "parameters"}

        all_tools = server.discover_tools()
        self.assertEqual(set(all_tools.keys()), expected_top_keys)
        self.assertTrue(all_tools["ok"])
        self.assertEqual(all_tools["protocol"], "dsom-codemode-v1")
        self.assertIsNone(all_tools["error"])
        self.assertEqual(all_tools["count"], len(all_tools["tools"]))
        self.assertGreaterEqual(all_tools["count"], 10)
        for entry in all_tools["tools"]:
            self.assertEqual(set(entry.keys()), expected_tool_keys)

        filtered = server.discover_tools("structured")
        self.assertEqual(set(filtered.keys()), expected_top_keys)
        self.assertEqual([t["name"] for t in filtered["tools"]], ["query_palace_structured"])

        no_match = server.discover_tools("nonexistent-capability-xyz")
        self.assertEqual(set(no_match.keys()), expected_top_keys)
        self.assertTrue(no_match["ok"])
        self.assertEqual(no_match["count"], 0)
        self.assertEqual(no_match["tools"], [])

    def test_discover_tools_enforces_no_codemode_in_codemode_invariant(self):
        catalogue = server.discover_tools()
        tool_names = {entry["name"].lower() for entry in catalogue["tools"]}
        for forbidden in ("execute", "eval", "exec", "run_code", "eval_js", "eval_python"):
            self.assertNotIn(forbidden, tool_names)

    def test_query_palace_structured_schema_invariant_across_batch_sizes(self):
        import tempfile

        expected_top_keys = {"ok", "scope", "query", "limit", "count", "total_matches", "truncated", "items", "error"}
        expected_item_keys = {"path", "source", "line", "snippet"}

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_root = pathlib.Path(tmpdir)
            tmp_docs = tmp_root / "docs"
            tmp_brain = tmp_root / ".agents" / "brain"
            tmp_openwiki = tmp_root / "openwiki"
            tmp_docs.mkdir(parents=True)
            tmp_brain.mkdir(parents=True)
            tmp_openwiki.mkdir(parents=True)

            (tmp_docs / "guide.md").write_text(
                "\n".join(f"Line {i}: dsom structured token" for i in range(1, 31)),
                encoding="utf-8",
            )
            (tmp_brain / "notes.md").write_text("dsom brain note\n", encoding="utf-8")

            with (
                patch.object(server, "PROJECT_ROOT", tmp_root),
                patch.object(server, "DOCS_DIR", tmp_docs),
                patch.object(server, "BRAIN_DIR", tmp_brain),
                patch.object(server, "OPENWIKI_DIR", tmp_openwiki),
            ):
                empty = server.query_palace_structured("absent-term-999", scope="all", limit=5)
                probe = server.query_palace_structured("dsom", scope="docs", limit=5)
                batch = server.query_palace_structured("dsom", scope="all", limit=25)

                for payload in (empty, probe, batch):
                    self.assertEqual(set(payload.keys()), expected_top_keys)
                    self.assertTrue(payload["ok"])
                    self.assertIsNone(payload["error"])
                    self.assertEqual(payload["count"], len(payload["items"]))
                    for item in payload["items"]:
                        self.assertEqual(set(item.keys()), expected_item_keys)

                self.assertEqual(empty["count"], 0)
                self.assertFalse(empty["truncated"])
                self.assertEqual(probe["count"], 5)
                self.assertEqual(probe["total_matches"], 30)
                self.assertTrue(probe["truncated"])
                self.assertEqual(batch["count"], 25)
                self.assertEqual(batch["total_matches"], 31)
                self.assertTrue(batch["truncated"])

    def test_query_palace_structured_errors_preserve_exact_envelope(self):
        expected_top_keys = {"ok", "scope", "query", "limit", "count", "total_matches", "truncated", "items", "error"}

        bad_scope = server.query_palace_structured("dsom", scope="invalid_scope")
        self.assertEqual(set(bad_scope.keys()), expected_top_keys)
        self.assertFalse(bad_scope["ok"])
        self.assertEqual(bad_scope["items"], [])
        self.assertIn("Invalid scope", bad_scope["error"])

        empty_query = server.query_palace_structured("   ", scope="docs")
        self.assertEqual(set(empty_query.keys()), expected_top_keys)
        self.assertFalse(empty_query["ok"])
        self.assertEqual(empty_query["items"], [])
        self.assertIn("non-empty", empty_query["error"])


if __name__ == "__main__":
    unittest.main()
