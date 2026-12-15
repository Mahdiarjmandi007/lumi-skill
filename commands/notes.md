# `/lumi-notes` — Organize & Combine Study Notes

Combine textbooks, lecture slides, and personal notes with explicit provenance.

## Execution Steps

1. Analyze each source with `scripts/extract_source.py` and tag provenance:
   - `PRIMARY_SOURCE` (textbook / official syllabus)
   - `SECONDARY_SOURCE` (lecture slides / reference)
   - `PERSONAL_NOTE` (learner notes)
2. Organize by topic or chapter, extract highlights/definitions, and deduplicate overlapping points.
3. **Conflict Resolution**: When sources disagree, show both claims with their provenance and explain the difference (terminology, assumptions, or contradiction). Never let personal notes silently override an authoritative textbook; ask the learner if authority is unclear.
4. Export via `scripts/export_document.py` if requested.
