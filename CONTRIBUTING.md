# Contributing

Contributions that strengthen factual accuracy, reporting-standard coverage, validation tooling, or multi-agent usability are welcome.

## Ground Rules

1. **Zero fabrication / verified sources only:** Every guideline edition, item count, DOI, or policy rule must link to an official primary source and be recorded in `skill/overall-research-skill/references/sources-registry.md`.
2. **Respect copyright & licenses:** Do **not** copy full copyrighted manuals, publisher checklists, or books (e.g., APA 7, MLA 9, Chicago 18, SRQR, COREQ, IEEE/ACM policy texts). Write original concise summaries with links to primary sources. Keep `references/ml-writing-pack/LICENSE` and `ATTRIBUTION.md` intact.
3. **Protect privacy & secrets:** Never commit API keys, `.env` files, personal paths, confidential peer-review manuscripts, PII/patient data, or private/copyrighted PDFs. Place local-only materials in `private/` or `raw-sources/` (ignored by `.gitignore`).
4. **Keep `SKILL.md` lean and portable:** Put detailed domain rules in `references/` (progressive disclosure) and avoid vendor-locked tool names inside `SKILL.md`.
5. **Enforce LF line endings:** All `.md`, `.py`, `.json`, `.yml`, and `.yaml` files must use LF (`\n`), matching `.gitattributes`.

## Local Checks (Run Before Opening a PR)

```bash
python skill/overall-research-skill/scripts/validate_skill.py skill/overall-research-skill
python -m unittest discover -s tests -v
```

CI runs both checks (plus an LF line-ending scan) on `ubuntu-latest` and `windows-latest` for every push and pull request to `main`.
