# `/lumi-summary` — Generate Summaries

Generate multi-depth summaries preserving central meaning, qualifications, and relationships.

## Supported Depths

- `one-page`: High-density single-page overview
- `concise`: Key takeaways and formulas only
- `standard`: Balanced section-by-section summary (default)
- `comprehensive`: Detailed coverage of concepts, examples, and caveats
- `concept-oriented`: Organized around mental models and relationships
- `exam-oriented`: Focused on testable definitions, distinctions, and common mistakes

## Execution Steps

1. Extract source structure via [workflows/source-analysis.md](../workflows/source-analysis.md).
2. Summarize each readable segment while preserving page/section references.
3. Explicitly list any `UNREADABLE` or omitted sections; never fabricate missing parts.
4. For Persian summaries, apply [references/persian-typography.md](../references/persian-typography.md).
