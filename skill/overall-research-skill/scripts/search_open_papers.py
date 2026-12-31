#!/usr/bin/env python3
"""Free, zero-API-key scholarly search CLI (OpenAlex, Crossref, Europe PMC, arXiv).

Returns normalized bibliographic metadata in Markdown or JSON so any user or AI
agent can verify real citations and open-access links without paid accounts or
scraping Google Scholar.

Stdlib-only; works on Windows, macOS, and Linux.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

USER_AGENT = "overall-research-skill/1.6 (https://github.com/mitishapatidar/overall-research-skill)"
ATOM_NS = {"a": "http://www.w3.org/2005/Atom"}
HTML_TAG_RE = re.compile(r"<[^>]+>")
TIMEOUT_S = 20


def clean_text(raw: object) -> str:
    if not raw or not isinstance(raw, str):
        return ""
    return " ".join(html.unescape(HTML_TAG_RE.sub(" ", raw)).split())


def http_get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT}, method="GET")
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
        return resp.read().decode("utf-8")


def reconstruct_openalex_abstract(inv_index: object) -> str:
    if not isinstance(inv_index, dict) or not inv_index:
        return ""
    positions: dict[int, str] = {}
    for word, idxs in inv_index.items():
        if isinstance(idxs, list):
            for idx in idxs:
                if isinstance(idx, int):
                    positions[idx] = str(word)
    if not positions:
        return ""
    return " ".join(positions[i] for i in sorted(positions))


def normalize_doi(raw: object) -> str | None:
    if not raw or not isinstance(raw, str):
        return None
    val = raw.strip()
    for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
        if val.lower().startswith(prefix):
            val = val[len(prefix) :].strip()
    return val or None


def search_openalex(query: str, limit: int, year_min: int | None) -> list[dict[str, object]]:
    params: dict[str, str] = {"search": query, "per-page": str(limit)}
    if year_min is not None:
        params["filter"] = f"from_publication_date:{year_min}-01-01"
    data = json.loads(http_get(f"https://api.openalex.org/works?{urllib.parse.urlencode(params)}"))
    records: list[dict[str, object]] = []
    for item in data.get("results", []):
        authors = [
            a.get("author", {}).get("display_name", "")
            for a in item.get("authorships", [])
            if isinstance(a, dict)
        ]
        loc = item.get("primary_location") or {}
        src = loc.get("source") or {} if isinstance(loc, dict) else {}
        oa = item.get("open_access") or {}
        doi = normalize_doi(item.get("doi"))
        records.append(
            {
                "source": "openalex",
                "title": item.get("title") or "[No title]",
                "year": item.get("publication_year"),
                "authors": [a for a in authors if a],
                "venue": src.get("display_name") or "",
                "citations": item.get("cited_by_count"),
                "doi": doi,
                "url": f"https://doi.org/{doi}" if doi else (item.get("id") or ""),
                "open_access_url": oa.get("oa_url") if isinstance(oa, dict) else None,
                "abstract": reconstruct_openalex_abstract(item.get("abstract_inverted_index")),
            }
        )
    return records


def search_crossref(query: str, limit: int, year_min: int | None) -> list[dict[str, object]]:
    filters = ["type:journal-article"]
    if year_min is not None:
        filters.append(f"from-pub-date:{year_min}")
    params = {
        "query.bibliographic": query,
        "rows": str(limit),
        "filter": ",".join(filters),
    }
    data = json.loads(http_get(f"https://api.crossref.org/works?{urllib.parse.urlencode(params)}"))
    records: list[dict[str, object]] = []
    for item in data.get("message", {}).get("items", []):
        titles = item.get("title") or []
        title = titles[0].strip() if titles and isinstance(titles[0], str) else "[No title]"
        authors = []
        for a in item.get("author", []) or []:
            if isinstance(a, dict):
                full = " ".join(p for p in (a.get("given", ""), a.get("family", "")) if p).strip()
                if full:
                    authors.append(full)
        issued = (item.get("issued") or {}).get("date-parts") or [[None]]
        year = issued[0][0] if issued and issued[0] else None
        containers = item.get("container-title") or []
        doi = normalize_doi(item.get("DOI"))
        records.append(
            {
                "source": "crossref",
                "title": clean_text(title),
                "year": year,
                "authors": authors,
                "venue": clean_text(containers[0]) if containers else "",
                "citations": item.get("is-referenced-by-count"),
                "doi": doi,
                "url": f"https://doi.org/{doi}" if doi else (item.get("URL") or ""),
                "open_access_url": None,
                "abstract": "",
            }
        )
    return records


def search_europepmc(query: str, limit: int, year_min: int | None) -> list[dict[str, object]]:
    q = f"({query}) AND FIRST_PDATE:[{year_min}-01-01 TO 2999-12-31]" if year_min is not None else query
    params = {"query": q, "format": "json", "pageSize": str(limit), "resultType": "core"}
    data = json.loads(
        http_get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{urllib.parse.urlencode(params)}")
    )
    records: list[dict[str, object]] = []
    for item in data.get("resultList", {}).get("result", []):
        doi = normalize_doi(item.get("doi"))
        pmcid = item.get("pmcid")
        author_str = item.get("authorString") or ""
        authors = [a.strip() for a in author_str.rstrip(".").split(",") if a.strip()]
        oa_url = f"https://europepmc.org/article/PMC/{pmcid}" if pmcid else None
        journal_info = item.get("journalInfo") or {}
        journal_nested = journal_info.get("journal") or {} if isinstance(journal_info, dict) else {}
        venue = item.get("journalTitle") or journal_nested.get("title") or ""
        records.append(
            {
                "source": "europepmc",
                "title": clean_text(item.get("title") or "[No title]").rstrip("."),
                "year": int(item["pubYear"]) if str(item.get("pubYear", "")).isdigit() else item.get("pubYear"),
                "authors": authors,
                "venue": clean_text(venue),
                "citations": item.get("citedByCount"),
                "doi": doi,
                "url": f"https://doi.org/{doi}" if doi else (oa_url or ""),
                "open_access_url": oa_url,
                "abstract": clean_text(item.get("abstractText") or ""),
            }
        )
    return records


def search_arxiv(query: str, limit: int, year_min: int | None) -> list[dict[str, object]]:
    search = f"all:{query}"
    if year_min is not None:
        search = f"({search}) AND submittedDate:[{year_min}01010000 TO 299912312359]"
    params = {"search_query": search, "start": "0", "max_results": str(limit)}
    xml_text = http_get(f"https://export.arxiv.org/api/query?{urllib.parse.urlencode(params)}")
    root = ET.fromstring(xml_text)
    records: list[dict[str, object]] = []
    for entry in root.findall("a:entry", ATOM_NS):
        published = entry.findtext("a:published", "", ATOM_NS).strip()
        year = int(published[:4]) if len(published) >= 4 and published[:4].isdigit() else None
        if year_min is not None and (year is None or year < year_min):
            continue
        title = " ".join(entry.findtext("a:title", "[No title]", ATOM_NS).split())
        abstract = " ".join(entry.findtext("a:summary", "", ATOM_NS).split())
        authors = [
            " ".join(a.findtext("a:name", "", ATOM_NS).split())
            for a in entry.findall("a:author", ATOM_NS)
        ]
        abs_url = entry.findtext("a:id", "", ATOM_NS).strip()
        pdf_url = None
        for link in entry.findall("a:link", ATOM_NS):
            if link.attrib.get("title") == "pdf":
                pdf_url = link.attrib.get("href")
                break
        records.append(
            {
                "source": "arxiv",
                "title": title,
                "year": year,
                "authors": [a for a in authors if a],
                "venue": "arXiv preprint",
                "citations": None,
                "doi": None,
                "url": abs_url,
                "open_access_url": pdf_url,
                "abstract": abstract,
            }
        )
    return records


PROVIDERS = {
    "openalex": search_openalex,
    "crossref": search_crossref,
    "europepmc": search_europepmc,
    "arxiv": search_arxiv,
}


def format_markdown(records: list[dict[str, object]], source: str) -> str:
    if not records:
        return f"No results returned from {source}."
    lines = [f"Returned {len(records)} paper(s) from {source} (always verify claims against primary paper):", ""]
    for idx, rec in enumerate(records, start=1):
        authors = rec["authors"] if isinstance(rec["authors"], list) else []
        author_str = ", ".join(str(a) for a in authors[:5]) + (" et al." if len(authors) > 5 else "")
        year = rec["year"] or "n.d."
        venue = rec["venue"] or "Unknown venue"
        citations = rec["citations"]
        cite_str = str(citations) if citations is not None else "n/a"
        doi_str = f"https://doi.org/{rec['doi']}" if rec["doi"] else "[none returned]"
        lines.append(f"### {idx}. {rec['title']} ({year})")
        lines.append(f"- **Authors:** {author_str or 'Unknown'}")
        lines.append(f"- **Venue:** {venue} | **Citations:** {cite_str}")
        lines.append(f"- **DOI:** {doi_str}")
        if rec["url"]:
            lines.append(f"- **URL:** {rec['url']}")
        if rec["open_access_url"]:
            lines.append(f"- **Open Access:** {rec['open_access_url']}")
        abstract = str(rec.get("abstract") or "")
        if abstract:
            snippet = abstract[:320].rstrip() + ("..." if len(abstract) > 320 else "")
            lines.append(f"- **Abstract excerpt:** {snippet}")
        lines.append("")
    return "\n".join(lines).rstrip()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Search free, no-key scholarly APIs (OpenAlex, Crossref, Europe PMC, arXiv)."
    )
    parser.add_argument("query", help="Search query or paper title")
    parser.add_argument("--source", choices=sorted(PROVIDERS), default="openalex", help="Database to query")
    parser.add_argument("--limit", type=int, default=5, help="Max results (1-20)")
    parser.add_argument("--year-min", type=int, default=None, help="Optional minimum publication year")
    parser.add_argument("--json", action="store_true", help="Output normalized JSON")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not (1 <= args.limit <= 20):
        print("Error: --limit must be between 1 and 20.", file=sys.stderr)
        return 2

    try:
        records = PROVIDERS[args.source](args.query, args.limit, args.year_min)
    except urllib.error.HTTPError as exc:
        print(f"{args.source} HTTP {exc.code}: {exc.reason}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Network error contacting {args.source}: {exc.reason}", file=sys.stderr)
        return 1
    except (json.JSONDecodeError, ET.ParseError) as exc:
        print(f"Invalid response from {args.source}: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"source": args.source, "results": records}, indent=2))
    else:
        print(format_markdown(records, args.source))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
