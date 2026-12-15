# `/lumi-map` — Concept Maps & Diagrams

Transform source-grounded concepts and relationships into SVG diagrams.

## Execution Steps

Follow [workflows/visual-generation.md](../workflows/visual-generation.md):
1. Identify concepts, hierarchy, and relationships strictly from sources (or mark `SUPPLEMENTARY`).
2. Generate clean, accessible SVG markup per [references/svg-guidelines.md](../references/svg-guidelines.md).
3. Validate with `python3 scripts/validate_svg.py <file.svg>` before reporting completion.
