import pathlib
import sys
import unittest
import urllib.error
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "skill" / "overall-research-skill" / "scripts"))
import verify_citations as vc  # noqa: E402

TITLE = "Attention Is All You Need"


class VerifyCitationsTests(unittest.TestCase):
    def test_parses_bib_and_numbered_lists(self):
        bib = vc.parse_bib("@article{a, title={{Attention} Is All You Need}, eprint={1706.03762}}")
        self.assertEqual(bib[0]["title"], TITLE)
        self.assertEqual(bib[0]["doi"], "10.48550/arXiv.1706.03762")
        refs = vc.parse_numbered('## References\n[1] A. B, "A long quoted title," 2020. doi:10.1000/xyz.\n')
        self.assertEqual((refs[0]["key"], refs[0]["doi"]), ("1", "10.1000/xyz"))

    def test_reference_list_stops_at_next_heading(self):
        refs = vc.parse_numbered("## References\n[1] A, Title here, 2020.\n\n## Appendix\n1. A step\n")
        self.assertEqual([r["key"] for r in refs], ["1"])

    def test_doi_verified_mismatch_missing_and_offline(self):
        ref = vc.make_ref("a", "", TITLE, "10.1000/x")
        with mock.patch.object(vc, "fetch_json", return_value={"title": TITLE}):
            self.assertEqual(vc.check(ref)["status"], "VERIFIED")
        with mock.patch.object(vc, "fetch_json", return_value={"title": "Something else entirely"}):
            self.assertEqual(vc.check(ref)["status"], "MISMATCH")
        gone = urllib.error.HTTPError("u", 404, "nf", None, None)
        with mock.patch.object(vc, "fetch_json", side_effect=gone):
            self.assertEqual(vc.check(ref)["status"], "NOT_FOUND")
        with mock.patch.object(vc, "fetch_json", side_effect=urllib.error.URLError("down")):
            self.assertEqual(vc.check(ref)["status"], "UNCHECKED")

    def test_title_search_without_doi(self):
        ref = vc.make_ref("1", "A. Fake, Nonexistent paper about nothing, 2025.")
        empty = [{"message": {"items": []}}, {"results": []}]
        with mock.patch.object(vc, "fetch_json", side_effect=empty):
            self.assertEqual(vc.check(ref)["status"], "NOT_FOUND")


if __name__ == "__main__":
    unittest.main()
