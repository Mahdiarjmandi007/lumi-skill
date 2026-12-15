# Workflow: Educational Translation

1. **Analyze Source**: Extract segments via [source-analysis.md](./source-analysis.md) and preserve original headings, citations, tables, and math notation.
2. **Select Translation Mode**:
   - `FAITHFUL`: Closest preservation of original meaning and structure.
   - `EDUCATIONAL`: Natural, clear academic prose.
   - `SIMPLIFIED`: Accessible wording without dropping essential qualifications.
   - `EXPLAINED`: Includes brief inline/sidebar explanations for difficult terms.
   - `BILINGUAL`: Side-by-side or interleaved original + translation with bilingual glossary.
3. **Translate & Enforce Typography**:
   - Maintain consistent terminology; keep original English terms in parentheses on first use when helpful.
   - For Persian outputs, strictly apply [references/persian-typography.md](../references/persian-typography.md).
   - Flag ambiguous source passages (`UNCERTAIN`) instead of guessing.
4. **Export & Audit**:
   - Export via `scripts/export_document.py` (using `--rtl` for Persian).
   - Verify no sections were silently omitted and all math/code spans remain intact.
