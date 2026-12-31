#!/usr/bin/env python3
"""Check that references in a .bib file or a numbered reference list really exist.

Entries with a DOI or arXiv ID are resolved through doi.org; others are searched
by title on Crossref and OpenAlex. Stdlib only, no API key.

Statuses: VERIFIED, MISMATCH (ID resolves to a different title), NOT_FOUND,
UNCHECKED (network problem; this is not evidence either way).
A VERIFIED result means the work exists, not that it supports your claim.
Exit codes: 0 all verified, 1 anything else, 2 bad input.
"""
from __future__ import annotations

import argparse
import difflib
import html
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USER_AGENT = "overall-research-skill/1.7 (https://github.com/mitishapatidar/overall-research-skill)"
THRESHOLD = 0.9
ENTRY_RE = re.compile(r"@(\w+)\s*\{\s*([^,\s}]+)\s*,")
NUMBERED_RE = re.compile(r"^\s*(?:[-*]\s*)?(?:\[(\d+)\]|(\d+)\.)\s+(.+)$")
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"<>{}]+")
ARXIV_RE = re.compile(r"arxiv[\s:./]*(?:abs/)?(\d{4}\.\d{4,5})", re.IGNORECASE)


def norm(text: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return " ".join(re.sub(r"[\W_]+", " ", text.lower()).split())


def similar(a: str, b: str) -> bool:
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio() >= THRESHOLD


def title_matches(ref: dict, found: str) -> bool:
    if ref["title"]:
        return similar(ref["title"], found)
    needle = norm(found)
    return len(needle.split()) >= 3 and f" {needle} " in f" {norm(ref['raw'])} "


def bib_field(body: str, name: str) -> str:
    m = re.search(rf"(?<![\w]){name}\s*=\s*", body, re.IGNORECASE)
    if not m:
        return ""
    rest = body[m.end():]
    if rest.startswith("{"):
        depth = 0
        for i, ch in enumerate(rest):
            depth += {"{": 1, "}": -1}.get(ch, 0)
            if depth == 0:
                return rest[1:i].replace("{", "").replace("}", "")
    if rest.startswith('"'):
        return rest[1:].split('"', 1)[0].replace("{", "").replace("}", "")
    return re.split(r"[,}\n]", rest, maxsplit=1)[0].strip()


def make_ref(key: str, raw: str, title: str = "", doi: str = "") -> dict:
    doi = doi.strip()
    if not doi:
        m = DOI_RE.search(raw)
        doi = m.group(0).rstrip(".,;)]") if m else ""
    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:)", "", doi, flags=re.IGNORECASE)
    if not doi:
        m = ARXIV_RE.search(raw)
        doi = f"10.48550/arXiv.{m.group(1)}" if m else ""
    return {"key": key, "raw": raw, "title": title, "doi": doi}


def parse_bib(text: str) -> list[dict]:
    matches = [m for m in ENTRY_RE.finditer(text) if m.group(1).lower() not in {"comment", "string", "preamble"}]
    refs = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[m.end():end]
        eprint = bib_field(body, "eprint")
        raw = body + (f" arXiv:{eprint}" if eprint else "")
        refs.append(make_ref(m.group(2), raw, bib_field(body, "title"), bib_field(body, "doi")))
    return refs


def parse_numbered(text: str) -> list[dict]:
    head = re.search(r"^#{1,6}\s*(?:\d+\.?\s*)?(?:references|bibliography)\s*$", text, re.IGNORECASE | re.MULTILINE)
    body = re.split(r"^#{1,6}\s", text[head.end():], maxsplit=1, flags=re.MULTILINE)[0] if head else text
    refs = []
    for line in body.splitlines():
        m = NUMBERED_RE.match(line)
        if m:
            raw = m.group(3)
            quoted = re.search(r"[\"\u201c](.{10,}?)[,.]?[\"\u201d]", raw)
            refs.append(make_ref(m.group(1) or m.group(2), raw, quoted.group(1) if quoted else ""))
    return refs


def fetch_json(url: str, accept: str = "application/json") -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def first(value: object) -> str:
    if isinstance(value, list):
        value = value[0] if value else ""
    return value if isinstance(value, str) else ""


def check(ref: dict) -> dict:
    result = {"key": ref["key"], "doi": ref["doi"], "status": "NOT_FOUND", "found_title": ""}
    if ref["doi"]:
        try:
            data = fetch_json("https://doi.org/" + urllib.parse.quote(ref["doi"]), "application/vnd.citationstyles.csl+json")
        except urllib.error.HTTPError as exc:
            if exc.code != 404:
                result["status"] = "UNCHECKED"
            return result
        except (OSError, ValueError):
            result["status"] = "UNCHECKED"
            return result
        found = first(data.get("title"))
        result["found_title"] = found
        result["status"] = "VERIFIED" if title_matches(ref, found) else "MISMATCH"
        return result
    query = urllib.parse.quote(ref["title"] or ref["raw"][:300])
    failed = False
    for url, getter in (
        (f"https://api.crossref.org/works?rows=5&query.bibliographic={query}", lambda d: d["message"]["items"]),
        (f"https://api.openalex.org/works?per-page=5&search={query}", lambda d: d["results"]),
    ):
        try:
            items = getter(fetch_json(url))
        except (OSError, ValueError, KeyError):
            failed = True
            continue
        for item in items:
            found = first(item.get("title"))
            if found and title_matches(ref, found):
                result.update(status="VERIFIED", found_title=found, doi=item.get("DOI") or item.get("doi") or "")
                return result
    if failed:
        result["status"] = "UNCHECKED"
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify that cited works exist.")
    parser.add_argument("file", type=Path, help=".bib file, or .md/.txt with a numbered reference list")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if not args.file.is_file():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 2
    text = args.file.read_text(encoding="utf-8-sig")
    refs = parse_bib(text) if args.file.suffix.lower() == ".bib" else parse_numbered(text)
    if not refs:
        print("Error: no references found; nothing was verified.", file=sys.stderr)
        return 2
    results = [check(r) for r in refs]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print(f"{r['status']:<10} {r['key']}  {r['doi']}  {r['found_title']}")
    return 0 if all(r["status"] == "VERIFIED" for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
