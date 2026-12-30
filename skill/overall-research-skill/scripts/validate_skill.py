#!/usr/bin/env python3
"""Validate skill frontmatter rules, LF line endings, and relative Markdown links.

Mirrors the frontmatter checks in Anthropic's quick_validate.py (name/description/
allowed keys/compatibility) without requiring external dependencies when PyYAML
is absent (uses PyYAML when installed, falls back to a strict minimal parser for
simple key: value YAML frontmatter).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
NAME_RE = re.compile(r"^[a-z0-9-]+$")
REL_LINK_RE = re.compile(r"\((\.\.?/[^)#\s]+)")


def parse_frontmatter(yaml_text: str) -> dict[str, object]:
    try:
        import yaml  # type: ignore[import-not-found]
    except ImportError:
        result: dict[str, object] = {}
        for line in yaml_text.splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            if ":" not in line:
                raise ValueError(f"Unsupported YAML line without PyYAML installed: {line!r}")
            key, val = line.split(":", 1)
            result[key.strip()] = val.strip().strip("'\"")
        return result

    parsed = yaml.safe_load(yaml_text)
    if not isinstance(parsed, dict):
        raise ValueError("Frontmatter must be a YAML dictionary")
    return parsed


def validate_skill_dir(skill_dir: Path) -> tuple[bool, list[str]]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return False, [f"SKILL.md not found in {skill_dir}"]

    raw = skill_md.read_bytes()
    if b"\r\n" in raw:
        errors.append("SKILL.md contains CRLF line endings; convert to LF")

    content = raw.decode("utf-8")
    if not content.startswith("---"):
        return False, errors + ["No YAML frontmatter found in SKILL.md"]

    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False, errors + ["Invalid frontmatter format (expected ---\\n...\\n---)"]

    try:
        fm = parse_frontmatter(match.group(1))
    except Exception as exc:
        return False, errors + [f"Invalid YAML frontmatter: {exc}"]

    extra_keys = sorted(set(fm.keys()) - ALLOWED_KEYS)
    if extra_keys:
        errors.append(f"Unexpected frontmatter key(s): {', '.join(extra_keys)}")

    for required in ("name", "description"):
        if required not in fm:
            errors.append(f"Missing required frontmatter key: '{required}'")

    name = fm.get("name")
    if isinstance(name, str):
        n = name.strip()
        if not NAME_RE.match(n) or n.startswith("-") or n.endswith("-") or "--" in n:
            errors.append(f"Invalid name '{n}' (use lowercase kebab-case without leading/trailing/-- hyphens)")
        if len(n) > 64:
            errors.append(f"name too long ({len(n)} > 64)")
    elif "name" in fm:
        errors.append(f"name must be a string, got {type(name).__name__}")

    desc = fm.get("description")
    if isinstance(desc, str):
        d = desc.strip()
        if "<" in d or ">" in d:
            errors.append("description cannot contain '<' or '>'")
        if len(d) > 1024:
            errors.append(f"description too long ({len(d)} > 1024)")
    elif "description" in fm:
        errors.append(f"description must be a string, got {type(desc).__name__}")

    compat = fm.get("compatibility")
    if compat is not None:
        if not isinstance(compat, str):
            errors.append(f"compatibility must be a string, got {type(compat).__name__}")
        elif len(compat) > 500:
            errors.append(f"compatibility too long ({len(compat)} > 500)")

    # Validate LF and relative links across all Markdown files in the skill.
    for md in sorted(skill_dir.rglob("*.md")):
        md_raw = md.read_bytes()
        if md != skill_md and b"\r\n" in md_raw:
            errors.append(f"CRLF detected in {md.relative_to(skill_dir)}")
        md_text = md_raw.decode("utf-8")
        for rel in REL_LINK_RE.findall(md_text):
            target = (md.parent / rel).resolve()
            if not target.exists():
                errors.append(f"Broken relative link in {md.relative_to(skill_dir)}: {rel}")

    return len(errors) == 0, errors


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    ok, errors = validate_skill_dir(target)
    if ok:
        print(f"VALID: {target}")
        return 0
    print(f"INVALID: {target}")
    for err in errors:
        print(f"  - {err}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
