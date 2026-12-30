import importlib.util
import pathlib
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skill" / "overall-research-skill"
VALIDATOR_PATH = SKILL_DIR / "scripts" / "validate_skill.py"

spec = importlib.util.spec_from_file_location("validate_skill", VALIDATOR_PATH)
assert spec and spec.loader
validate_skill = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate_skill)


class ValidateSkillTests(unittest.TestCase):
    def test_repo_skill_is_valid(self) -> None:
        ok, errors = validate_skill.validate_skill_dir(SKILL_DIR)
        self.assertTrue(ok, f"Unexpected errors: {errors}")

    def test_rejects_crlf_line_endings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sd = pathlib.Path(tmp)
            (sd / "SKILL.md").write_bytes(b"---\r\nname: demo-skill\r\ndescription: Valid text\r\n---\r\n# Demo\r\n")
            ok, errors = validate_skill.validate_skill_dir(sd)
            self.assertFalse(ok)
            self.assertTrue(any("CRLF" in e for e in errors), errors)

    def test_rejects_invalid_frontmatter_and_broken_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sd = pathlib.Path(tmp)
            (sd / "SKILL.md").write_bytes(
                b"---\n"
                b"name: Bad_Name\n"
                b"description: Contains <angle>\n"
                b"unknown_key: true\n"
                b"---\n"
                b"See [missing](./references/nope.md).\n"
            )
            ok, errors = validate_skill.validate_skill_dir(sd)
            self.assertFalse(ok)
            joined = "\n".join(errors)
            self.assertIn("Invalid name", joined)
            self.assertIn("'<' or '>'", joined)
            self.assertIn("Unexpected frontmatter key", joined)
            self.assertIn("Broken relative link", joined)


if __name__ == "__main__":
    unittest.main()
