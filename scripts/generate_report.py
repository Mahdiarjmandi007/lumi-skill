#!/usr/bin/env python3
"""Generate a structured generation-report.md from extract_source.py JSON output."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def render_report(
    data: dict[str, Any],
    task: str,
    output_files: list[str],
    audit_data: dict[str, Any] | None = None,
) -> str:
    """Render a structured generation report without fabricated metrics."""
    src = data.get("source", {})
    summary = data.get("status_summary", {})
    segments = data.get("segments", [])
    limitations = data.get("limitations", [])
    unreadable = [s for s in segments if s.get("status") in {"UNREADABLE", "PARTIALLY_READABLE", "VISUAL_ONLY", "NEEDS_REVIEW"}]

    lines = [
        "# Lumi Generation Report",
        "",
        f"**Generated**: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}",
        "",
        "## 1. Task Overview",
        f"- Task: {task}",
        "",
        "## 2. Input Files and Sources",
        f"- Filename: `{src.get('filename', 'unknown')}`",
        f"- Format: `{src.get('format', 'unknown')}`",
        f"- Size (bytes): {src.get('size_bytes', 'unknown')}",
        "",
        "## 3. Processing Methods",
        "- Deterministic extraction via `scripts/extract_source.py`.",
        "",
        "## 4. Pages and Sections Processed",
        f"- Total segments/pages inspected: {len(segments)}",
        "",
        "## 5. Extraction Status",
    ]
    for status, count in sorted(summary.items()):
        lines.append(f"- `{status}`: {count}")

    lines.extend([
        "",
        "## 6. Operations Performed",
        "- Format identification, segment/page boundary detection, and status classification.",
        "",
        "## 7. Content Added or Removed",
        "- None (raw extraction and structural audit only).",
        "",
        "## 8. Translation and Summarization Details",
        "- Not applicable for this task.",
        "",
        "## 9. Source-Grounding Classification",
        "- Extracted segments preserve original source provenance (`PRIMARY_SOURCE`).",
        "",
        "## 10. Coverage Audit",
    ])
    if audit_data:
        for cov, cnt in sorted(audit_data.get("measured_counts", {}).items()):
            lines.append(f"- `{cov}`: {cnt}")
        if audit_data.get("cross_language_warning"):
            lines.append("- Cross-language mismatch detected; low lexical overlap units marked `NEEDS_REVIEW`.")
        for seg in audit_data.get("segments", []):
            lines.append(f"- `{seg.get('id')}` ({seg.get('title')}): `{seg.get('coverage')}`")
    else:
        lines.append("- See extraction status summary above; unreadable segments are excluded from coverage claims.")

    lines.extend([
        "",
        "## 11. Validation Results",
        "- Report generated from verified extraction JSON.",
        "",
        "## 12. Known Limitations",
    ])
    if limitations:
        lines.extend(f"- {item}" for item in limitations)
    else:
        lines.append("- None reported.")

    lines.extend(["", "## 13. Unreadable or Ambiguous Content"])
    if unreadable:
        for seg in unreadable:
            lines.append(f"- `{seg.get('id')}` ({seg.get('title')}): `{seg.get('status')}`")
    else:
        lines.append("- None detected.")

    lines.extend([
        "",
        "## 14. Manual Review Recommendations",
        "- Inspect any segments marked `PARTIALLY_READABLE`, `VISUAL_ONLY`, `UNREADABLE`, or `NEEDS_REVIEW`."
        if unreadable
        else "- No manual recovery required for extracted text segments.",
        "",
        "## 15. Generated Output Files",
    ])
    for path in output_files:
        lines.append(f"- `{path}`")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate structured generation-report.md.")
    parser.add_argument("input_json", help="Path to JSON produced by extract_source.py.")
    parser.add_argument("--audit", help="Optional JSON output from audit_coverage.py.")
    parser.add_argument("--output", default="generation-report.md", help="Output markdown report path.")
    parser.add_argument("--task", default="Source analysis and extraction audit", help="Task description.")
    args = parser.parse_args()

    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    audit_data = json.loads(Path(args.audit).read_text(encoding="utf-8")) if args.audit else None
    out_path = Path(args.output)
    out_path.write_text(render_report(data, args.task, [str(out_path)], audit_data=audit_data), encoding="utf-8")
    print(f"OK: wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
