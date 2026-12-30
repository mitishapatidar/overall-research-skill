import importlib.util
import io
import json
import pathlib
import unittest
import urllib.error
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "skill" / "overall-research-skill" / "scripts" / "search_open_papers.py"
spec = importlib.util.spec_from_file_location("search_open_papers", SCRIPT)
assert spec and spec.loader
sop = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sop)


class SearchOpenPapersTests(unittest.TestCase):
    def test_openalex_normalization_and_abstract_reconstruction(self) -> None:
        fake = {
            "results": [
                {
                    "title": "Sample OA Paper",
                    "publication_year": 2024,
                    "doi": "https://doi.org/10.1000/oa1",
                    "cited_by_count": 42,
                    "authorships": [{"author": {"display_name": "Ada Lovelace"}}],
                    "primary_location": {"source": {"display_name": "Open Journal"}},
                    "open_access": {"oa_url": "https://example.org/paper.pdf"},
                    "abstract_inverted_index": {"Hello": [0], "research": [1], "world.": [2]},
                }
            ]
        }
        with mock.patch.object(sop, "http_get", return_value=json.dumps(fake)):
            out = io.StringIO()
            with redirect_stdout(out):
                rc = sop.main(["sample", "--source", "openalex", "--json"])
        self.assertEqual(rc, 0)
        rec = json.loads(out.getvalue())["results"][0]
        self.assertEqual(rec["doi"], "10.1000/oa1")
        self.assertEqual(rec["abstract"], "Hello research world.")
        self.assertEqual(rec["open_access_url"], "https://example.org/paper.pdf")

    def test_crossref_filters_journal_articles_and_handles_missing_title(self) -> None:
        fake = {
            "message": {
                "items": [
                    {"DOI": "10.1000/no-title", "is-referenced-by-count": 0},
                    {
                        "title": ["PRISMA 2020 Statement"],
                        "DOI": "10.1136/bmj.n71",
                        "author": [{"given": "Matthew", "family": "Page"}],
                        "issued": {"date-parts": [[2021]]},
                        "container-title": ["Neuroscience &amp; Biobehavioral Reviews"],
                        "is-referenced-by-count": 1000,
                    },
                ]
            }
        }
        captured = {}

        def fake_get(url: str) -> str:
            captured["url"] = url
            return json.dumps(fake)

        with mock.patch.object(sop, "http_get", side_effect=fake_get):
            recs = sop.search_crossref("PRISMA 2020", 2, 2020)
        self.assertIn("type%3Ajournal-article", captured["url"])
        self.assertEqual(recs[0]["title"], "[No title]")
        self.assertEqual(recs[1]["authors"], ["Matthew Page"])
        self.assertEqual(recs[1]["year"], 2021)
        self.assertEqual(recs[1]["venue"], "Neuroscience & Biobehavioral Reviews")

    def test_europepmc_and_arxiv_parsing(self) -> None:
        ep_fake = {
            "resultList": {
                "result": [
                    {
                        "title": "Sample Bio Paper.",
                        "pubYear": "2025",
                        "doi": "10.1000/bio",
                        "pmcid": "PMC999",
                        "authorString": "Smith A, Jones B.",
                        "journalInfo": {"journal": {"title": "BMJ Open"}},
                        "citedByCount": 5,
                        "abstractText": "<h4>Objectives</h4>Bio abstract &amp; findings.",
                    }
                ]
            }
        }
        with mock.patch.object(sop, "http_get", return_value=json.dumps(ep_fake)):
            recs = sop.search_europepmc("bio", 1, 2020)
        self.assertEqual(recs[0]["open_access_url"], "https://europepmc.org/article/PMC/PMC999")
        self.assertEqual(recs[0]["year"], 2025)
        self.assertEqual(recs[0]["venue"], "BMJ Open")
        self.assertEqual(recs[0]["abstract"], "Objectives Bio abstract & findings.")

        ax_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<feed xmlns="http://www.w3.org/2005/Atom">'
            "<entry>"
            "<id>http://arxiv.org/abs/2501.00001v1</id>"
            "<published>2025-01-01T00:00:00Z</published>"
            "<title>Test\n Paper</title>"
            "<summary>Short\n summary.</summary>"
            "<author><name>Grace Hopper</name></author>"
            '<link title="pdf" href="http://arxiv.org/pdf/2501.00001v1"/>'
            "</entry>"
            "</feed>"
        )
        with mock.patch.object(sop, "http_get", return_value=ax_xml):
            ax_recs = sop.search_arxiv("test", 1, 2024)
        self.assertEqual(ax_recs[0]["title"], "Test Paper")
        self.assertEqual(ax_recs[0]["open_access_url"], "http://arxiv.org/pdf/2501.00001v1")

    def test_invalid_limit_and_http_error(self) -> None:
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(sop.main(["x", "--limit", "50"]), 2)

        http_err = urllib.error.HTTPError("https://api.openalex.org/works", 429, "Too Many Requests", {}, io.BytesIO())
        err2 = io.StringIO()
        with mock.patch.object(sop, "http_get", side_effect=http_err), redirect_stderr(err2):
            self.assertEqual(sop.main(["x"]), 1)
        self.assertIn("429", err2.getvalue())


if __name__ == "__main__":
    unittest.main()
