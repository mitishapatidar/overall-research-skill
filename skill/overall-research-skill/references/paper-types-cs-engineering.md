# CS, Engineering & ML Conference Papers

Last verified against official sources: `2026-12-30`.

> **Copyright rule:** IEEE policies, ACM policies, and the NeurIPS checklist are linked and summarized in original wording only—consult the official venue Call for Papers (CFP) and templates before submission. `TRIPOD+AI` (*BMJ* 2024) is open access CC BY (original summary + DOI link below).

## 1. Pick the Venue / Study Standard

| Paper / Study Type | Standard / Template | Official Source |
| :--- | :--- | :--- |
| IEEE journal, transaction, letter, or conference | **IEEE Author Center** (`IEEEtran` / IEEE Word template) | [ieee.org/author-center](https://www.ieee.org/author-center/index.html) |
| ACM conference proceedings / SIG / journal | **ACM `acmart`** (`sigconf`, add `manuscript` for review) + TAPS | [ACM Authorship Policy](https://www.acm.org/publications/policies/policy-on-authorship) / [Rights Policy](https://www.acm.org/publications/policies/publication-rights-policy) |
| Machine learning conference submission | **NeurIPS Paper Checklist** (transparency, reproducibility, limitations, assets, LLM use) | [neurips.cc](https://neurips.cc/) |
| Clinical / applied AI/ML prediction model | **TRIPOD+AI** (Collins et al., *BMJ* 2024; 27 main items) | [doi:10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378) |

---

## 2. IEEE Structure & Requirements (Original Summary)

- **Layout**: Standard double-column, single-spaced format via official IEEE LaTeX (`IEEEtran`) or MS Word templates from the IEEE Author Center (confirm conference vs. transactions template in the CFP).
- **Typical section order**:
  1. Title (concise, descriptive)
  2. Authors, affiliations, email addresses (and ORCID IDs where required)
  3. Abstract (typically 150–250 words; verify venue limit)
  4. Index Terms (IEEE taxonomy keywords)
  5. Introduction (problem, brief related work, explicit contributions)
  6. Core body (numbered sections: related work/background, method/system architecture, experimental setup, evaluation/results)
  7. Discussion / Conclusion (findings, limitations, future work)
  8. Acknowledgment (funding, non-author help, **AI-generated content disclosure** per PSPB Manual §8.2.1.B.10 — see [ethics-authorship-ai.md](./ethics-authorship-ai.md))
  9. References (sequential numbered `[1]`, `[2]–[4]` in **order of first appearance**, not alphabetical)
  10. Appendices / Author Biographies (journal formats when requested)

---

## 3. ACM (`acmart`) Structure & Key Rules (Original Summary)

- **Template class**: Use the official `acmart` package from CTAN (LPPL 1.3+) or ACM's Word/TAPS template. **Never manually override locked margins, fonts, or column spacing** (required for accessibility/ADA compliance and automated TAPS rendering).
  - Conference proceedings: `\documentclass[sigconf]{acmart}`
  - Single-column peer-review mode: `\documentclass[sigconf,manuscript]{acmart}` (check target SIG CFP for exact options, e.g., `anonymous,review` for double-blind venues)
- **CCS Concepts**: Required for ACM papers longer than two pages—generate both the `ccsXML` block and `\ccsdesc[...]{...}` macros using the official ACM Digital Library CCS Generator (place before `\maketitle`).
- **Bibliography**: `\bibliographystyle{ACM-Reference-Format}` with a `.bib` file containing complete fields (especially DOIs/URLs).
- **AI disclosure**: Research-process AI use (design, data, code, simulations, analysis, figures) goes in **Methods**; see [ethics-authorship-ai.md](./ethics-authorship-ai.md) for current copyediting rules.

---

## 4. Machine Learning Reproducibility Checklist (NeurIPS-Style Summary)

Official checklists (e.g., [neurips.cc](https://neurips.cc/)) are typically placed after References/appendices, excluded from the main page limit, and answered **`Yes` / `No` / `N/A`** with brief honest justifications (never fake a `Yes`—transparent `No` with a valid constraint is preferred over hidden flaws). Verify every block:

1. **Core claims & ethics (all papers)**: Abstract/Intro claims match actual evidence scope; dedicated **Limitations** section; negative societal impacts (where applicable); ethics-guideline conformance.
2. **Theory (if included)**: Complete set of assumptions and complete proofs (often in appendix).
3. **Experiments (if run)**: Code, data, and reproduction instructions (or honest justification if restricted); training details (splits, hyperparameters, selection process); **error bars / variance across multiple random seeds**; total **compute & hardware type** used.
4. **Existing or new assets (code, data, models)**: Cite creators; state **licenses/terms of use**; attach/link new assets; consent and PII/offensive-content review where applicable.
5. **Human subjects / crowdsourcing (if applicable)**: Full participant instructions/screenshots; participant risks and IRB approvals; estimated hourly wage and total compensation.
6. **LLM usage declaration**: Describe LLM use when it is an important, original, or non-standard part of the core method (confirm venue-specific policy for editing-only use).

---

## 5. AI/ML Prediction Models — `TRIPOD+AI` (27 Main Items)

*Original concise summary based on Collins et al., BMJ 2024 ([doi:10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)), CC BY.*

Applies to developing (`D`), evaluating/validating (`E`), or both (`D;E`) for regression and AI/ML clinical prediction models (52 sub-items in the full official checklist):

- **Title & Abstract (1–2)**: Identify prediction-model development/evaluation, target population, and outcome; structured abstract.
- **Introduction (3–4)**: Healthcare context, existing models, intended care-pathway use/users, known sociodemographic health inequalities, and objectives.
- **Methods (5–19)**: Separate dev/eval data sources & dates; settings, eligibility, treatments; data preprocessing/feature engineering & parity across groups; outcome & predictor definitions + blinding; sample size; missing-data handling; predictor transforms, ML algorithms/tuning/CV, overfitting checks, external/temporal validation, discrimination + calibration + subgroup metrics, updating; **open science** (protocol, code, data sharing); patient/public involvement.
- **Results (20–24)**: Participant flow + baseline table across sociodemographic groups; training/tuning details; full model specification (equations, code, or software object for verification); performance with **confidence intervals** (and subgroup/site heterogeneity); updating results.
- **Discussion (25–27)**: Interpretation including **fairness/equity**; limitations (non-representativeness, leakage/overfitting, missing data, confounding); real-world **usability** (handling poor/missing inputs, user expertise, next steps for clinical/regulatory translation).

---

## 6. CS / Engineering Anti-Fabrication Guardrails
- **Never invent** benchmark metrics, SOTA numbers, ablation deltas, latencies, FLOPs, GPU hours, seed counts, or `±` standard deviations—use `[INSERT METRIC]`, `[INSERT STD]`, `[INSERT HARDWARE]`.
- State **exact comparison conditions** (same dataset split, preprocessing, prompt/hyperparameter budget) before claiming one method beats another.
- If a venue is **double-blind**, scan text, acknowledgments, repository links, PDF metadata, and self-citations for identity leaks before handoff.
