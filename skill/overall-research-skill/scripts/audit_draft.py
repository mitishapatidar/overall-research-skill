#!/usr/bin/env python3
"""Deterministic draft auditor for research manuscripts (.md / .tex) and optional .bib.

Checks:
1. Unresolved placeholders ([INSERT ...], [VERIFY ...], [MISSING ...], TODO, TBD, FIXME, ??)
2. Duplicate BibTeX keys (when --bib is provided)
3. Missing citation keys (cited in draft, absent from .bib)
4. Unused BibTeX entries (present in .bib, never cited in draft)

Stdlib-only; works on Windows, macOS, and Linux.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

PLACEHOLDER_PATTERNS = [
    ("bracket_marker", re.compile(r"\[(?:INSERT|VERIFY|MISSING)[^\]]*\]", re.IGNORECASE)),
    ("todo_tbd", re.compile(r"\b(?:TODO|TBD|FIXME)\b")),
    ("double_q", re.compile(r"\?\?")),
]

LATEX_CITE_RE = re.compile(
    r"\\(?:no|auto|text|super|foot|paren|full)?cite[a-zA-Z*]*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}"
)
PANDOC_BRACKET_RE = re.compile(r"\[([^\]\n]*@[^\]\n]+)\]")
PANDOC_KEY_RE = re.compile(r"(?<![A-Za-z0-9._%+\-\\])@([A-Za-z][A-Za-z0-9_:\-]*)(?!\.[A-Za-z]{2,})")
BIB_ENTRY_RE = re.compile(r"(?:^|[}\s])@([A-Za-z]+)\s*\{\s*([^,\s}]+)\s*,")
NON_CITE_BIB_TYPES = {"comment", "preamble", "string"}

FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")

CREDIT_ROLES = (
    r"Conceptualization|Data curation|Formal analysis|Funding acquisition|Investigation|"
    r"Methodology|Project administration|Resources|Software|Supervision|Validation|"
    r"Visualization|Writing\s*[-\u2013\u2014]\s*original draft|Writing\s*[-\u2013\u2014]\s*review\s*(?:&|and)\s*editing"
)
DUP_CREDIT_RE = re.compile(rf"\b({CREDIT_ROLES})\s*,\s*\1\b", re.IGNORECASE)
FUNDING_NONE_RE = re.compile(r"\b(?:no external funding|no funding (?:has been |was )?received|received no funding)\b", re.IGNORECASE)
FUNDING_GRANT_RE = re.compile(r"\b(?:supported by|funded by|grant\s+(?:no\.?\s*|id\s*)?[A-Z0-9][A-Z0-9\-/]{2,})\b", re.IGNORECASE)
DATA_NONE_RE = re.compile(r"\bno datasets? (?:were|was) generated or analys(?:ed|ized)\b", re.IGNORECASE)
EMPIRICAL_SAMPLE_RE = re.compile(r"\b(?:survey|participants?|households?|patients?|interviews?|cohort|randomized|n\s*=\s*\d+)\b", re.IGNORECASE)
UNIT_SCM_RE = re.compile(r"\bS\s*cm(?![\^\-\u207b\u00b9\u22120-9])")
HEADING_RE = re.compile(r"^#{2,4}\s+(.+)$", re.MULTILINE)
SECTION_NUM_REF_RE = re.compile(r"\b(?:Section|Sect\.)\s+\d+\b")


def strip_markdown_code(text: str) -> str:
    """Replace fenced and inline code blocks with spaces, preserving line count."""
    def blank(match: re.Match[str]) -> str:
        return "".join("\n" if ch == "\n" else " " for ch in match.group(0))

    return INLINE_CODE_RE.sub(blank, FENCED_CODE_RE.sub(blank, text))


def find_placeholders(text: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for kind, pattern in PLACEHOLDER_PATTERNS:
            for match in pattern.finditer(line):
                findings.append({"line": lineno, "kind": kind, "match": match.group(0)})
    return findings


REF_HEADING_RE = re.compile(r"^#{1,6}\s*(?:\d+\.?\s*)?(?:references|bibliography)\s*$", re.IGNORECASE | re.MULTILINE)
REF_ENTRY_RE = re.compile(r"^\s*(?:[-*]\s*)?(?:\[(\d+)\]|(\d+)\.)\s+\S", re.MULTILINE)
NUM_CITE_RE = re.compile(r"(?<![\w\]])\[(\d{1,3}(?:\s*[,\-\u2013]\s*\d{1,3})*)\](?![(\[:])")


def check_numbered(draft_text: str, suffix: str) -> dict[str, list[int]]:
    """Match IEEE-style [n] markers against the numbered reference list (Markdown only)."""
    empty: dict[str, list[int]] = {"cited": [], "missing": [], "unused": [], "duplicate": [], "no_list": []}
    if suffix.lower() not in {".md", ".markdown"}:
        return empty
    text = strip_markdown_code(draft_text)
    head = REF_HEADING_RE.search(text)
    body = text[: head.start()] if head else text
    cited: set[int] = set()
    for match in NUM_CITE_RE.finditer(body):
        numbers: list[int] = []
        for part in match.group(1).split(","):
            ends = [int(x) for x in re.split(r"[\-\u2013]", part)]
            numbers.extend(range(ends[0], ends[-1] + 1))
        if 0 not in numbers:
            cited.update(numbers)
    if not head:
        return {**empty, "cited": sorted(cited), "no_list": sorted(cited)}
    listed = [int(a or b) for a, b in REF_ENTRY_RE.findall(re.split(r"^#{1,6}\s", text[head.end():], maxsplit=1, flags=re.MULTILINE)[0])]
    return {
        "cited": sorted(cited),
        "missing": sorted(cited - set(listed)),
        "unused": sorted(set(listed) - cited),
        "duplicate": sorted(n for n, c in Counter(listed).items() if c > 1),
        "no_list": [],
    }


def extract_bib_keys(bib_text: str) -> tuple[list[str], list[str]]:
    keys: list[str] = []
    for match in BIB_ENTRY_RE.finditer(bib_text):
        entry_type = match.group(1).lower()
        if entry_type in NON_CITE_BIB_TYPES:
            continue
        keys.append(match.group(2))
    counts = Counter(keys)
    duplicates = sorted(k for k, c in counts.items() if c > 1)
    return sorted(set(keys)), duplicates


def extract_draft_citations(draft_text: str, suffix: str) -> list[str]:
    text = strip_markdown_code(draft_text) if suffix.lower() in {".md", ".markdown"} else draft_text
    found: set[str] = set()

    for match in LATEX_CITE_RE.finditer(text):
        for raw_key in match.group(1).split(","):
            key = raw_key.strip()
            if key:
                found.add(key)

    if suffix.lower() in {".md", ".markdown"}:
        for bracket in PANDOC_BRACKET_RE.finditer(text):
            for key_match in PANDOC_KEY_RE.finditer(bracket.group(1)):
                found.add(key_match.group(1))
        # Narrative citations like "As @smith2024 showed" outside brackets/emails.
        stripped_brackets = PANDOC_BRACKET_RE.sub(" ", text)
        for key_match in PANDOC_KEY_RE.finditer(stripped_brackets):
            found.add(key_match.group(1))

    return sorted(found)


def find_qa_warnings(draft_text: str, suffix: str) -> list[dict[str, object]]:
    """Warning-only checks derived from recurring defects in 100 full-text OA papers."""
    text = strip_markdown_code(draft_text) if suffix.lower() in {".md", ".markdown"} else draft_text
    warnings: list[dict[str, object]] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if FUNDING_NONE_RE.search(line) and FUNDING_GRANT_RE.search(line):
            warnings.append({"line": lineno, "kind": "funding_contradiction", "message": "Line says no funding received while also naming a funder/grant."})
        for match in DUP_CREDIT_RE.finditer(line):
            warnings.append({"line": lineno, "kind": "duplicate_credit_role", "message": f"Duplicated CRediT role: {match.group(0)}"})
        for match in UNIT_SCM_RE.finditer(line):
            warnings.append({"line": lineno, "kind": "unit_exponent_check", "message": "Possible missing exponent on 'S cm' (check if conductivity should be S cm^-1)."})
    if DATA_NONE_RE.search(text) and EMPIRICAL_SAMPLE_RE.search(text):
        line_no = next((i for i, l in enumerate(text.splitlines(), 1) if DATA_NONE_RE.search(l)), 1)
        warnings.append({"line": line_no, "kind": "data_boilerplate_conflict", "message": "Draft uses 'no datasets generated or analysed' boilerplate while mentioning empirical sample terms."})
    if suffix.lower() in {".md", ".markdown"}:
        headings = [h.strip() for h in HEADING_RE.findall(text)]
        if len(headings) >= 2 and not any(re.match(r"^\d+[\.\s]", h) for h in headings):
            for lineno, line in enumerate(text.splitlines(), start=1):
                match = SECTION_NUM_REF_RE.search(line)
                if match:
                    warnings.append({"line": lineno, "kind": "unnumbered_section_ref", "message": f"'{match.group(0)}' references a numbered section, but headings appear unnumbered."})
    return warnings


def audit(draft_path: Path, bib_path: Path | None) -> dict[str, object]:
    draft_text = draft_path.read_text(encoding="utf-8-sig")
    placeholders = find_placeholders(draft_text)
    cited_keys = extract_draft_citations(draft_text, draft_path.suffix)
    qa_warnings = find_qa_warnings(draft_text, draft_path.suffix)

    report: dict[str, object] = {
        "draft": str(draft_path),
        "bib": str(bib_path) if bib_path else None,
        "placeholder_count": len(placeholders),
        "placeholders": placeholders,
        "warning_count": len(qa_warnings),
        "warnings": qa_warnings,
        "cited_key_count": len(cited_keys),
        "cited_keys": cited_keys,
        "missing_in_bib": [],
        "unused_in_bib": [],
        "duplicate_bib_keys": [],
        "numbered": check_numbered(draft_text, draft_path.suffix),
    }

    if bib_path is not None:
        bib_text = bib_path.read_text(encoding="utf-8-sig")
        bib_keys, duplicates = extract_bib_keys(bib_text)
        bib_set = set(bib_keys)
        cited_set = set(cited_keys)
        report["duplicate_bib_keys"] = duplicates
        report["missing_in_bib"] = sorted(cited_set - bib_set)
        report["unused_in_bib"] = sorted(bib_set - cited_set)
        # Also catch [VERIFY] / TODO markers left inside the .bib file.
        bib_placeholders = find_placeholders(bib_text)
        report["bib_placeholder_count"] = len(bib_placeholders)
        report["bib_placeholders"] = bib_placeholders

    return report


def print_text_report(report: dict[str, object]) -> None:
    print(f"Draft: {report['draft']}")
    if report["bib"]:
        print(f"Bib:   {report['bib']}")
    print(f"Placeholders in draft: {report['placeholder_count']}")
    for item in report["placeholders"]:  # type: ignore[union-attr]
        print(f"  L{item['line']} [{item['kind']}] {item['match']}")
    print(f"Cited keys detected: {report['cited_key_count']}")
    numbered = report["numbered"]
    if numbered["cited"] or numbered["unused"]:  # type: ignore[index]
        for label, values in numbered.items():  # type: ignore[union-attr]
            print(f"Numbered {label}: {values}")
    if report["bib"]:
        print(f"Duplicate .bib keys: {report['duplicate_bib_keys']}")
        print(f"Missing in .bib:     {report['missing_in_bib']}")
        print(f"Unused in .bib:      {report['unused_in_bib']}")
        print(f"Placeholders in bib: {report.get('bib_placeholder_count', 0)}")
        for item in report.get("bib_placeholders", []):  # type: ignore[union-attr]
            print(f"  bib L{item['line']} [{item['kind']}] {item['match']}")
    print(f"QA warnings (non-blocking): {report['warning_count']}")
    for item in report["warnings"]:  # type: ignore[union-attr]
        print(f"  L{item['line']} [{item['kind']}] {item['message']}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a research draft for placeholders and BibTeX mismatches.")
    parser.add_argument("draft", type=Path, help="Path to manuscript (.md or .tex)")
    parser.add_argument("--bib", type=Path, default=None, help="Optional path to references.bib")
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    parser.add_argument(
        "--fail-on-unused",
        action="store_true",
        help="Treat unused .bib keys as a non-zero exit condition",
    )
    args = parser.parse_args()

    if not args.draft.is_file():
        print(f"Error: draft not found: {args.draft}", file=sys.stderr)
        return 2
    if args.bib is not None and not args.bib.is_file():
        print(f"Error: .bib file not found: {args.bib}", file=sys.stderr)
        return 2

    report = audit(args.draft, args.bib)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_text_report(report)

    has_issues = (
        report["placeholder_count"] > 0  # type: ignore[operator]
        or len(report["missing_in_bib"]) > 0  # type: ignore[arg-type]
        or len(report["duplicate_bib_keys"]) > 0  # type: ignore[arg-type]
        or report.get("bib_placeholder_count", 0) > 0  # type: ignore[operator]
        or len(report["numbered"]["missing"]) > 0  # type: ignore[index]
        or len(report["numbered"]["duplicate"]) > 0  # type: ignore[index]
        or (args.fail_on_unused and len(report["numbered"]["unused"]) > 0)  # type: ignore[index]
        or (args.fail_on_unused and len(report["unused_in_bib"]) > 0)  # type: ignore[arg-type]
    )
    return 1 if has_issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
