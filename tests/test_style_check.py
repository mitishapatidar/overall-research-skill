import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "skill" / "overall-research-skill" / "scripts"))
import style_check  # noqa: E402


class StyleCheckTests(unittest.TestCase):
    def test_flags_stock_phrase_and_skips_references(self):
        hints = style_check.check("We delve into it.\n## References\n[1] Leveraging things.\n")
        self.assertEqual(hints, ["line 1: stock phrase 'delve'"])

    def test_plain_text_is_clean(self):
        self.assertEqual(style_check.check("We measured latency on 40 requests."), [])


if __name__ == "__main__":
    unittest.main()
