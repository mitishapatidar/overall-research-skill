# Systematic Reviews, Meta-Analyses, Scoping Reviews & Literature Surveys

Last verified against official sources: `2026-12-30`.

Use this guide whenever a paper synthesizes existing research—and match the reporting structure to the **actual review type**. Never label a narrative or ad-hoc literature review as a "systematic review" unless a reproducible search, screening, extraction, and bias-appraisal protocol was actually run.

## 1. Pick the Review Type & Standard

| Review Type | Defining Characteristic | Official Standard / Registry | Official URL / DOI |
| :--- | :--- | :--- | :--- |
| **Systematic review** | Pre-specified question, exhaustive multi-source search, explicit eligibility & screening, risk-of-bias appraisal | **PRISMA 2020** (27 items + flow diagram) | [prisma-statement.org](https://www.prisma-statement.org) / [doi:10.1136/bmj.n71](https://doi.org/10.1136/bmj.n71) |
| **Meta-analysis** | Systematic review **plus** quantitative statistical pooling of study effect estimates | **PRISMA 2020** (emphasizing Items 12, 13d–13f, 14, 20–21) | [prisma-statement.org](https://www.prisma-statement.org) |
| **Scoping review** | Maps breadth, concepts, methods, and evidence gaps rather than pooling one effect | **PRISMA-ScR** (Tricco et al., 2018; 22 items: 20 essential + 2 optional) | [doi:10.7326/M18-0850](https://doi.org/10.7326/M18-0850) |
| **Review protocol** | Planned systematic review published *before* execution | **PRISMA-P** (Moher et al., 2015; 17 items) + optional **PROSPERO** registration | [doi:10.1186/2046-4053-4-1](https://doi.org/10.1186/2046-4053-4-1) / [PROSPERO](https://www.crd.york.ac.uk/PROSPERO/) |
| **Narrative / CS literature survey** | Thematic synthesis, taxonomy, timeline, or comparison of methods without formal RCT-style meta-analysis | No single mandatory checklist; still document search scope, dates, databases, inclusion boundaries, taxonomy axes, and open problems transparently | Target venue guide |

*License note: PRISMA 2020 (*BMJ* 2021;372:n71) is CC BY 4.0. Verify license terms on publisher pages before any verbatim reuse of PRISMA-ScR or PRISMA-P tables (this file uses original summaries + links only).*

---

## 2. PRISMA 2020 Checklist Map (27 Items, 7 Sections)

*Attribution: Original concise summary based on Page et al., The PRISMA 2020 statement, BMJ 2021;372:n71 ([doi:10.1136/bmj.n71](https://doi.org/10.1136/bmj.n71)), CC BY 4.0. For exact item wording and the separate Abstracts checklist, consult [prisma-statement.org](https://www.prisma-statement.org).*

### Title, Abstract & Introduction
1. **Title** — Clearly identify the report as a systematic review.
2. **Abstract** — Structured summary following the official *PRISMA 2020 for Abstracts* checklist.
3. **Rationale** — Why the review is needed in the context of prior reviews/knowledge.
4. **Objectives** — Explicit review question(s) or objective(s) (e.g., structured with population, intervention/exposure, comparator, outcome when applicable).

### Methods
5. **Eligibility criteria** — Inclusion/exclusion rules and how studies were grouped for each synthesis.
6. **Information sources** — Every database, register, website, organization, or reference list searched, with the **date last searched** for each.
7. **Search strategy** — Full reproducible query strings for **all** sources, including filters and limits.
8. **Selection process** — How records/full texts were screened, reviewer count, independence, and any automation tools used.
9. **Data collection process** — How data was extracted, reviewer count/independence, author-contact steps, and any automation tools used.
10. **Data items** — **(10a)** All outcomes sought (and rules if multiple compatible results existed); **(10b)** other variables (e.g., participant/study traits, funding) and assumptions about missing/unclear data.
11. **Risk of bias assessment** — Tool(s) used (e.g., Cochrane **RoB 2** for randomized trials or **ROBINS-I** for non-randomized studies via [riskofbias.info](https://www.riskofbias.info/)), reviewer count/independence, and automation tools.
12. **Effect measures** — Effect metric(s) per outcome (e.g., risk ratio, odds ratio, mean difference).
13. **Synthesis methods** — **(13a)** eligibility per synthesis; **(13b)** data preparation/conversions/missing summary stats; **(13c)** tabulation or visual displays; **(13d)** synthesis method & rationale (for meta-analysis: model, heterogeneity measure, software); **(13e)** heterogeneity exploration (e.g., subgroup, meta-regression); **(13f)** sensitivity analyses.
14. **Reporting bias assessment** — Methods to assess bias from missing results across studies (e.g., publication/selective-reporting bias).
15. **Certainty assessment** — Methods used to evaluate certainty/confidence in the evidence body per outcome.

### Results
16. **Study selection** — **(16a)** Numbers from identification through final inclusion (ideally with the PRISMA 2020 flow diagram); **(16b)** cite near-miss excluded full-text reports with specific exclusion reasons.
17. **Study characteristics** — Cite each included study and present structured characteristics (table).
18. **Risk of bias in studies** — Report bias appraisal results for each included study.
19. **Results of individual studies** — Present per-study outcome results (point + interval estimates where available).
20. **Results of syntheses** — Present synthesis outcomes (e.g., pooled estimates, intervals, heterogeneity, subgroup/sensitivity results).
21. **Reporting biases** — Report missing-results bias assessments for each synthesis.
22. **Certainty of evidence** — Report certainty/confidence judgments per outcome.

### Discussion & Other Information
23. **Discussion / Interpretation** — **(23a)** general interpretation vs. other evidence; **(23b)** limitations of the **included evidence**; **(23c)** limitations of the **review process**; **(23d)** implications for practice, policy, and future research.
24. **Registration & protocol** — **(24a)** registry name and ID (e.g., [PROSPERO](https://www.crd.york.ac.uk/PROSPERO/)), or explicitly state "not registered"; **(24b)** where protocol can be accessed, or state none prepared; **(24c)** protocol amendments with reasons.
25. **Support** — Financial/non-financial support and funder/sponsor role.
26. **Competing interests** — Authors' conflicts of interest.
27. **Data, code & materials availability** — Public locations (or access restrictions) for extraction forms, extracted data, analysis datasets, code, and other materials.

---

## 3. PRISMA 2020 Flow Diagram Accounting (4 Stages)

Track counts strictly from real screening logs—**never estimate or backfill missing numbers** (use `[INSERT COUNT]` and flag arithmetic mismatches):

1. **Identification** — Records identified per database/register (and separately from other methods such as citation searching/websites, if using the extended template); minus duplicates removed, automation-ineligible records, and other pre-screening removals.
2. **Screening** — Records screened (title/abstract) → minus records excluded.
3. **Eligibility** — Reports sought for retrieval → minus reports not retrieved → reports assessed for eligibility → minus reports excluded **with per-reason counts** (e.g., wrong population, wrong design, duplicate data).
4. **Included** — Total **unique studies** included (and total **reports** if multiple papers describe one study).

Check arithmetic before finalizing: every box subtraction must equal the next stage's input count. Official editable templates and generator links live at [prisma-statement.org/prisma-2020-flow-diagram](https://www.prisma-statement.org/prisma-2020-flow-diagram).

---

## 4. Narrative Reviews & CS / Engineering Surveys (Non-PRISMA)

When a formal systematic review is not intended (e.g., an IEEE/ACM survey or domain overview), still keep synthesis defensible and non-fabricated:

- **Scope & search transparency**: State databases searched (e.g., arXiv, IEEE Xplore, ACM DL, PubMed, Scopus), cutoff date, inclusion/exclusion focus, and note clearly that it is a *survey/narrative review* rather than a PRISMA systematic review.
- **Explicit taxonomy**: Organize prior work along clear comparison axes (problem setting, assumptions, method class, datasets/benchmarks, evaluation metrics, compute/cost, limitations)—not a random paper-by-paper summary list.
- **Evidence comparison table**: Verify every cell against the actual cited paper; mark unreported metrics as `N/R` or `[VERIFY]`, never infer missing benchmark scores.
- **Critical synthesis & open problems**: Identify conflicting findings, dataset/benchmark gaps, methodological flaws, and concrete open research questions instead of generic "more research is needed" lines.

---

## 5. Pre-Draft Guardrails (Reviews & Surveys)
- Keep **exact search strings + search date** recorded verbatim from actual runs—do not reconstruct queries from memory.
- Distinguish **unique studies** vs. **reports/papers** when the same cohort/dataset appears multiple times.
- Never invent pooled effect sizes, `I²`, funnel-plot conclusions, certainty ratings, or excluded-study counts.
- Disclose any AI tool used in screening, extraction, or synthesis (see [ethics-authorship-ai.md](./ethics-authorship-ai.md) and PRISMA 2020 Items 8, 9, and 11).
