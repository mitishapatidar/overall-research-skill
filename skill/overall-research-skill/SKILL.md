---
name: overall-research-skill
description: Comprehensive, evidence-grounded workflow for planning, structuring, drafting, reviewing, and formatting academic research papers across empirical (IMRaD), randomized trial, observational, qualitative, mixed-methods, systematic review/meta-analysis (PRISMA), CS/engineering conference (IEEE/ACM/ML), theoretical, and humanities papers, with Markdown, LaTeX (.tex/.bib), and DOCX workflows. Use this skill whenever the user wants to write, outline, structure, revise, peer-review, audit citations for, or format a research paper, manuscript, literature review, survey, thesis chapter, or scholarly submission, even if they only mention an abstract, methodology, or venue like IEEE, ACM, APA, MLA, or Chicago.
---

# Overall Research Paper Skill

An evidence-grounded, modular workflow for planning, drafting, reviewing, and formatting research papers without fabricating data or citations.

## Core Principles (Why These Rules Exist)

1. **Zero fabrication:** Never invent citations, DOIs, authors, publication years, quotes, sample sizes, datasets, experimental results, p-values, confidence intervals, or figures. LLMs confidently produce plausible but false references and metrics, which causes desk rejection, retraction, or academic misconduct. Whenever source data is missing, insert an explicit placeholder (`[INSERT RESULT]`, `[INSERT DATA]`, or `[VERIFY CITATION]`).
2. **Evidence before prose:** Every factual claim, statistic, prior-work comparison, and conclusion must trace to a user-provided document, dataset, experiment log, or verified scholarly source (DOI/URL checked directly). Keep unsupported claims out of the draft or explicitly flag them as open questions.
3. **Design-driven standards:** Choose the reporting standard based on the **study design**, not by convenience or aesthetic preference, because journals and reviewers grade completeness against design-specific checklists (per the [EQUATOR Network](https://www.equator-network.org/)).
4. **Honest limitations and reproducibility:** Match claims in the title, abstract, and introduction to the actual evidence scope. Document assumptions, constraints, negative results, code/data availability, and missing items transparently (with brief justification where applicable).
5. **AI accountability and disclosure:** Under [ICMJE](https://www.icmje.org/recommendations/), [COPE](https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools), and [ACM](https://www.acm.org/publications/policies/policy-on-authorship) policies, AI tools **cannot** be listed as authors or co-authors; human authors remain fully responsible for accuracy, originality, plagiarism checks, and citations. Always check the target venue's latest AI disclosure policy before submission (rules differ across IEEE, ACM, ICMJE, and individual journals).
6. **Privacy, confidentiality, and data safety:** Do not paste confidential peer-review manuscripts, unpublished third-party submissions, private patient or personally identifiable information (PII), API keys/secrets, or unauthorized copyrighted full texts into AI tools or public repositories. Anonymize or redact sensitive details before analysis, and keep local private/copyrighted source files out of Git (e.g., inside `private/` or `raw-sources/`).

*(For verified URLs, editions, and redistribution terms of every cited standard, read [sources-registry.md](./references/sources-registry.md). For authorship criteria, CRediT roles, the publisher AI disclosure matrix, and ethics checks, read [ethics-authorship-ai.md](./references/ethics-authorship-ai.md).)*

## End-to-End Workflow (Gated Stages)

Do not skip straight to writing a full manuscript in one pass. Confirm the required inputs at each gate so errors do not compound downstream.

**Stop at the end of every gate:** summarize what was decided, ask the user to approve it, and do not start the next gate until they do.

**Keep state across sessions:** for any work longer than one reply, maintain `research-state.md` in the user's project from [research-state-template.md](./assets/research-state-template.md). Read it first when resuming and update it after each gate. Without file access, give the user the updated text to save.

**Natural, author-owned prose:** when drafting or revising, or when the user says the text sounds robotic or AI-written, read [natural-writing.md](./references/natural-writing.md).

**First-time or unsure researchers:** read [beginner-mode.md](./references/beginner-mode.md).

**Quantum computing / quantum information papers:** when planning, drafting, or auditing a quantum computing manuscript, read [patterns-quantum-computing.md](./references/patterns-quantum-computing.md) (small-sample `n = 10` OA observations, not rigid rules).

**Climate, carbon-market & carbon-accounting papers:** when planning, drafting, or auditing a carbon-credit, VCM, MRV, or climate-policy manuscript, read [patterns-climate-carbon.md](./references/patterns-climate-carbon.md) (small-sample `n = 10` OA observations, not rigid rules).

**Carbon dMRV, canopy height models & digital monitoring platforms:** when planning, drafting, or auditing a canopy height model (CHM), LiDAR/SAR/optical biomass, dMRV digital-platform, or carbon-credit trading-algorithm manuscript, read [patterns-carbon-dmrv-chm.md](./references/patterns-carbon-dmrv-chm.md) (small-sample `n = 10` OA observations + algorithm/sensor role map, not rigid rules).

**Computer science, AI & machine learning papers:** when planning, drafting, or auditing an empirical ML/DL, systems, LLM-evaluation, software-library, or CS survey paper, read [patterns-cs-ai-ml.md](./references/patterns-cs-ai-ml.md) (small-sample `n = 10` OA observations, not rigid rules).

**Biomedical & clinical research papers:** when planning, drafting, or auditing an RCT, cohort, case-control, diagnostic-accuracy, clinical-ML prediction, trial-protocol, or clinical systematic-review manuscript, read [patterns-biomedical-clinical.md](./references/patterns-biomedical-clinical.md) (small-sample `n = 10` OA observations, not rigid rules).

**Life sciences, genomics, ecology & environmental-science papers:** when planning, drafting, or auditing a wet-lab/CRISPR, evolutionary review, genomics benchmark, microbiome/ecology, conservation/eDNA, genome-assembly data descriptor, or bio-standards manuscript, read [patterns-life-sciences-bio.md](./references/patterns-life-sciences-bio.md) (small-sample `n = 10` OA observations, not rigid rules).

**Social sciences, economics, education & policy papers:** when planning, drafting, or auditing a field RCT, natural experiment, DiD/IV/2SLS econometric study, observational equity analysis, mixed-methods program evaluation, or policy/education review, read [patterns-social-sciences-economics.md](./references/patterns-social-sciences-economics.md) (small-sample `n = 10` OA observations, not rigid rules).

**Qualitative & mixed-methods papers:** when planning, drafting, or auditing semi-structured interviews, focus groups, thematic analysis, phenomenology/IPA, ethnography, grounded theory, explanatory/convergent mixed methods, or qualitative evidence synthesis (QES), read [patterns-qualitative-mixed-methods.md](./references/patterns-qualitative-mixed-methods.md) (small-sample `n = 10` OA observations, not rigid rules).

**Engineering, physics, energy & materials papers:** when planning, drafting, or auditing experimental physics/device studies, materials fabrication & characterization, robotics systems/user studies, FEA/FEM/FDTD/DFT simulations, metrology/uncertainty models, solar/battery studies, or technical reviews, read [patterns-engineering-physics-materials.md](./references/patterns-engineering-physics-materials.md) (small-sample `n = 10` OA observations, not rigid rules).

**Humanities, law & ethics papers:** when planning, drafting, or auditing normative/analytic philosophy, AI ethics, bioethics (incl. systematic bioethics reviews), doctrinal/comparative law, socio-legal ethnography, archival history, or literary-history manuscripts, read [patterns-humanities-law-ethics.md](./references/patterns-humanities-law-ethics.md) (small-sample `n = 10` OA observations, not rigid rules).

### Gate 0: From Zero to a Research Question (skip if the user already has one)
1. Ask about interests, field, skills, available time, data/compute access and deadline.
2. Offer 3 candidate topics, each with a narrow question, the data or method needed, and the main risk.
3. Search real literature for the chosen topic (`scripts/search_open_papers.py` or web search) and record only works that were actually returned.
4. State the gap as a hypothesis to test, not a proven fact, then check feasibility with the user.

### Gate 1: Scope and Target Selection
*(If still choosing a topic, running experiments, reproducing baselines, or preparing a progress deck/demo, also consult [research-workflow-and-presentations.md](./references/research-workflow-and-presentations.md).)*
Identify and confirm before outlining:
- **Paper type / study design** (e.g., original empirical/IMRaD, RCT, observational, qualitative, mixed methods, systematic review/meta-analysis, CS/engineering systems or ML paper, theoretical/conceptual, humanities essay)
- **Discipline and target venue** (journal, conference, thesis committee, or class rubric)
- **Output format** (Markdown, LaTeX `.tex` + `.bib`, or DOCX/Word)
- **Citation style** (e.g., IEEE numbered, ACM, APA 7, MLA 9, Chicago 18 Notes-Bibliography, NLM/Vancouver)
- **Available inputs** (PDFs, notes, datasets, code, experimental logs, drafts, rubrics)

### Gate 2: Contribution, Research Question, and Standard Selection
- State the research problem, explicit gap supported by cited literature, research question(s) or hypothesis, and concrete contributions (1–4 falsifiable or verifiable statements).
- Select the matching reporting guideline(s) and check current official instructions:
  - Randomized controlled trials → **CONSORT 2025** (30-item checklist)
  - Observational studies (cohort, case-control, cross-sectional) → **STROBE** (22-item checklist)
  - Systematic reviews & meta-analyses → **PRISMA 2020** (27-item checklist + flow diagram)
  - Qualitative research → **SRQR** (21 items) or **COREQ** (32 items, interviews/focus groups)
  - AI/ML prediction models → **TRIPOD+AI** (27 items)
  - Animal studies → **ARRIVE 2.0**
  - Social/behavioral sciences → **APA 7 JARS** (`JARS-Quant`, `JARS-Qual`, `JARS-Mixed`, `JARS-REC`)
  - CS / ML / engineering venues → **IEEE**, **ACM (`acmart`)**, or venue-specific checklists (e.g., **NeurIPS** paper checklist)
  - Humanities → **MLA 9** or **Chicago 18** (Notes-Bibliography)

*(Load only the matching file(s) from `references/`: [paper-types-imrad-empirical.md](./references/paper-types-imrad-empirical.md) | [paper-types-reviews.md](./references/paper-types-reviews.md) | [paper-types-qual-mixed.md](./references/paper-types-qual-mixed.md) | [paper-types-cs-engineering.md](./references/paper-types-cs-engineering.md) | [paper-types-theory-humanities.md](./references/paper-types-theory-humanities.md). For optional real-literature search via user PDFs, open APIs, or Consensus MCP, see [citation-and-formatting.md](./references/citation-and-formatting.md).)*

### Gate 3: Evidence Matrix and Structured Outline
- Build a claim-to-evidence table before drafting using [evidence-matrix-template.md](./assets/evidence-matrix-template.md): `Section | Claim / Finding | Source (file/DOI/URL/table) | Verification Status`.
- Outline every required section using [outline-template.md](./assets/outline-template.md), including word/page limits, planned tables/figures, and required front/back matter (abstract, keywords/index terms, ethics/IRB, funding, CRediT roles, data/code availability, AI disclosure, references).

### Gate 4: Section-by-Section Drafting
- **Load only the single section guide needed** for the active edit target (do not preload all files in `references/section-guides/` at once):
  - [abstract.md](./references/section-guides/abstract.md) | [introduction.md](./references/section-guides/introduction.md) | [related-work.md](./references/section-guides/related-work.md) | [method.md](./references/section-guides/method.md) | [experiments-results.md](./references/section-guides/experiments-results.md) | [conclusion-limitations.md](./references/section-guides/conclusion-limitations.md) | [paragraph-flow.md](./references/section-guides/paragraph-flow.md)
  - For **ML/CV/NLP concrete templates & annotated micro-examples** (MIT-attributed English pack), optionally load **only** the single matching file via [ml-writing-pack/examples/index.md](./references/ml-writing-pack/examples/index.md) (or one guide inside `references/ml-writing-pack/`; see [ATTRIBUTION.md](./references/ml-writing-pack/ATTRIBUTION.md)).
- Draft one major section at a time (or in logical pairs), matching the evidence matrix strictly.
- Keep **Results** factual (observed numbers, variance/error bars, effect sizes, exact tests where available) and separate interpretation into **Discussion**.
- Use placeholders (`[INSERT RESULT]`, `[VERIFY CITATION]`) instead of guessing missing values.
- Flag scope mismatches whenever draft claims exceed the underlying evidence.
- **Drafting / revision output contract** (keep concise—do not pad with filler prose):
  1. Compact section outline (3–7 bullets).
  2. Draft or revised paragraphs (optionally labeled by role when revising: `context`, `gap`, `method`, `evidence`, `limit`, `takeaway`).
  3. Brief self-review note (flow, frozen terminology, unsupported claims, missing inputs).
  4. Claim-to-evidence map for headline claims: `Claim | Evidence | Status (supported / needs evidence)`.

### Gate 5: Verification, Citation Audit, and Review
Before calling a draft complete, run [audit_draft.py](./scripts/audit_draft.py) (when Python is available), perform an independent review using [reviewer.md](./agents/reviewer.md), and finish [submission-checklist-template.md](./assets/submission-checklist-template.md):
0. **Existence check:** run [verify_citations.py](./scripts/verify_citations.py) on the `.bib` or numbered reference list. Resolve every `MISMATCH` and `NOT_FOUND`; report `UNCHECKED` as not verified. Existence does not prove the source supports the claim, so read the source for that.
1. **Citation integrity:** Every in-text citation maps to a reference entry and vice versa; metadata (authors, year, title, venue, DOI/URL) is verified from a primary source or marked `[VERIFY]`.
2. **Claim-to-evidence check:** No number, causal verb, or generalization goes beyond the evidence matrix.
3. **Checklist coverage:** Walk the selected reporting guideline item-by-item and mark `Covered`, `Missing`, `N/A`, or `Needs User Input`.
4. **Submission compliance:** Confirm target venue rules for template, page limit, anonymization (if double-blind), ethics/IRB, authorship/CRediT (`ANSI/NISO Z39.104-2022`), and AI disclosure.

### Gate 6: Target Formatting, Publishing & Handoff
- Format into the requested output (Markdown, LaTeX `.tex` + `.bib`, or DOCX/Word) per [citation-and-formatting.md](./references/citation-and-formatting.md) without overriding locked venue margins/fonts (e.g., ACM `acmart`/TAPS or IEEE templates).
- For **when, where, and how to publish** (preprint vs. conference vs. journal, avoiding predatory venues, cover letters, and rebuttal/camera-ready steps), read [publishing-guide.md](./references/publishing-guide.md) and use [cover-letter-template.md](./assets/cover-letter-template.md) / [response-to-reviewers-template.md](./assets/response-to-reviewers-template.md) when needed.
- Deliver a short handoff list of all remaining `[INSERT ...]`, `[VERIFY ...]`, and venue-specific manual checks for the human author to resolve before submission.

## Modular File Map (Progressive Disclosure)

Load only the reference file matching the current task.

| Path | Purpose |
| :--- | :--- |
| `references/sources-registry.md` | Verified official guideline URLs, editions, license/redistribution status, and user-provided sources |
| `references/paper-types-imrad-empirical.md` | Original empirical, CONSORT 2025, STROBE, ARRIVE 2.0, APA 7 JARS-Quant |
| `references/paper-types-reviews.md` | Systematic reviews, meta-analyses, scoping reviews, surveys, PRISMA 2020 |
| `references/paper-types-qual-mixed.md` | Qualitative (SRQR, COREQ, JARS-Qual) and mixed-methods (JARS-Mixed) |
| `references/paper-types-cs-engineering.md` | IEEE, ACM (`acmart`), TRIPOD+AI, NeurIPS reproducibility/limitations |
| `references/patterns-quantum-computing.md` | Optional small-sample (`n = 10` OA) quantum computing observations (load only for quantum computing / quantum information papers) |
| `references/patterns-climate-carbon.md` | Optional small-sample (`n = 10` OA) climate, carbon-market & MRV observations (load only for climate / carbon-credit / carbon-accounting papers) |
| `references/patterns-carbon-dmrv-chm.md` | Optional small-sample (`n = 10` OA) dMRV, CHM, digital-platform & algorithm-role observations (load only for CHM / LiDAR-biomass / dMRV / trading-system papers) |
| `references/patterns-cs-ai-ml.md` | Optional small-sample (`n = 10` OA) CS, AI & ML observations (load only for empirical ML, systems, LLM-eval, software, or CS survey papers) |
| `references/patterns-biomedical-clinical.md` | Optional small-sample (`n = 10` OA) biomedical & clinical observations (load only for RCT, observational, diagnostic, clinical-ML, protocol, or clinical SR papers) |
| `references/patterns-life-sciences-bio.md` | Optional small-sample (`n = 10` OA) life-sciences, genomics & ecology observations (load only for wet-lab, bio-benchmark, ecology, conservation, or genome data papers) |
| `references/patterns-social-sciences-economics.md` | Optional small-sample (`n = 10` OA) social-sciences, economics, education & policy observations (load only for RCT/quasi-exp/DiD/IV, observational, mixed-methods eval, or review papers) |
| `references/patterns-qualitative-mixed-methods.md` | Optional small-sample (`n = 10` OA) qualitative & mixed-methods observations (load only for interview, focus-group, ethnography, IPA, grounded-theory, MM, or QES papers) |
| `references/patterns-engineering-physics-materials.md` | Optional small-sample (`n = 10` OA) engineering, physics, energy & materials observations (load only for device, materials, robotics, FEA/sim, metrology, or tech-review papers) |
| `references/patterns-humanities-law-ethics.md` | Optional small-sample (`n = 10` OA) humanities, law & ethics observations (load only for philosophy, bioethics, AI ethics, doctrinal/socio-legal, archival history, or literary papers) |
| `references/paper-types-theory-humanities.md` | Theoretical/conceptual papers, MLA 9, Chicago 18 |
| `references/citation-and-formatting.md` | Citation styles, BibTeX/LaTeX `.tex`/`.bib`, Markdown, DOCX/Pandoc, optional Consensus MCP |
| `references/ethics-authorship-ai.md` | ICMJE authorship, CRediT (14 roles), COPE/IEEE/ACM/ICMJE AI disclosure matrix, ethics checklist |
| `references/open-access-best-practices.md` | Distilled CC BY *PLOS Comput Biol* rules: structuring (`C–C–C`), literature reviews, reproducibility, figures |
| `references/research-workflow-and-presentations.md` | Idea screening, 10-stage workflow, experiment/failure log, reproduction, weekly PPT/demo guide, 9 researcher links |
| `references/beginner-mode.md` | Plain-language guidance for first-time researchers |
| `references/natural-writing.md` | Clear, specific prose in the author's own voice; `scripts/style_check.py` flags stock phrasing |
| `references/publishing-guide.md` | When, where, and how to publish (preprints, predatory-venue checks, DOAJ, Open Policy Finder, ORCID/Zenodo/OSF, rebuttal/camera-ready) |
| `references/section-guides/` | 7 original per-section writing & flow guides (load only 1 needed guide per edit target) |
| `references/ml-writing-pack/` | 36 English ML/CV/NLP section guides & micro-examples (MIT-attributed; see `ATTRIBUTION.md` & `LICENSE`) |
| `agents/reviewer.md` | Independent rubric-based peer-review, citation-audit & 5-dimension adversarial prompt |
| `agents/openai.yaml` | Codex UI display metadata (`display_name`, `short_description`, `default_prompt`) |
| `assets/` | `evidence-matrix-template.md`, `outline-template.md`, `research-state-template.md`, `cover-letter-template.md`, `response-to-reviewers-template.md`, `submission-checklist-template.md` |
| `scripts/` | `validate_skill.py` (skill/link/LF), `audit_draft.py` (placeholders + `.bib` + numbered citations), `verify_citations.py` (existence check), `style_check.py` (stock phrases + long sentences), `search_open_papers.py` (free no-key OpenAlex/Crossref/Europe PMC/arXiv CLI) |
| `evals/` | Test prompts and assertions for verifying this skill (excluded from `.skill` package) |
