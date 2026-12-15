# Anki & Flashcard Format Reference

## Card Quality Rules
- Test **one primary concept** per card.
- Write unambiguous questions and concise answers preserving essential qualifications.
- Retain source attribution (`source`, `page`/`section`, `topic`, `difficulty`, `tags`).

## Export Formats
- `.tsv` / `.csv` / `.txt`: Always supported via stdlib (`scripts/generate_anki.py`). Include `#separator:tab` and `#html:true` headers for Anki text import when using `.tsv`/`.txt`.
- `.json`: Structured flashcard data with metadata.
- `.apkg`: Supported **only** when `genanki` is installed (`python3 scripts/generate_anki.py --check-capabilities`). **Never** rename a `.csv` or `.json` file to `.apkg`.

## Persian & Mixed-Script Cards
- Wrap RTL fields in `<div dir="rtl" lang="fa">...</div>` and isolate Latin/math spans with `dir="ltr"`.
