# Persian Typography & RTL Document Guidelines

## Core Typography Rules

1. **Right-to-Left (RTL) Base**: Set `dir="rtl"` and `lang="fa"` on Persian documents and containers.
2. **Half-Space (ZWNJ, `U+200C`)**: Use ZWNJ consistently for prefixes/suffixes (`می‌شود`, `کتاب‌ها`, `برنامه‌نویسی`) rather than full spaces or joined words.
3. **Persian Punctuation & Numerals**:
   - Use Persian comma (`،`), semicolon (`؛`), question mark (`؟`), and guillemets (`«...»`) in Persian prose.
   - Keep code, URLs, Latin identifiers, and mathematical formulas inside LTR spans (`dir="ltr"`, `unicode-bidi: isolate`) so mixed-script lines do not reorder.
4. **Tables & Lists**: Align table headers/cells RTL by default; keep numeric/code columns LTR where appropriate.
5. **Open-Source Fonts**: Prefer verified open-source fonts with full Persian/Arabic + Latin coverage (e.g., **Vazirmatn**, **Sahel**, **Noto Sans Arabic**, **IBM Plex Sans Arabic**, **Vazir Code** for monospace). Verify font availability and license before bundling or embedding.
