# overall-research-skill

A portable, evidence-grounded AI agent skill for planning, structuring, drafting, reviewing, and formatting research papers across major academic disciplines and venues—without fabricating citations or results.

> **Status:** `v1.1` (built from verified public standards + original multi-discipline section-writing guides; custom user patterns in `references/user-patterns.md` are still awaiting source docs/papers).
> **License:** Not chosen yet. Until a `LICENSE` file is added, standard default copyright applies—do not redistribute or modify publicly without permission from the repository owner.

## What It Covers

- **Empirical & IMRaD papers**: ICMJE IMRaD, CONSORT 2025 (30 items), STROBE (22 items), ARRIVE 2.0 (21 items), APA 7 `JARS-Quant`
- **Reviews & surveys**: PRISMA 2020 (27 items + 4-stage flow accounting), PRISMA-ScR, PRISMA-P, PROSPERO, RoB 2 / ROBINS-I, non-PRISMA literature surveys
- **Qualitative & mixed methods**: SRQR (21 items), COREQ (32 items), APA 7 `JARS-Qual` & `JARS-Mixed`
- **CS, engineering & ML**: IEEE (`IEEEtran`), ACM (`acmart` + CCS + `ACM-Reference-Format`), NeurIPS reproducibility checklist, `TRIPOD+AI` (27 items)
- **Theoretical, conceptual & humanities**: Formal theorem/proof structure, argument-driven essays, MLA 9, Chicago 18 (Notes-Bibliography)
- **Ethics, authorship & AI disclosure**: ICMJE 4 criteria, CRediT (14 roles, `ANSI/NISO Z39.104-2022`), COPE / IEEE / ACM / ICMJE AI disclosure matrix, privacy guardrails
- **Section-by-section writing & prose guides** (`references/section-guides/`, original multi-discipline): Abstract, Introduction (backward-first planning + 4 openers), Related Work, Method (component triad + reproducibility), Experiments/Results, Discussion/Limitations/Conclusion, and Paragraph Flow / Reverse Outlining
- **Formats & tooling**: Markdown, LaTeX (`.tex` + `.bib`), DOCX (Pandoc `--citeproc` + `--reference-doc`), plus stdlib Python scripts (`validate_skill.py`, `audit_draft.py`)

## Repository Structure

```text
.
├── .agents/skills.json                         # Workspace discovery config for Antigravity
├── .gitattributes                              # Locks LF line endings across OSes
├── .gitignore                                  # Excludes secrets, raw-sources/, private/, build outputs
└── skill/overall-research-skill/
    ├── SKILL.md                                # Main workflow + routing (portable across AI agents)
    ├── agents/reviewer.md                      # Independent peer-review & citation-audit role
    ├── assets/                                 # Evidence matrix, outline, and submission checklists
    ├── references/
    │   ├── *.md                                # Design-, venue-, ethics-, and format-specific guides
    │   └── section-guides/                     # 7 original per-section drafting & flow guides
    ├── scripts/                                # validate_skill.py and audit_draft.py (stdlib Python)
    └── evals/evals.json                        # Realistic test prompts (excluded from packaged .skill zip)
```

## Using This Skill (Any AI Agent)

- **Antigravity**: Clone this repo and open it—`.agents/skills.json` points Antigravity directly to `skill/overall-research-skill/SKILL.md`.
- **Claude Code / other agents**: Copy `skill/overall-research-skill/` into your agent's skills directory (or point your agent to read `skill/overall-research-skill/SKILL.md`).
- **Validate locally**:
  ```bash
  python skill/overall-research-skill/scripts/validate_skill.py skill/overall-research-skill
  ```
- **Audit a manuscript draft + bibliography**:
  ```bash
  python skill/overall-research-skill/scripts/audit_draft.py paper.md --bib references.bib
  ```

## Optional Real-Literature Search: Consensus

This skill works with user-provided PDFs/notes and open scholarly databases (arXiv, PubMed/Europe PMC, Crossref). If you also want semantic search over peer-reviewed literature via [Consensus](https://consensus.app/):

- **Hosted MCP server**: `https://mcp.consensus.app/mcp` (OAuth login; docs: [docs.consensus.app/consensus-mcp](https://docs.consensus.app/consensus-mcp))
- **Claude Code CLI example**:
  ```bash
  claude mcp add consensus --transport http https://mcp.consensus.app/mcp
  ```
- **REST API** (optional): `https://api.consensus.app/v1/search` using `CONSENSUS_API_KEY` from [consensus.app/api-mcp](https://consensus.app/api-mcp). Never commit API keys to Git.

## Privacy & Copyright Rules

- Keep private, unpublished, or copyrighted PDFs/videos/drafts inside `private/` or `raw-sources/` (already ignored by `.gitignore`).
- Reference modules contain **original summaries and links** for copyrighted/restricted manuals (APA 7, MLA 9, Chicago 18, SRQR, COREQ, IEEE/ACM policies) rather than copying proprietary text.
