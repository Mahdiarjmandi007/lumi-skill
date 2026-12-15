#!/usr/bin/env python3
"""Validate Lumi repository-root Skill structure, metadata, and relative links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\((\.[^)#\s]+)(?:#[^)]*)?\)")
ROOT_DOCS = ("SKILL.md", "README.md", "README.fa.md", "README.ar.md", "CONTRIBUTING.md")
SCAN_DIRS = ("commands", "workflows", "references")


def _unquote(val: str) -> str:
    if len(val) >= 2 and val[0] == val[-1] and val[0] in {"'", '"'}:
        return val[1:-1]
    return val


def _parse_yaml_subset(raw: str) -> dict:
    """Parse simple YAML frontmatter (scalars, >- / | blocks, 1-level maps) using stdlib only."""
    data: dict = {}
    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if line[0].isspace() or ":" not in line:
            i += 1
            continue
        key, _, rest = line.partition(":")
        key = key.strip()
        val = rest.strip()
        if val in {">-", ">", "|-", "|"}:
            fold = val.startswith(">")
            block: list[str] = []
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            joined = " ".join(p for p in block if p) if fold else "\n".join(block).strip()
            data[key] = joined
            continue
        if not val:
            nested: dict[str, str] = {}
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                sub = lines[i].strip()
                if sub and not sub.startswith("#") and ":" in sub:
                    sk, _, sv = sub.partition(":")
                    nested[sk.strip()] = _unquote(sv.strip())
                i += 1
            data[key] = nested
            continue
        data[key] = _unquote(val)
        i += 1
    return data


def parse_frontmatter(text: str) -> dict:
    """Extract YAML frontmatter from SKILL.md (using PyYAML if present, else stdlib fallback)."""
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter ('---').")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is missing closing '---'.")
    raw = text[4:end]
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw)
    except ImportError:
        data = _parse_yaml_subset(raw)
    if not isinstance(data, dict):
        raise ValueError("SKILL.md frontmatter must be a YAML mapping.")
    return data


def validate_frontmatter(meta: dict) -> list[str]:
    """Validate agentskills.io frontmatter constraints."""
    errors: list[str] = []
    name = meta.get("name")
    if not isinstance(name, str) or not (1 <= len(name) <= 64) or not NAME_RE.match(name):
        errors.append(
            "Invalid 'name': must be 1-64 lowercase alphanumeric/hyphen chars, "
            "not starting/ending with '-'."
        )

    desc = meta.get("description")
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
        errors.append("Invalid 'description': must be a non-empty string <= 1024 chars.")

    compat = meta.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
        errors.append("Invalid 'compatibility': must be a string <= 500 chars.")

    return errors


def check_links(root: Path) -> list[str]:
    """Verify all relative markdown links in root docs and skill subdirectories exist."""
    errors: list[str] = []
    md_files = [root / name for name in ROOT_DOCS if (root / name).is_file()]
    for sub in SCAN_DIRS:
        sub_dir = root / sub
        if sub_dir.is_dir():
            md_files.extend(sorted(sub_dir.glob("*.md")))

    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(content):
            rel_target = match.group(1)
            resolved = (md_file.parent / rel_target).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken link in {md_file.relative_to(root)}: {rel_target}"
                )
    return errors


def check_architecture(root: Path) -> list[str]:
    """Ensure repository-root Skill architecture with no nested duplicates."""
    errors: list[str] = []
    nested_lumi = root / "lumi" / "SKILL.md"
    if nested_lumi.exists():
        errors.append("Architecture violation: nested lumi/SKILL.md must not exist.")

    agy_link = root / ".agents" / "skills" / "lumi"
    if agy_link.exists():
        if (agy_link / "SKILL.md").resolve() != (root / "SKILL.md").resolve():
            errors.append(
                ".agents/skills/lumi/SKILL.md does not resolve to repository-root SKILL.md."
            )
    return errors


def validate_repo(root: Path) -> list[str]:
    """Run all validation checks and return a list of error messages."""
    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        return ["Missing required SKILL.md at repository root."]

    errors: list[str] = []
    try:
        meta = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        errors.extend(validate_frontmatter(meta))
    except (ValueError, RuntimeError) as exc:
        errors.append(str(exc))

    errors.extend(check_architecture(root))
    errors.extend(check_links(root))
    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors = validate_repo(root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: {root / 'SKILL.md'} passed Agent Skills & architecture validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
