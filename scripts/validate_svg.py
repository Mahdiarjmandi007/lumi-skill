#!/usr/bin/env python3
"""Validate SVG files for well-formed XML, <svg> root, and explicit dimensions."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path


SVG_NS = "http://www.w3.org/2000/svg"


def validate_svg_text(svg_text: str) -> list[str]:
    """Return a list of validation errors for an SVG string (empty list = valid)."""
    errors: list[str] = []
    try:
        root = ET.fromstring(svg_text)
    except ET.ParseError as exc:
        return [f"Malformed XML: {exc}"]

    if root.tag != f"{{{SVG_NS}}}svg":
        local = root.tag.split("}")[-1]
        if local == "svg":
            errors.append(f"Root <svg> must declare xmlns='{SVG_NS}'.")
        else:
            errors.append(f"Root element must be <svg>, found <{local}>.")

    has_viewbox = bool(root.attrib.get("viewBox"))
    has_wh = bool(root.attrib.get("width") and root.attrib.get("height"))
    if not (has_viewbox or has_wh):
        errors.append("SVG must define 'viewBox' or both 'width' and 'height'.")

    if len(list(root)) == 0:
        errors.append("SVG contains no child elements.")

    return errors


def validate_svg_file(path: Path) -> list[str]:
    """Validate an SVG file on disk."""
    if not path.is_file():
        return [f"File not found: {path}"]
    return validate_svg_text(path.read_text(encoding="utf-8"))


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: validate_svg.py <file.svg>", file=sys.stderr)
        return 2
    errors = validate_svg_file(Path(sys.argv[1]))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: {sys.argv[1]} is valid SVG.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
