#!/usr/bin/env python3
"""Export educational Markdown content to Markdown, RTL-aware HTML, or probed PDF/DOCX."""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$")
OL_ITEM_RE = re.compile(r"^\s*\d+\.\s+(.+)$")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)")
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$")


def probe_export_capabilities() -> dict[str, bool]:
    """Probe available export backends in the current runtime."""
    return {
        "md": True,
        "html": True,
        "pdf_weasyprint": importlib.util.find_spec("weasyprint") is not None,
        "docx_python_docx": importlib.util.find_spec("docx") is not None,
    }


def _inline_to_html(text: str) -> str:
    """Escape HTML, convert bold/italic/links, and isolate inline code spans as LTR."""
    code_tokens: list[str] = []

    def _stash_code(match: re.Match[str]) -> str:
        code_tokens.append(f'<code dir="ltr" class="bidi-ltr">{html.escape(match.group(1))}</code>')
        return f"\x00CODE{len(code_tokens) - 1}\x00"

    stashed = CODE_SPAN_RE.sub(_stash_code, text)
    escaped = html.escape(stashed)
    escaped = LINK_RE.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', escaped)
    escaped = BOLD_RE.sub(r"<strong>\1</strong>", escaped)
    escaped = ITALIC_RE.sub(r"<em>\1</em>", escaped)
    for idx, tok in enumerate(code_tokens):
        escaped = escaped.replace(f"\x00CODE{idx}\x00", tok)
    return escaped


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def markdown_to_html_body(md_text: str) -> str:
    """Convert Markdown (headings, lists, blockquotes, tables, code fences, inline styles) to HTML."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    list_tag: str | None = None
    in_quote = False
    i = 0

    def close_blocks() -> None:
        nonlocal list_tag, in_quote
        if list_tag:
            out.append(f"</{list_tag}>")
            list_tag = None
        if in_quote:
            out.append("</blockquote>")
            in_quote = False

    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            close_blocks()
            if not in_code:
                out.append('<pre dir="ltr" class="bidi-ltr"><code>')
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            i += 1
            continue
        if in_code:
            out.append(html.escape(line))
            i += 1
            continue

        if "|" in line and i + 1 < len(lines) and TABLE_SEP_RE.match(lines[i + 1]):
            close_blocks()
            headers = _split_table_row(line)
            out.append("<table><thead><tr>" + "".join(f"<th>{_inline_to_html(h)}</th>" for h in headers) + "</tr></thead><tbody>")
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                cells = _split_table_row(lines[i])
                out.append("<tr>" + "".join(f"<td>{_inline_to_html(c)}</td>" for c in cells) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue

        m = HEADING_RE.match(line)
        ol_m = OL_ITEM_RE.match(line)
        if m:
            close_blocks()
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{_inline_to_html(m.group(2))}</h{lvl}>")
        elif line.lstrip().startswith(("- ", "* ")):
            if in_quote:
                out.append("</blockquote>")
                in_quote = False
            if list_tag != "ul":
                if list_tag:
                    out.append(f"</{list_tag}>")
                out.append("<ul>")
                list_tag = "ul"
            out.append(f"<li>{_inline_to_html(line.lstrip()[2:])}</li>")
        elif ol_m:
            if in_quote:
                out.append("</blockquote>")
                in_quote = False
            if list_tag != "ol":
                if list_tag:
                    out.append(f"</{list_tag}>")
                out.append("<ol>")
                list_tag = "ol"
            out.append(f"<li>{_inline_to_html(ol_m.group(1))}</li>")
        elif line.lstrip().startswith(">"):
            if list_tag:
                out.append(f"</{list_tag}>")
                list_tag = None
            if not in_quote:
                out.append("<blockquote>")
                in_quote = True
            qtext = line.lstrip()[1:].lstrip()
            if qtext:
                out.append(f"<p>{_inline_to_html(qtext)}</p>")
        elif not line.strip():
            close_blocks()
        else:
            close_blocks()
            out.append(f"<p>{_inline_to_html(line)}</p>")
        i += 1

    close_blocks()
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def render_html(md_text: str, title: str, rtl: bool = False, lang: str = "en") -> str:
    """Wrap Markdown body in a clean, print-ready, RTL/LTR-aware HTML document."""
    direction = "rtl" if rtl else "ltr"
    eff_lang = "fa" if (rtl and lang == "en") else lang
    font_stack = (
        "'Vazirmatn', 'Sahel', 'Noto Sans Arabic', Tahoma, sans-serif"
        if rtl
        else "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    )
    body = markdown_to_html_body(md_text)
    return (
        f'<!DOCTYPE html>\n<html lang="{html.escape(eff_lang)}" dir="{direction}">\n<head>\n'
        f'  <meta charset="utf-8">\n'
        f'  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"  <title>{html.escape(title)}</title>\n"
        f"  <style>\n"
        f"    body {{ font-family: {font_stack}; max-width: 78ch; margin: 2rem auto; "
        f"padding: 0 1.25rem; line-height: 1.75; color: #1a1a1a; }}\n"
        f"    .bidi-ltr {{ unicode-bidi: isolate; direction: ltr; }}\n"
        f"    pre {{ background: #f6f8fa; padding: 0.9rem; border-radius: 6px; overflow-x: auto; }}\n"
        f"    code {{ font-family: 'Vazir Code', ui-monospace, monospace; font-size: 0.92em; }}\n"
        f"    blockquote {{ border-inline-start: 3px solid #cbd5e1; margin: 1rem 0; padding: 0.25rem 1rem; color: #475569; }}\n"
        f"    table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; }}\n"
        f"    th, td {{ border: 1px solid #cbd5e1; padding: 0.45rem 0.7rem; text-align: start; }}\n"
        f"    th {{ background: #f8fafc; }}\n"
        f"    @media print {{ body {{ margin: 0; max-width: none; }} }}\n"
        f"  </style>\n</head>\n<body>\n{body}\n</body>\n</html>\n"
    )


def export_document(
    md_text: str,
    output: Path,
    fmt: str | None = None,
    title: str = "Lumi Study Document",
    rtl: bool = False,
    lang: str = "en",
) -> Path:
    """Export Markdown content to the requested format; fail explicitly if backend missing."""
    target_fmt = (fmt or output.suffix.lstrip(".") or "md").lower()
    caps = probe_export_capabilities()
    output.parent.mkdir(parents=True, exist_ok=True)

    if target_fmt in {"md", "markdown"}:
        output.write_text(md_text, encoding="utf-8")
        return output

    if target_fmt in {"html", "htm"}:
        output.write_text(render_html(md_text, title=title, rtl=rtl, lang=lang), encoding="utf-8")
        return output

    if target_fmt == "pdf":
        if not caps["pdf_weasyprint"]:
            raise RuntimeError("PDF export unavailable: 'weasyprint' is not installed.")
        import weasyprint  # type: ignore

        html_str = render_html(md_text, title=title, rtl=rtl, lang=lang)
        weasyprint.HTML(string=html_str).write_pdf(str(output))
        return output

    if target_fmt == "docx":
        if not caps["docx_python_docx"]:
            raise RuntimeError("DOCX export unavailable: 'python-docx' is not installed.")
        import docx  # type: ignore
        from docx.oxml import OxmlElement  # type: ignore

        doc = docx.Document()
        for line in md_text.splitlines():
            m = HEADING_RE.match(line)
            if m:
                para = doc.add_heading(m.group(2), level=min(len(m.group(1)), 4))
            elif line.strip():
                para = doc.add_paragraph(line)
            else:
                continue
            if rtl:
                para._p.get_or_add_pPr().append(OxmlElement("w:bidi"))
        doc.save(str(output))
        return output

    raise ValueError(f"Unsupported export format: '{target_fmt}'.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Export Lumi educational Markdown documents.")
    parser.add_argument("input_md", nargs="?", help="Input Markdown file.")
    parser.add_argument("--output", "-o", help="Output file path.")
    parser.add_argument("--format", "-f", help="Target format (md, html, pdf, docx).")
    parser.add_argument("--title", default="Lumi Study Document", help="Document title.")
    parser.add_argument("--rtl", action="store_true", help="Enable RTL layout (e.g., Persian).")
    parser.add_argument("--lang", default="en", help="HTML lang attribute (defaults to 'fa' if --rtl).")
    parser.add_argument("--check-capabilities", action="store_true", help="Print export capabilities.")
    args = parser.parse_args()

    if args.check_capabilities:
        print(json.dumps({"capabilities": probe_export_capabilities()}, indent=2))
        return 0

    if not args.input_md or not args.output:
        parser.error("Provide input_md and --output, or --check-capabilities.")
        return 2

    md_text = Path(args.input_md).read_text(encoding="utf-8")
    try:
        out = export_document(
            md_text,
            Path(args.output),
            fmt=args.format,
            title=args.title,
            rtl=args.rtl,
            lang=args.lang,
        )
    except (RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"OK: exported {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
