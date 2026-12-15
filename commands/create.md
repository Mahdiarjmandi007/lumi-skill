# `/lumi-create` — Generate Educational Materials

Create structured study materials from sources or topics.

## Supported Output Types

- Educational textbook chapters (objectives, prerequisites, definitions, formulas, worked examples, exercises, summary, references)
- Exam revision notes (no fabricated exam predictions)
- Conceptual study notes (why it exists, how it works, relations, limitations)
- Practice workbooks (answers kept separate when requested)
- Bilingual learning materials (e.g., Persian-English with glossary)
- Formula sheets, cheat sheets, glossaries, comparison tables, study guides

## Execution Steps

Follow [workflows/content-generation.md](../workflows/content-generation.md):
1. Analyze provided sources with `scripts/extract_source.py`.
2. Clarify target format, depth, and language only if ambiguous.
3. Generate grounded content (`SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`).
4. Export to `.md` or `.html` (or probed `.docx`/`.pdf`) via `scripts/export_document.py`.
5. Run `scripts/generate_report.py` when generating substantial materials.
