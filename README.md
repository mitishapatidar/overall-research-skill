# overall-research-skill

[![CI](https://github.com/mitishapatidar/overall-research-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/mitishapatidar/overall-research-skill/actions/workflows/ci.yml)

Evidence-grounded, portable AI agent skill for planning, structuring, drafting, auditing, and formatting academic research papers across disciplines—compatible with **Antigravity**, **Claude Code**, **Codex**, and **Gemini**.

---

## Why This Skill Exists

General-purpose prompts frequently fabricate citations, invent statistics, skip reporting checklists, or overclaim findings. `overall-research-skill` replaces one-shot drafting with a **gated, progressive-disclosure workflow**, explicit `[INSERT ...]` / `[VERIFY ...]` placeholders, design-specific checklists, an independent 5-dimension reviewer prompt, and deterministic Python verification scripts.

## Architecture

```mermaid
flowchart LR
    G1["Gate 1: Scope & Target"] --> G2["Gate 2: RQ & Reporting Standard"]
    G2 --> G3["Gate 3: Evidence Matrix & Outline"]
    G3 --> G4["Gate 4: Section Drafting"]
    G4 --> G5["Gate 5: Audit & Peer Review"]
    G5 --> G6["Gate 6: Format & Handoff"]

    subgraph LoadOnDemand["Progressive Disclosure (Load Only What Is Needed)"]
        R1["references/*.md (13 core + 10 OA pattern guides)"]
        R2["section-guides/ (7 original)"]
        R3["ml-writing-pack/ (36 MIT English)"]
        A1["agents/reviewer.md + assets/"]
        S1["scripts/ (validate, audit, verify, style, free search)"]
    end

    G2 -.-> R1
    G4 -.-> R2
    G4 -.-> R3
    G5 -.-> A1
    G5 -.-> S1
```

---

## Supported Paper Types & Standards

| Category | Standards / Guides Covered | Reference Module |
| :--- | :--- | :--- |
| **Empirical / IMRaD** | ICMJE IMRaD, CONSORT 2025 (30 items), STROBE (22), ARRIVE 2.0 (21), APA 7 `JARS-Quant` | [`paper-types-imrad-empirical.md`](./skill/overall-research-skill/references/paper-types-imrad-empirical.md) |
| **Reviews & Surveys** | PRISMA 2020 (27 items + 4-stage flow), PRISMA-ScR, PRISMA-P, PROSPERO, RoB 2 / ROBINS-I, narrative surveys | [`paper-types-reviews.md`](./skill/overall-research-skill/references/paper-types-reviews.md) |
| **Qualitative & Mixed** | SRQR (21), COREQ (32), APA 7 `JARS-Qual` & `JARS-Mixed` | [`paper-types-qual-mixed.md`](./skill/overall-research-skill/references/paper-types-qual-mixed.md) |
| **CS, Engineering & ML** | IEEE (`IEEEtran`), ACM (`acmart`, CCS, `ACM-Reference-Format`), NeurIPS checklist, `TRIPOD+AI` (27) | [`paper-types-cs-engineering.md`](./skill/overall-research-skill/references/paper-types-cs-engineering.md) |
| **Theory & Humanities** | Formal theorem/proof rigor, conceptual essays, MLA 9, Chicago 18 (Notes-Bibliography) | [`paper-types-theory-humanities.md`](./skill/overall-research-skill/references/paper-types-theory-humanities.md) |
| **Ethics, Authorship & AI** | ICMJE 4 criteria, `CRediT` (14 roles), COPE / IEEE / ACM / ICMJE AI disclosure matrix | [`ethics-authorship-ai.md`](./skill/overall-research-skill/references/ethics-authorship-ai.md) |
| **Citations & Outputs** | Markdown, LaTeX (`.tex` + `.bib`), DOCX (`pandoc --citeproc --reference-doc`), optional Consensus MCP/API | [`citation-and-formatting.md`](./skill/overall-research-skill/references/citation-and-formatting.md) |
| **Open-Access Best Practices** | CC BY *PLOS Comput Biol* guides: paper structuring (`C–C–C`), literature reviews, reproducibility, figures | [`open-access-best-practices.md`](./skill/overall-research-skill/references/open-access-best-practices.md) |
| **Publishing Guide** | When/where/how to publish, preprints vs. conferences vs. journals, predatory-venue checks (`Think. Check. Submit.` / `Attend.`), `DOAJ`, `Open Policy Finder`, `ORCID`/`Zenodo`/`OSF`, rebuttal | [`publishing-guide.md`](./skill/overall-research-skill/references/publishing-guide.md) |
| **Full Research Lifecycle** | 3-stage readiness, 10-stage workflow, idea screening, experiment/failure log, weekly PPT/demo guide | [`research-workflow-and-presentations.md`](./skill/overall-research-skill/references/research-workflow-and-presentations.md) |
| **Natural Writing & Style** | Clear, specific prose in the author's voice (not an AI-detector bypass); `style_check.py` flags stock phrasing and >40-word sentences | [`natural-writing.md`](./skill/overall-research-skill/references/natural-writing.md) |
| **Section Prose & Flow** | 7 original multi-discipline guides (`abstract`, `introduction`, `related-work`, `method`, `experiments-results`, `conclusion-limitations`, `paragraph-flow`) | [`references/section-guides/`](./skill/overall-research-skill/references/section-guides/) |
| **ML/CV/NLP Examples** | 36 English guides & micro-examples (MIT-attributed pack; loaded one file at a time) | [`ml-writing-pack/examples/index.md`](./skill/overall-research-skill/references/ml-writing-pack/examples/index.md) |

*(Restricted/copyrighted external standards such as APA 7, MLA 9, Chicago 18, SRQR, COREQ, and publisher policies are summarized in original wording with official links—see [`sources-registry.md`](./skill/overall-research-skill/references/sources-registry.md).)*

## Field-Specific Open-Access Pattern Guides (`100` Verified Full-Text Papers)

> **Small-sample note:** Each guide below distills patterns seen in at least 4 of 10 peer-reviewed open-access papers read in full and verified with `scripts/verify_citations.py` (`10/10 VERIFIED` per field). They are **observations from small samples (`n = 10`), not universal rules or rigid templates**. Full per-paper tables, verification logs, and real QA defects live in [`docs/paper-analysis/`](./docs/paper-analysis/).

| Field | Pattern Guide (Conditional Load) | Full-Text Audit Log |
| :--- | :--- | :--- |
| **Quantum Computing** | [`patterns-quantum-computing.md`](./skill/overall-research-skill/references/patterns-quantum-computing.md) | [`quantum-computing.md`](./docs/paper-analysis/quantum-computing.md) |
| **Climate & Carbon Credits** | [`patterns-climate-carbon.md`](./skill/overall-research-skill/references/patterns-climate-carbon.md) | [`climate-carbon.md`](./docs/paper-analysis/climate-carbon.md) |
| **Carbon dMRV, CHM & Platforms** | [`patterns-carbon-dmrv-chm.md`](./skill/overall-research-skill/references/patterns-carbon-dmrv-chm.md) | [`carbon-dmrv-chm.md`](./docs/paper-analysis/carbon-dmrv-chm.md) |
| **CS, AI & Machine Learning** | [`patterns-cs-ai-ml.md`](./skill/overall-research-skill/references/patterns-cs-ai-ml.md) | [`cs-ai-ml.md`](./docs/paper-analysis/cs-ai-ml.md) |
| **Biomedical & Clinical** | [`patterns-biomedical-clinical.md`](./skill/overall-research-skill/references/patterns-biomedical-clinical.md) | [`biomedical-clinical.md`](./docs/paper-analysis/biomedical-clinical.md) |
| **Life Sciences, Genomics & Ecology** | [`patterns-life-sciences-bio.md`](./skill/overall-research-skill/references/patterns-life-sciences-bio.md) | [`life-sciences-bio.md`](./docs/paper-analysis/life-sciences-bio.md) |
| **Social Sciences, Econ & Policy** | [`patterns-social-sciences-economics.md`](./skill/overall-research-skill/references/patterns-social-sciences-economics.md) | [`social-sciences-economics.md`](./docs/paper-analysis/social-sciences-economics.md) |
| **Qualitative & Mixed Methods** | [`patterns-qualitative-mixed-methods.md`](./skill/overall-research-skill/references/patterns-qualitative-mixed-methods.md) | [`qualitative-mixed-methods.md`](./docs/paper-analysis/qualitative-mixed-methods.md) |
| **Engineering, Physics & Materials** | [`patterns-engineering-physics-materials.md`](./skill/overall-research-skill/references/patterns-engineering-physics-materials.md) | [`engineering-physics-materials.md`](./docs/paper-analysis/engineering-physics-materials.md) |
| **Humanities, Law & Ethics** | [`patterns-humanities-law-ethics.md`](./skill/overall-research-skill/references/patterns-humanities-law-ethics.md) | [`humanities-law-ethics.md`](./docs/paper-analysis/humanities-law-ethics.md) |

---

## Quick Start

Check that references exist:

```bash
python skill/overall-research-skill/scripts/verify_citations.py references.bib
```

See [examples/zero-to-paper.md](./examples/zero-to-paper.md). Install by running the matching command from the repository root:

| Agent / Tool | Install Path / Setup |
| :--- | :--- |
| **Antigravity (workspace)** | Clone and open—`.agents/skills.json` auto-discovers `skill/overall-research-skill/` |
| **Antigravity (global)** | `mkdir -p "$HOME/.gemini/config/skills" && cp -R skill/overall-research-skill "$HOME/.gemini/config/skills/"` |
| **Claude Code (global)** | `mkdir -p "$HOME/.claude/skills" && cp -R skill/overall-research-skill "$HOME/.claude/skills/"` |
| **Claude Code (project)** | `mkdir -p .claude/skills && cp -R skill/overall-research-skill .claude/skills/` |
| **Codex** | `mkdir -p "$CODEX_HOME/skills" && cp -R skill/overall-research-skill "$CODEX_HOME/skills/"` |
| **Gemini** | `mkdir -p "$HOME/.gemini/skills" && cp -R skill/overall-research-skill "$HOME/.gemini/skills/"` |

**Example prompt:**
```text
Use overall-research-skill to outline a PRISMA 2020 systematic review, build an evidence matrix template, and audit paper.md against references.bib.
```

---

## Verification & Tooling

All scripts use the Python standard library (zero required third-party packages; PyYAML is used automatically if installed).

```bash
# Validate SKILL.md frontmatter, LF line endings, and relative links
python skill/overall-research-skill/scripts/validate_skill.py skill/overall-research-skill

# Audit a manuscript (.md or .tex) for unresolved placeholders and .bib mismatches
python skill/overall-research-skill/scripts/audit_draft.py paper.md --bib references.bib

# Flag stock phrasing and sentences over 40 words (editing hints only, not an AI detector)
python skill/overall-research-skill/scripts/style_check.py paper.md

# Search free, no-key scholarly APIs (openalex | crossref | europepmc | arxiv)
python skill/overall-research-skill/scripts/search_open_papers.py "PRISMA 2020" --source europepmc --limit 3

# Run the automated unit test suite (also run in CI on Ubuntu + Windows)
python -m unittest discover -s tests -v
```

---

## Repository Layout

```text
.
├── .agents/skills.json                  # Antigravity workspace discovery manifest
├── .github/workflows/ci.yml             # Cross-platform CI (validator, unit tests, LF check)
├── .gitattributes                       # Enforces LF line endings across OSes
├── .gitignore                           # Excludes secrets, private/, raw-sources/, build outputs
├── CHANGELOG.md                         # Release history (current: v1.9.0)
├── CITATION.cff                         # GitHub citation metadata (CFF 1.2.0)
├── CONTRIBUTING.md                      # Source, copyright, privacy, and check guidelines
├── LICENSE                              # MIT License (original files)
├── docs/
│   ├── paper-analysis/                  # 10 field audit tables (100 verified OA full texts)
│   └── user-patterns.md                 # Logged personal source notes
├── examples/zero-to-paper.md            # Gate 0 -> Gate 6 example prompt flow
├── tests/                               # Stdlib unittest suite (scripts + evals.json schema)
└── skill/overall-research-skill/
    ├── SKILL.md                         # Core principles, Gates 0-6, Output Contract, router
    ├── agents/
    │   ├── openai.yaml                  # Codex display metadata
    │   └── reviewer.md                  # Independent audit, cross-field QA & 5-dimension prompt
    ├── assets/                          # Outline, evidence matrix, research-state, cover letter, rebuttal, submission templates
    ├── evals/evals.json                 # 25 evaluation prompts (excluded from .skill packages)
    ├── references/                      # 23 modules (13 core + 10 OA pattern guides) + section-guides/ + ml-writing-pack/
    └── scripts/                         # validate_skill.py, audit_draft.py, verify_citations.py, style_check.py, search_open_papers.py
```

---

## Optional Literature Sources

This skill works with user-supplied PDFs/notes and **free, no-key scholarly APIs**: [OpenAlex](https://docs.openalex.org/), [Crossref](https://github.com/CrossRef/rest-api-doc), [Europe PMC](https://europepmc.org/RestfulWebService), and [arXiv](https://info.arxiv.org/help/api/index.html) (Google Scholar has no official free public API and should not be scraped). For semantic peer-reviewed search, [Consensus](https://consensus.app/) offers an optional remote MCP server (`https://mcp.consensus.app/mcp`, OAuth) and REST API (`https://api.consensus.app/v1/search`) requiring your own account. Never commit API keys to Git.

## Privacy & Third-Party Attribution

- Keep private, unpublished, or copyrighted PDFs, videos, and drafts inside `private/` or `raw-sources/` (gitignored). Do not paste confidential peer-review manuscripts, PII/patient data, or secrets into unapproved tools.
- `skill/overall-research-skill/references/ml-writing-pack/` contains 36 English reference files adapted under the **MIT License** from [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) (`Copyright (c) 2026 Master-cai`), with upstream methodology credited to Prof. Peng Sida's open notes ([pengsida/learning_research](https://github.com/pengsida/learning_research) | [Notion notes](https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e)). See [`ATTRIBUTION.md`](./skill/overall-research-skill/references/ml-writing-pack/ATTRIBUTION.md) for exact edits and exclusions.

## License

- **Original files in this repository:** MIT License ([`LICENSE`](./LICENSE)), `Copyright (c) 2026 mitishapatidar`.
- **`skill/overall-research-skill/references/ml-writing-pack/`:** Remains under its original **MIT License** ([`LICENSE`](./skill/overall-research-skill/references/ml-writing-pack/LICENSE)).

See [`CHANGELOG.md`](./CHANGELOG.md) for version history and [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening a pull request.
