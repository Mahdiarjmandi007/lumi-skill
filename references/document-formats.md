# Document Formats & Extraction Status

## Page / Segment Extraction Statuses

Every page or meaningful segment must carry one status:

- `EXTRACTED`: Successfully extracted.
- `OCR_PROCESSED`: Extracted via OCR.
- `PARTIALLY_READABLE`: Only partial content recovered.
- `UNREADABLE`: Content could not be reliably extracted.
- `VISUAL_ONLY`: Visual content exists (diagrams/formulas/scans) without reliable text interpretation.
- `NEEDS_REVIEW`: Extraction quality is uncertain.

## Capability Probing

Before claiming format support, probe what is actually available in the runtime via `scripts/extract_source.py`:

| Format | Built-in (Stdlib) | Optional Enhancers |
|---|---|---|
| `.txt`, `.md` | Yes (UTF-8 / fallback decode report) | — |
| `.html`, `.htm` | Yes (`html.parser`) | — |
| `.pdf` | No (reported as unsupported if libs absent) | `pymupdf` (`fitz`), `pdfplumber`, `pypdf` |
| `.docx` | No (reported as unsupported if libs absent) | `python-docx` |
| `.pptx` | No (reported as unsupported if libs absent) | `python-pptx` |
| Scanned PDFs / Images | No (marked `VISUAL_ONLY` by `extract_source.py`) | External/manual OCR or visual inspection (not auto-invoked by script) |
