"""Regression and improvement tests for stdlib parsing, extraction, export, Anki, audit, SVG, and state."""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import audit_coverage  # noqa: E402
import export_document  # noqa: E402
import extract_source  # noqa: E402
import generate_anki  # noqa: E402
import generate_report  # noqa: E402
import validate_skill  # noqa: E402
import validate_svg  # noqa: E402


class TestImprovements(unittest.TestCase):
    def test_stdlib_frontmatter_parser_without_pyyaml(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        end = text.find("\n---\n", 4)
        parsed = validate_skill._parse_yaml_subset(text[4:end])
        self.assertEqual(parsed["name"], "lumi")
        self.assertEqual(parsed["metadata"]["version"], "1.1.0")
        self.assertIn("/lumi-help", parsed["description"])

    def test_markdown_extraction_ignores_hashes_inside_code_fences(self) -> None:
        md = "# Setup\n```bash\n# install dependency\npip install foo\n```\nDone.\n"
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "guide.md"
            p.write_text(md, encoding="utf-8")
            result = extract_source.extract_source(p)
        self.assertEqual(len(result["segments"]), 1)
        self.assertEqual(result["segments"][0]["title"], "Setup")

    def test_docx_and_pptx_extractors_fail_gracefully_or_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for ext in (".docx", ".pptx"):
                p = Path(tmp) / f"sample{ext}"
                p.write_bytes(b"not a real office zip")
                caps = extract_source.probe_capabilities()
                if not caps["python_docx"] and ext == ".docx":
                    res = extract_source.extract_source(p)
                    self.assertEqual(res["segments"][0]["status"], "UNREADABLE")
                if not caps["python_pptx"] and ext == ".pptx":
                    res = extract_source.extract_source(p)
                    self.assertEqual(res["segments"][0]["status"], "UNREADABLE")

    def test_export_document_rich_markdown_to_html(self) -> None:
        md = (
            "1. First **bold** and *italic* with [Docs](https://example.com) and `x < y`\n\n"
            "> Important note\n\n"
            "| Term | Meaning |\n"
            "| --- | --- |\n"
            "| `O(1)` | Constant |\n"
        )
        body = export_document.markdown_to_html_body(md)
        self.assertIn("<ol>", body)
        self.assertIn("<strong>bold</strong>", body)
        self.assertIn("<em>italic</em>", body)
        self.assertIn('<a href="https://example.com">Docs</a>', body)
        self.assertIn('<code dir="ltr" class="bidi-ltr">x &lt; y</code>', body)
        self.assertIn("<blockquote>", body)
        self.assertIn("<table><thead><tr><th>Term</th><th>Meaning</th></tr></thead>", body)

    def test_anki_json_round_trip_preserves_deck_language(self) -> None:
        deck = {"lang": "ar", "cards": [
            {"front": "سؤال", "back": "جواب", "rtl": True},
            {"front": "پرسش", "back": "پاسخ", "rtl": True, "lang": "fa"},
        ]}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "deck.json"
            generate_anki.export_cards(deck, path)
            restored = json.loads(path.read_text(encoding="utf-8"))
            out = path.with_suffix(".tsv")
            generate_anki.export_cards(restored, out)
            rows = list(csv.reader(out.read_text(encoding="utf-8").splitlines()[3:], delimiter="\t"))
        self.assertIn('lang="ar"', rows[0][0])
        self.assertIn('lang="fa"', rows[1][0])

    def test_generate_anki_escapes_html_supports_ar_and_isolates_code(self) -> None:
        deck = {
            "deck_name": "Bidi",
            "cards": [
                {
                    "front": "ما معنى `x < y`؟",
                    "back": "أصغر من <tag>",
                    "rtl": True,
                    "lang": "ar",
                }
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "deck.tsv"
            generate_anki.export_cards(deck, out)
            rows = list(csv.reader(out.read_text(encoding="utf-8").splitlines()[3:], delimiter="\t"))
        self.assertEqual(rows[0][0], '<div dir="rtl" lang="ar">ما معنى <code dir="ltr">x &lt; y</code>؟</div>')
        self.assertEqual(rows[0][1], '<div dir="rtl" lang="ar">أصغر من &lt;tag&gt;</div>')

    def test_audit_coverage_zwnj_and_cross_language_warning(self) -> None:
        self.assertIn("برنامه‌نویسی", audit_coverage._tokens("یادگیری برنامه‌نویسی مهم است"))
        extract_data = {
            "source": {"filename": "en.md"},
            "segments": [
                {
                    "id": "seg-1",
                    "title": "Binary Search",
                    "status": "EXTRACTED",
                    "text": "Binary search halves the sorted array on every step.",
                }
            ],
        }
        persian_translation = "جستجوی دودویی در هر مرحله آرایهٔ مرتب‌شده را نصف می‌کند و سرعت بالایی دارد."
        audit = audit_coverage.audit_coverage(extract_data, persian_translation)
        self.assertTrue(audit.get("cross_language_warning"))
        self.assertEqual(audit["segments"][0]["coverage"], "NEEDS_REVIEW")

    def test_generate_report_includes_audit_data(self) -> None:
        extract_data = {
            "source": {"filename": "s.md", "format": ".md", "size_bytes": 10},
            "status_summary": {"EXTRACTED": 1},
            "segments": [{"id": "seg-1", "title": "Intro", "status": "EXTRACTED"}],
            "limitations": [],
        }
        audit_data = {
            "measured_counts": {"FULLY_COVERED": 1},
            "segments": [{"id": "seg-1", "title": "Intro", "coverage": "FULLY_COVERED"}],
        }
        report = generate_report.render_report(extract_data, "Test", ["out.md"], audit_data=audit_data)
        self.assertIn("- `FULLY_COVERED`: 1", report)
        self.assertIn("`seg-1` (Intro): `FULLY_COVERED`", report)

    def test_validate_svg_requires_xmlns(self) -> None:
        errs = validate_svg.validate_svg_text('<svg viewBox="0 0 10 10"><rect/></svg>')
        self.assertTrue(any("xmlns" in e for e in errs))

    def test_learning_state_missing_file_returns_clean_error(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "learning_state.py"), "status", "--file", "/nonexistent/state.json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)
        self.assertIn("ERROR:", proc.stderr)


if __name__ == "__main__":
    unittest.main()
