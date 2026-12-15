# `/lumi-cards` — Flashcards & Anki Decks

Generate active-recall flashcards and export Anki-compatible decks.

## Execution Steps

Follow [workflows/flashcard-generation.md](../workflows/flashcard-generation.md):
1. Extract atomic concepts from sources or topics (preserve `source`, `page`/`section`, `tags`).
2. Generate focused cards (Basic, Reversed, Cloze, Definition, Formula) per [references/anki-format.md](../references/anki-format.md).
3. Export and deduplicate via `python3 scripts/generate_anki.py <deck.json> --output <deck.tsv|csv|txt|json|apkg>`.
4. If `.apkg` is requested without `genanki`, report the missing dependency and export `.tsv` (Anki's native import format) as the reliable alternative.
