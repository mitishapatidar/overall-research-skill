import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "skill" / "overall-research-skill" / "scripts" / "audit_draft.py"


def run_audit(draft_path: pathlib.Path, bib_path: pathlib.Path | None = None, extra: list[str] | None = None):
    cmd = [sys.executable, str(SCRIPT), str(draft_path)]
    if bib_path is not None:
        cmd.extend(["--bib", str(bib_path)])
    if extra:
        cmd.extend(extra)
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


class AuditDraftTests(unittest.TestCase):
    def test_detects_placeholders_mismatches_and_ignores_code_and_emails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            draft = td / "paper.md"
            bib = td / "refs.bib"
            draft.write_text(
                "Contact us at author@example.com.\n"
                "Code example `[@ignored_in_code]`.\n"
                "```\n\\cite{ignored_in_fence}\n```\n"
                "We cite [@smith2024llm; @ghost2025] and \\cite{latex_miss, smith2024llm}.\n"
                "Result: [INSERT %] and TODO and ??\n",
                encoding="utf-8",
            )
            bib.write_text(
                "@article{smith2024llm, title={A}, author={S}, year={2024}}\n"
                "@article{smith2024llm, title={Dup}, author={S}, year={2024}}\n"
                "@article{unused2023, title={U}, author={D}, year={2023}}\n"
                "% [VERIFY: page number]\n",
                encoding="utf-8",
            )
            proc = run_audit(draft, bib, ["--json"])
            self.assertEqual(proc.returncode, 1, proc.stderr)
            rep = json.loads(proc.stdout)
            self.assertEqual(rep["cited_keys"], ["ghost2025", "latex_miss", "smith2024llm"])
            self.assertEqual(rep["missing_in_bib"], ["ghost2025", "latex_miss"])
            self.assertEqual(rep["unused_in_bib"], ["unused2023"])
            self.assertEqual(rep["duplicate_bib_keys"], ["smith2024llm"])
            self.assertEqual(rep["placeholder_count"], 3)
            self.assertEqual(rep["bib_placeholder_count"], 1)

    def test_clean_draft_passes_with_zero_exit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            draft = td / "clean.md"
            bib = td / "clean.bib"
            draft.write_text("As @alpha2024 noted, metrics improved [@beta2025].\n", encoding="utf-8")
            bib.write_text(
                "@article{alpha2024, title={A}, author={X}, year={2024}}\n"
                "@article{beta2025, title={B}, author={Y}, year={2025}}\n",
                encoding="utf-8",
            )
            proc = run_audit(draft, bib, ["--fail-on-unused"])
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_fail_on_unused_returns_nonzero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            draft = td / "clean.md"
            bib = td / "extra.bib"
            draft.write_text("Cited [@alpha2024].\n", encoding="utf-8")
            bib.write_text(
                "@article{alpha2024, title={A}, author={X}, year={2024}}\n"
                "@article{orphan2020, title={O}, author={Y}, year={2020}}\n",
                encoding="utf-8",
            )
            self.assertEqual(run_audit(draft, bib).returncode, 0)
            self.assertEqual(run_audit(draft, bib, ["--fail-on-unused"]).returncode, 1)

    def test_single_line_bibtex_entries_and_utf8_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            td = pathlib.Path(tmp)
            draft = td / "draft.md"
            bom_bib = td / "bom.bib"
            draft.write_bytes(b"\xef\xbb\xbfStudy [@smith2024llm].\n")
            bom_bib.write_bytes(
                b"\xef\xbb\xbf@article{smith2024llm, title={Example}, author={Smith, A.}, year={2024}} "
                b"@article{unused2023old, title={Old}, author={Doe, B.}, year={2023}} "
                b"@article{smith2024llm, title={Dup}, author={Smith, A.}, year={2024}}"
            )
            proc = run_audit(draft, bom_bib, ["--json"])
            self.assertEqual(proc.returncode, 1, proc.stderr)
            rep = json.loads(proc.stdout)
            self.assertEqual(rep["duplicate_bib_keys"], ["smith2024llm"])
            self.assertEqual(rep["unused_in_bib"], ["unused2023old"])

    def test_numbered_citation_missing_from_list_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            draft = pathlib.Path(tmp) / "ieee.md"
            draft.write_text("Known [1]. Unknown [7], see [link](x).\n\n## References\n[1] A. B, Title, 2025.\n", encoding="utf-8")
            proc = run_audit(draft, None, ["--json"])
            self.assertEqual(proc.returncode, 1, proc.stderr)
            self.assertEqual(json.loads(proc.stdout)["numbered"]["missing"], [7])

    def test_qa_warnings_are_non_blocking_and_ignore_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            draft = pathlib.Path(tmp) / "qa.md"
            draft.write_text(
                "## Introduction\n"
                "We surveyed n = 42 participants; see Section 5 for details.\n"
                "Conductivity was >10^-4 S cm and `>10^-4 S cm`.\n"
                "```\nThis work received no external funding. Supported by Grant XYZ123.\n```\n"
                "## Funding\n"
                "This work received no external funding. Supported by Grant AB123.\n"
                "Author A: Formal analysis, Formal analysis.\n"
                "No datasets were generated or analysed.\n",
                encoding="utf-8",
            )
            proc = run_audit(draft, None, ["--json"])
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            rep = json.loads(proc.stdout)
            kinds = [w["kind"] for w in rep["warnings"]]
            self.assertEqual(kinds.count("funding_contradiction"), 1)
            self.assertEqual(kinds.count("duplicate_credit_role"), 1)
            self.assertEqual(kinds.count("unit_exponent_check"), 1)
            self.assertEqual(kinds.count("data_boilerplate_conflict"), 1)
            self.assertEqual(kinds.count("unnumbered_section_ref"), 1)


if __name__ == "__main__":
    unittest.main()
