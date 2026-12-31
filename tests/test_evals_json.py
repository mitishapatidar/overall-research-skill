import json
import pathlib
import unittest

EVALS_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skill"
    / "overall-research-skill"
    / "evals"
    / "evals.json"
)


class EvalsJsonTests(unittest.TestCase):
    def test_evals_schema_and_sequential_ids(self) -> None:
        raw = EVALS_PATH.read_bytes()
        self.assertNotIn(b"\r\n", raw, "evals.json must use LF line endings")
        data = json.loads(raw.decode("utf-8"))
        self.assertEqual(data.get("skill_name"), "overall-research-skill")
        evals = data.get("evals")
        self.assertIsInstance(evals, list)
        self.assertGreaterEqual(len(evals), 1)

        ids = [entry["id"] for entry in evals]
        self.assertEqual(ids, list(range(1, len(evals) + 1)), "eval IDs must be unique and sequential starting at 1")

        names = [entry["name"] for entry in evals]
        self.assertEqual(len(names), len(set(names)), "eval names must be unique")

        for entry in evals:
            for field in ("prompt", "expected_output"):
                self.assertIsInstance(entry.get(field), str)
                self.assertTrue(entry[field].strip(), f"empty {field} in eval {entry['id']}")
            assertions = entry.get("assertions")
            self.assertIsInstance(assertions, list)
            self.assertGreaterEqual(len(assertions), 1, f"eval {entry['id']} needs at least 1 assertion")
            for assertion in assertions:
                self.assertIsInstance(assertion, str)
                self.assertTrue(assertion.strip(), f"empty assertion in eval {entry['id']}")


if __name__ == "__main__":
    unittest.main()
