# Changelog

All notable changes to `overall-research-skill` are documented here.

## v1.8.1 — 2026-12-31
- Added `references/natural-writing.md` and `scripts/style_check.py` (with `tests/test_style_check.py`) for clear, specific prose in the author's voice.
- Fixed numbered reference parsing in `audit_draft.py` and `verify_citations.py` to stop at the next Markdown heading (so appendix numbered lists are not parsed as references).

## v1.8.0 — 2026-12-31
- Added `references/publishing-guide.md` covering when, where, and how to publish (preprints vs. conferences vs. journals, simultaneous-submission prohibition, predatory-venue checks via `Think. Check. Submit.` / `Think. Check. Attend.`, `DOAJ`, `DBLP`, `CORE`, `Open Policy Finder`, `ORCID`, `Zenodo`, `OSF`, revision/rebuttal, and camera-ready).
- Added `assets/cover-letter-template.md` and `assets/response-to-reviewers-template.md`.
- Updated `references/sources-registry.md`, `SKILL.md`, and `README.md`.

## v1.7.1 — 2026-12-31
- Added top-level MIT `LICENSE` (`Copyright (c) 2026 mitishapatidar`) for original repository files; `references/ml-writing-pack/LICENSE` remains intact.

## v1.7.0 — 2026-12-31
- Added `verify_citations.py` (DOI/arXiv/title existence check) with offline tests.
- `audit_draft.py` now checks numbered (IEEE-style) citations.
- Added Gate 0, approval stops, `research-state.md` template, beginner mode, two evals and an example.
- arXiv search applies `--year-min` in the query. Moved `user-patterns.md` to `docs/`.

## v1.6.0 — 2026-12-31
- Added `skill/overall-research-skill/scripts/search_open_papers.py`: stdlib-only, zero-API-key CLI querying OpenAlex, Crossref (`type:journal-article`), Europe PMC, and arXiv with normalized Markdown/JSON output.
- Added `tests/test_search_open_papers.py` (offline mocked tests for all 4 providers, abstract reconstruction, and error handling).

## v1.5.0 — 2026-12-31
- Added `references/open-access-best-practices.md` distilled from four CC BY *PLOS Computational Biology* articles (Mensh & Kording 2017, Pautasso 2013, Sandve et al. 2013, Rougier et al. 2014) with verified DOIs.
- Documented free, no-key scholarly APIs (OpenAlex, Crossref, Europe PMC, arXiv) in `sources-registry.md`, `citation-and-formatting.md`, and `README.md`, noting Google Scholar has no official free public API.

## v1.4.0 — 2026-12-31
- Added permanent stdlib unit test suite under `tests/` (`test_audit_draft.py`, `test_validate_skill.py`).
- Added cross-platform GitHub Actions CI workflow (`.github/workflows/ci.yml`, Ubuntu + Windows, Python 3.12).
- Added Codex UI metadata (`skill/overall-research-skill/agents/openai.yaml`).
- Added `CONTRIBUTING.md` and `CHANGELOG.md`; tightened `.gitattributes` to enforce LF on `.yml`/`.yaml`.
- Rewrote `README.md` with architecture diagram, scannable standards table, Quick Start, and CI status badge.

## v1.3.0 — 2026-12-30
- Added `references/research-workflow-and-presentations.md` (10-stage lifecycle, idea screening rubric, experiment/failure notebook, baseline reproduction, weekly PPT/demo guide, 9 researcher reading links, and 3-stage researcher readiness progression).
- Logged two user-provided source notes in `references/user-patterns.md` (including verified instructor correction for EECS 498-007/598-005).

## v1.2.0 — 2026-12-30
- Added English-only MIT-attributed ML/CV/NLP pack at `references/ml-writing-pack/` (36 reference/example files + `LICENSE` + `ATTRIBUTION.md`; excluded unverified PDF extract and non-English files).
- Restructured `README.md` with multi-agent installation guides and third-party attribution.

## v1.1.0 — 2026-12-30
- Added 7 original multi-discipline writing guides in `references/section-guides/` (`abstract`, `introduction`, `related-work`, `method`, `experiments-results`, `conclusion-limitations`, `paragraph-flow`).
- Added 4-part Drafting/Revision Output Contract in `SKILL.md` and 5-dimension adversarial rejection-risk check in `agents/reviewer.md`.

## v1.0.0-draft — 2026-12-30
- Added reporting/format reference modules (`paper-types-reviews`, `paper-types-qual-mixed`, `paper-types-cs-engineering`, `paper-types-theory-humanities`, `citation-and-formatting`, `user-patterns`).
- Added `agents/reviewer.md`, 3 starter templates in `assets/`, `scripts/validate_skill.py`, `scripts/audit_draft.py` (fixed single-line `.bib` parsing and Windows UTF-8 BOM handling), and `evals/evals.json`.

## v0.4.0 — 2026-12-30
- Initial scaffold: `SKILL.md`, `.agents/skills.json`, `.gitignore`, `.gitattributes`, `references/sources-registry.md`, `references/ethics-authorship-ai.md`, and `references/paper-types-imrad-empirical.md`.
