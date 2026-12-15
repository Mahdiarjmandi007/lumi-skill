"""Unit and integration tests for Lumi Skill v0.2.0 (Educational Content & Translation)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import export_document  # noqa: E402
import validate_skill  # noqa: E402


class TestV020SkillAndCommands(unittest.TestCase):
    def test_skill_validates_with_phase2_commands(self) -> None:
        self.assertEqual(validate_skill.validate_repo(ROOT), [])

    def test_help_lists_v0_2_0_commands(self) -> None:
        help_text = (ROOT / "commands" / "help.md").read_text(encoding="utf-8")
        for cmd in ("/lumi-create", "/lumi-summary", "/lumi-translate", "/lumi-notes"):
            self.assertIn(cmd, help_text)


class TestDocumentExport(unittest.TestCase):
    def test_persian_rtl_html_export(self) -> None:
        md = "# مبانی الگوریتم\nاین یک متن نمونه با `O(n log n)` است.\n- مورد اول\n"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.html"
            export_document.export_document(md, out, title="جزوه", rtl=True)
            rendered = out.read_text(encoding="utf-8")
            self.assertIn('lang="fa" dir="rtl"', rendered)
            self.assertIn('<code dir="ltr" class="bidi-ltr">O(n log n)</code>', rendered)
            self.assertIn("<h1>مبانی الگوریتم</h1>", rendered)
            self.assertIn("<li>مورد اول</li>", rendered)

    def test_markdown_export_preserves_content(self) -> None:
        md = "# Title\nBody\n"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "copy.md"
            export_document.export_document(md, out)
            self.assertEqual(out.read_text(encoding="utf-8"), md)

    def test_missing_pdf_backend_raises_explicitly(self) -> None:
        caps = export_document.probe_export_capabilities()
        if not caps["pdf_weasyprint"]:
            with tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(RuntimeError):
                    export_document.export_document("# Hi", Path(tmp) / "out.pdf")

    def test_cli_check_capabilities(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "export_document.py"), "--check-capabilities"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertTrue(data["capabilities"]["html"])
        self.assertTrue(data["capabilities"]["md"])


if __name__ == "__main__":
    unittest.main()
