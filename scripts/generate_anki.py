#!/usr/bin/env python3
"""Generate and deduplicate Anki-compatible flashcard exports (.tsv, .csv, .txt, .json, probed .apkg)."""

from __future__ import annotations

import argparse
import csv
import html
import importlib.util
import json
import re
import sys
import zlib
from pathlib import Path
from typing import Any

WS_RE = re.compile(r"\s+")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")


def probe_anki_capabilities() -> dict[str, bool]:
    """Check which Anki export formats are supported in this runtime."""
    return {
        "tsv": True,
        "csv": True,
        "txt": True,
        "json": True,
        "apkg_genanki": importlib.util.find_spec("genanki") is not None,
    }


def _norm_key(text: str) -> str:
    return WS_RE.sub(" ", text.strip().lower())


def deduplicate_cards(cards: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    """Remove exact/normalized duplicate fronts while preserving card order."""
    seen: set[str] = set()
    unique: list[dict[str, Any]] = []
    removed = 0
    for card in cards:
        key = _norm_key(str(card.get("front", "")))
        if key and key in seen:
            removed += 1
            continue
        if key:
            seen.add(key)
        unique.append(card)
    return unique, removed


def _format_field(text: str, rtl: bool, lang: str = "fa") -> str:
    """Escape HTML, isolate inline backtick spans as LTR, and wrap RTL fields."""
    tokens: list[str] = []

    def _stash(match: re.Match[str]) -> str:
        tokens.append(f'<code dir="ltr">{html.escape(match.group(1))}</code>')
        return f"\x00CODE{len(tokens) - 1}\x00"

    escaped = html.escape(CODE_SPAN_RE.sub(_stash, text))
    for idx, tok in enumerate(tokens):
        escaped = escaped.replace(f"\x00CODE{idx}\x00", tok)
    return f'<div dir="rtl" lang="{html.escape(lang)}">{escaped}</div>' if rtl else escaped


def export_cards(
    deck: dict[str, Any],
    output: Path,
    fmt: str | None = None,
) -> tuple[Path, int]:
    """Deduplicate cards and export to .tsv, .csv, .txt, .json, or .apkg (if genanki installed)."""
    target_fmt = (fmt or output.suffix.lstrip(".") or "tsv").lower()
    caps = probe_anki_capabilities()
    cards, dup_count = deduplicate_cards(list(deck.get("cards", [])))
    deck_name = str(deck.get("deck_name", "Lumi Deck"))
    output.parent.mkdir(parents=True, exist_ok=True)

    if target_fmt == "json":
        payload = {"deck_name": deck_name, "cards": cards, "duplicates_removed": dup_count}
        if "lang" in deck:
            payload["lang"] = deck["lang"]
        output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return output, dup_count

    if target_fmt in {"tsv", "txt", "csv"}:
        delim = "," if target_fmt == "csv" else "\t"
        with output.open("w", encoding="utf-8", newline="") as fh:
            if target_fmt in {"tsv", "txt"}:
                fh.write("#separator:tab\n#html:true\n#tags column:3\n")
            writer = csv.writer(fh, delimiter=delim)
            if target_fmt == "csv":
                writer.writerow(["front", "back", "tags", "source"])
            for card in cards:
                rtl = bool(card.get("rtl", False))
                card_lang = str(card.get("lang") or deck.get("lang") or "fa")
                front = _format_field(str(card.get("front", "")), rtl, lang=card_lang)
                back = _format_field(str(card.get("back", "")), rtl, lang=card_lang)
                tags = " ".join(str(t) for t in card.get("tags", []))
                if target_fmt == "csv":
                    writer.writerow([front, back, tags, str(card.get("source", ""))])
                else:
                    writer.writerow([front, back, tags])
        return output, dup_count

    if target_fmt == "apkg":
        if not caps["apkg_genanki"]:
            raise RuntimeError(
                "APKG export unavailable: 'genanki' is not installed. Export as .tsv instead."
            )
        import genanki  # type: ignore

        deck_id = zlib.crc32(deck_name.encode("utf-8")) & 0x7FFFFFFF
        model = genanki.Model(
            1607392319,
            "Lumi Basic",
            fields=[{"name": "Front"}, {"name": "Back"}],
            templates=[{
                "name": "Card 1",
                "qfmt": "{{Front}}",
                "afmt": "{{FrontSide}}<hr id='answer'>{{Back}}",
            }],
        )
        anki_deck = genanki.Deck(deck_id, deck_name)
        for card in cards:
            rtl = bool(card.get("rtl", False))
            card_lang = str(card.get("lang") or deck.get("lang") or "fa")
            note = genanki.Note(
                model=model,
                fields=[
                    _format_field(str(card.get("front", "")), rtl, lang=card_lang),
                    _format_field(str(card.get("back", "")), rtl, lang=card_lang),
                ],
                tags=[str(t).replace(" ", "_") for t in card.get("tags", [])],
            )
            anki_deck.add_note(note)
        genanki.Package(anki_deck).write_to_file(str(output))
        return output, dup_count

    raise ValueError(f"Unsupported flashcard export format: '{target_fmt}'.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate and deduplicate Anki flashcard exports.")
    parser.add_argument("deck_json", nargs="?", help="Path to JSON deck file.")
    parser.add_argument("--output", "-o", help="Output path (.tsv, .csv, .txt, .json, .apkg).")
    parser.add_argument("--format", "-f", help="Override output format.")
    parser.add_argument("--check-capabilities", action="store_true", help="Print Anki export capabilities.")
    args = parser.parse_args()

    if args.check_capabilities:
        print(json.dumps({"capabilities": probe_anki_capabilities()}, indent=2))
        return 0

    if not args.deck_json or not args.output:
        parser.error("Provide deck_json and --output, or --check-capabilities.")
        return 2

    deck = json.loads(Path(args.deck_json).read_text(encoding="utf-8"))
    try:
        out, dups = export_cards(deck, Path(args.output), fmt=args.format)
    except (RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"OK: exported {out} (duplicates removed: {dups})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
