# SVG & Visual Diagram Guidelines

## Visual Accuracy (Non-Negotiable)
- Never fabricate diagrams, relationships, or chart data points.
- If source data is insufficient for a chart or diagram, state what is missing instead of inventing values.

## SVG Technical Requirements
- Valid XML with `<svg xmlns="http://www.w3.org/2000/svg" ...>` root element.
- Explicit `viewBox` (or `width` and `height`).
- Readable typography, accessible contrast, non-overlapping labels, and meaningful `id` attributes.
- Validate every generated SVG with `python3 scripts/validate_svg.py <file.svg>` before claiming it is valid.
