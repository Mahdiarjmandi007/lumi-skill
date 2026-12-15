# `/lumi-translate` — Educational Translation

Translate educational content while preserving technical accuracy, notation, and structure.

## Usage

`/lumi-translate <source> [--to fa|en|...] [--mode FAITHFUL|EDUCATIONAL|SIMPLIFIED|EXPLAINED|BILINGUAL]`

## Execution Steps

Follow [workflows/translation.md](../workflows/translation.md):
1. Extract source text and structure via `scripts/extract_source.py`.
2. Apply the requested translation mode (default: `EDUCATIONAL`).
3. Preserve formulas, code, citations, and tables; flag ambiguous passages (`UNCERTAIN`).
4. For Persian (`fa`), follow [references/persian-typography.md](../references/persian-typography.md) and export RTL HTML/Markdown via `scripts/export_document.py --rtl`.
