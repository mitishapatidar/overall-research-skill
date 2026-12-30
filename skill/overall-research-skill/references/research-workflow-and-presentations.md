# Research Workflow, Experiments & Presentations

Added from user-provided *Research Skills Development* notes (`2026-12-30`). Use this guide **before** drafting a paper (idea screening, baseline reproduction, experiment logging) and **after** drafting (progress decks, talks, demos). For manuscript drafting, reporting checklists, and verification, return to [SKILL.md](../SKILL.md).

## 1. End-to-End 10-Stage Research Lifecycle

| Stage | Core Output | Maps to `SKILL.md` |
| :--- | :--- | :--- |
| 1. Problem Identification | Concrete real-world problem and target setting | Gate 1 |
| 2. Literature Review | Verified prior-work notes + source entries | Gate 2 / Gate 3 |
| 3. Research Gap | Specific limitation, contradiction, or unanswered question | Gate 2 |
| 4. Research Question(s) | Clear, testable RQ(s) / objectives | Gate 2 |
| 5. Proposed Methodology | Design addressing the gap + assumptions | Gate 3 / `method.md` |
| 6. Implementation | Working code/protocol + reproduced baselines | Pre-draft (below) |
| 7. Experimental Evaluation | Controlled runs, metrics, variance/CIs | Pre-draft + `experiments-results.md` |
| 8. Result Analysis | Interpretation, failure diagnosis, limitations | Gate 4 / `conclusion-limitations.md` |
| 9. Research Paper Writing | Evidence-grounded manuscript + audit | Gates 4–6 |
| 10. Research Presentation | Progress slides, talk deck, demo / video | Section 4 (below) |

## 2. Idea Generation & Screening Rubric

Before committing weeks to an idea, evaluate it honestly on five checks (mark unknown items `[VERIFY]` instead of assuming):

| Criterion | Question to Answer | Evidence Needed |
| :--- | :--- | :--- |
| **Real problem** | Who actually faces this failure or limitation, and why does it matter? | Verified domain source or user observation |
| **Gap check** | Does verified prior work already solve this under the same conditions? | Literature search / `.bib` check |
| **Novelty / delta** | What concrete mechanism, insight, dataset, or analysis is new (not a trivial tweak)? | Side-by-side comparison vs. closest 2–3 baselines |
| **Feasibility** | Are required data, compute, participants, ethics approvals, and time realistically available? | Resource & constraint check |
| **Impact & testability** | How will you know if the idea **fails** (clear metric, baseline, falsifiable hypothesis)? | Defined success & kill criteria |

## 3. Experiment Notebook, Failure Debugging & Reproduction

Keep a structured record for **every** run—both successful and failed—so final paper numbers trace back cleanly (never reconstruct runs from memory):

### Minimum Run-Log Record
```markdown
- **Run ID / Date:** [e.g., exp-012 | YYYY-MM-DD]
- **Hypothesis / Goal:** [What single change or question this run tests]
- **Code / Commit & Config:** [commit hash, seed(s), key hyperparameters, command]
- **Data / Split & Hardware:** [dataset version, split, device/GPU, runtime]
- **Observed Metrics:** [exact raw outputs; never round away variance]
- **Outcome:** [SUCCESS | FAILED | INCONCLUSIVE]
- **Failure / Anomaly Diagnosis:** [Root cause hypothesis, log evidence, next action]
```

### Reproduction & Debugging Discipline
1. **Reproduce before modifying**: Implement or run the closest published baseline first and compare your result against the reported figure. Document any gap (missing hyperparameter, preprocessing difference, seed noise, code bug) before claiming improvements.
2. **Change one variable at a time** when diagnosing unexpected results or running ablations.
3. **Log dead ends**: Record why an approach failed (data leakage, underfitting, unstable loss, confounder, missing signal) so the paper's Discussion/Limitations and future runs stay honest.
4. **Separate private logs from public repos**: Keep raw private/sensitive logs or datasets out of public Git (see `.gitignore` for `private/` and `raw-sources/`).

## 4. Presentations, Weekly Progress Decks & Demos

### A. Weekly Progress Presentation (5–7 Slides)
1. **Goal & Current Question** (1 slide) — Remind listeners of the active problem/hypothesis.
2. **What Was Done This Week** (1–2 slides) — Concrete implementation, data, or reading progress.
3. **Results & Evidence** (1–2 slides) — Clean charts/tables comparing against baseline (include failed/surprising runs!).
4. **Diagnosis / Blockers** (1 slide) — What failed or remains unclear; specific feedback needed.
5. **Next Week's Plan** (1 slide) — 2–4 verifiable deliverables with target metrics.

### B. Technical Talk / Project Demo Checklist
- Lead with **problem → gap → key idea → evidence → limits** (never open with 5 minutes of boilerplate definitions).
- Keep slides visual and uncluttered (one takeaway per slide, large readable labels, exact units/axes).
- For **demo videos / project demos**: state the task, show a real end-to-end run (not cherry-picked hidden cuts), clearly disclose limitations/failure cases, and verify zero secrets/PII appear on screen.

## 5. Essential Weekly Research Habits
- Read and analyze papers consistently (track notes in your evidence matrix, not scattered bookmarks).
- Maintain a research notebook covering ideas, observations, successes, and failures.
- Share ideas early for feedback and present progress regularly (e.g., weekly).
- Test hypotheses experimentally instead of relying on assumptions; document every config.
- Prioritize originality, reproducibility, and rigorous reasoning over rushing drafts.

## 6. Recommended Researchers & Reading Links

Links verified via web search on `2026-12-30`. Content summaries are intentionally omitted because those external pages were not read in full during this session.

| Researcher | Verified Resource / Status |
| :--- | :--- |
| **Richard Hamming** | *You and Your Research* (1986 Bellcore transcript, UVA CS): https://www.cs.virginia.edu/~robins/YouAndYourResearch.html |
| **Bill Freeman** (MIT CSAIL) | *How to Do Research* PDF: http://people.csail.mit.edu/billf/publications/How_To_Do_Research.pdf \| Slides: http://people.csail.mit.edu/billf/talks/10minFreeman2013.pdf |
| **John Schulman** | *An Opinionated Guide to ML Research*: http://joschu.net/blog/opinionated-guide-ml-research.html |
| **Michael Nielsen** | *Principles of Effective Research*: http://michaelnielsen.org/blog/principles-of-effective-research/ |
| **Zhihua Zhou** (Nanjing Univ.) | Official homepage: https://cs.nju.edu.cn/zhouzh/ \| LAMDA: http://www.lamda.nju.edu.cn/ *(no standalone research-advice URL verified)* |
| **Wu-Jun Li** (Nanjing Univ.) | Official homepage: https://cs.nju.edu.cn/lwj/index.htm *(direct URL for "Developing Undergraduate Research Abilities" not verified)* |
| **Zhilin Yang** | Official homepage: https://kimiyoung.github.io/ \| Community-hosted PDF mirror: https://pengsida.net/files/Zhilin_Yang_How_to_do_research.pdf |
| **Xiangyang Shen** | Community-hosted note mirror: https://pengsida.net/files/Xiangyang_Shen_How_to_do_research.png *(not an official personal homepage)* |
| **Xintao Wang** | Official homepage: https://xinntao.github.io/ \| GitHub: https://github.com/xinntao *(no standalone research-advice URL verified)* |

## 7. Researcher Readiness Progression (3 Stages, Discipline-General)

Use this quick check when advising a beginner on what kind of project to take on first (adapted from user-provided *How to Get Started with Research* notes):

| Stage | Primary Focus | Recommended First Output |
| :--- | :--- | :--- |
| **Stage 1: Foundations** | Broad conceptual grasp + small hands-on implementations, clean GitHub exercises, reading documentation & debugging independently | Reproducible coursework/mini-implementations (not an original research paper yet) |
| **Stage 2: Specialisation & Participation** | Pick one direction with a mentor, read domain papers deeply, learn lab/compute/tracking tools, **reproduce published baselines**, join research discussions | Baseline reproduction report, structured literature survey, or bounded task on an existing project |
| **Stage 3: Independent Research** | Frame an original gap/RQ, design & run controlled experiments, handle ambiguity and failed runs, write/revise & present | Complete evidence-grounded manuscript (publication is a possible outcome of rigorous work, not the sole metric) |

*Key guardrail: do not jump straight to Stage 3 claims before validating core fundamentals and baseline reproduction—unlike coursework, real research has no fixed syllabus, guaranteed results, or predictable timeline.*
