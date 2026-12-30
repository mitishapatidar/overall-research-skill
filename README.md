# Overall Research Paper Skill (`overall-research-skill`)

An evidence-grounded, multi-discipline AI agent skill for planning, structuring, drafting, auditing, and formatting academic research papers—built to work across Antigravity, Claude Code, Codex, and Gemini.

> **Status:** `v1.3` (1 source note logged in `references/user-patterns.md` and distilled into `references/research-workflow-and-presentations.md`; more personal source docs/papers can be added over time).
> **Attribution Notice:** This repository combines original workflow, reporting-standard summaries, templates, and Python tooling with an optional English-only ML/CV/NLP writing pack (`references/ml-writing-pack/`) adapted under the **MIT License** from [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) (`Copyright (c) 2026 Master-cai`). Much of the writing methodology in that upstream pack originates from **Prof. Peng Sida's** open study notes ([pengsida/learning_research](https://github.com/pengsida/learning_research) | [Notion notes](https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e)). See [ATTRIBUTION.md](./skill/overall-research-skill/references/ml-writing-pack/ATTRIBUTION.md) for exact details and exclusions.

---

## Repository Overview

One portable skill package lives at `skill/overall-research-skill/`:

```text
.
├── .agents/skills.json                         # Auto-discovery config for Antigravity workspaces
├── .gitattributes                              # Enforces LF line endings across OSes
├── .gitignore                                  # Excludes secrets, raw-sources/, private/, build outputs
└── skill/overall-research-skill/
    ├── SKILL.md                                # Core principles, 6 gated stages, Output Contract, router
    ├── agents/reviewer.md                      # Independent audit & 5-dimension adversarial review role
    ├── assets/                                 # Evidence matrix, outline, and submission checklists
    ├── evals/evals.json                        # Realistic test prompts (excluded from .skill packages)
    ├── references/
    │   ├── *.md                                # 10 domain, workflow, format, ethics, sources & user-pattern modules
    │   ├── section-guides/                     # 7 original multi-discipline section & flow guides
    │   └── ml-writing-pack/                    # 36 English ML/CV/NLP guides/examples + LICENSE + ATTRIBUTION.md
    └── scripts/
        ├── validate_skill.py                   # Checks frontmatter rules, LF endings, and relative links
        └── audit_draft.py                      # Checks placeholders ([INSERT]/[VERIFY]/TODO) & .bib mismatches
```

## Typical Use Cases

- Framing a research gap, study design, evidence matrix, and venue-aligned outline before writing (plus idea screening, experiment/failure logging, baseline reproduction, and weekly PPT/demo prep)
- Drafting or revising **Abstract, Introduction, Related Work, Method, Experiments/Results, Discussion, Limitations, and Conclusion** using progressive disclosure (load only the single guide needed)
- Checking reporting-checklist completeness: **IMRaD**, **CONSORT 2025**, **STROBE**, **PRISMA 2020** (`PRISMA-ScR`, `PRISMA-P`), **SRQR**, **COREQ**, **ARRIVE 2.0**, **TRIPOD+AI**, **APA 7 JARS**, **IEEE**, **ACM (`acmart`)**, **NeurIPS checklist**, **MLA 9**, and **Chicago 18**
- Running pre-submission adversarial review, claim-to-evidence audits, AI-disclosure checks (**ICMJE**, **COPE**, **IEEE**, **ACM**), and `CRediT` contributor roles
- Auditing drafts and `.bib` files programmatically for leftover placeholders, missing citations, unused entries, and duplicate keys
- Formatting deliverables in **Markdown**, **LaTeX (`.tex` + `.bib`)**, or **DOCX** (Pandoc `--citeproc` + `--reference-doc`)

---

## Installation

Run commands from the repository root (`overall-research-skill`).

### 1) Antigravity

- **Workspace (automatic):** Clone this repository and open it—`.agents/skills.json` already registers `skill/overall-research-skill/`.
- **Global (all projects):**
  ```bash
  mkdir -p "$HOME/.gemini/config/skills"
  cp -R skill/overall-research-skill "$HOME/.gemini/config/skills/"
  ```

### 2) Claude Code

- **Global:**
  ```bash
  mkdir -p "$HOME/.claude/skills"
  cp -R skill/overall-research-skill "$HOME/.claude/skills/"
  ```
- **Project-level:**
  ```bash
  mkdir -p .claude/skills
  cp -R skill/overall-research-skill .claude/skills/
  ```
Prompt example: `Use the overall-research-skill skill to outline my systematic review using PRISMA 2020 and audit my citations.`

### 3) Codex

```bash
mkdir -p "$CODEX_HOME/skills"
cp -R skill/overall-research-skill "$CODEX_HOME/skills/"
```
Prompt example: `Use $overall-research-skill to tighten my Introduction and run a claim-evidence check.`

### 4) Gemini

```bash
mkdir -p "$HOME/.gemini/skills"
cp -R skill/overall-research-skill "$HOME/.gemini/skills/"
```
Prompt example: `Follow overall-research-skill to revise my Methods section and verify reporting checklist gaps.`

---

## Verification & Utility Scripts (Stdlib Python)

Validate the skill package (frontmatter, LF endings, relative links):

```bash
python skill/overall-research-skill/scripts/validate_skill.py skill/overall-research-skill
```

Audit a manuscript draft and bibliography before submission:

```bash
python skill/overall-research-skill/scripts/audit_draft.py paper.md --bib references.bib
```

## Optional Real-Literature Sources

This skill works with user-supplied PDFs/notes and open scholarly databases (arXiv, PubMed / Europe PMC, Crossref). For semantic peer-reviewed search, [Consensus](https://consensus.app/) offers a remote MCP server (`https://mcp.consensus.app/mcp`, OAuth) and REST API (`https://api.consensus.app/v1/search`)—both require your own account and are strictly optional. Never commit API keys to Git.

## Privacy & Safety

- Keep private, unpublished, or copyrighted PDFs, videos, and drafts inside `private/` or `raw-sources/` (already ignored by `.gitignore`).
- Do not paste confidential peer-review manuscripts, private patient/PII data, or secrets into unapproved AI tools or public pull requests.
- Copyrighted/restricted external standards (APA 7, MLA 9, Chicago 18, SRQR, COREQ, IEEE/ACM policies) are summarized in original wording with links to official primary sources—never redistributed verbatim.

---

## Credits

- **Official standards & registries cited:** EQUATOR Network, CONSORT 2025, STROBE, PRISMA 2020, ARRIVE 2.0, `TRIPOD+AI`, ICMJE, COPE, NISO `CRediT`, APA Style JARS, IEEE Author Center, ACM, NeurIPS, MLA, Chicago, and Pandoc (full URLs and license status in [sources-registry.md](./skill/overall-research-skill/references/sources-registry.md)).
- **Third-party writing pack (`references/ml-writing-pack/`):** Adapted from [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) (`MIT License`, `Copyright (c) 2026 Master-cai`), grounded in Prof. Peng Sida's open notes ([pengsida/learning_research](https://github.com/pengsida/learning_research)).

## License

- **Top-level repository (original files):** No `LICENSE` file has been selected yet—standard default copyright applies until one is added.
- **`skill/overall-research-skill/references/ml-writing-pack/`:** Remains under its original **MIT License**; see [LICENSE](./skill/overall-research-skill/references/ml-writing-pack/LICENSE) and [ATTRIBUTION.md](./skill/overall-research-skill/references/ml-writing-pack/ATTRIBUTION.md).
