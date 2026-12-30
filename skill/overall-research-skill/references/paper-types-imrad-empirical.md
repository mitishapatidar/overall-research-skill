# Empirical & IMRaD Papers (Original Research)

Last verified against official sources: `2026-12-30`.

Use this guide for original quantitative/empirical manuscripts—including randomized trials, observational studies, animal (*in vivo*) experiments, and social/behavioral quantitative papers.

## 1. Pick the Reporting Standard by Study Design

| Study Design | Primary Guideline | Core Size / Structure | Official Source |
| :--- | :--- | :--- | :--- |
| General original empirical manuscript (biomedical/life sciences) | **ICMJE IMRaD** (Section IV.A.3) | Title page, Abstract, Intro, Methods, Results, Discussion, References | [icmje.org/recommendations](https://www.icmje.org/recommendations/) |
| Randomized controlled trial (RCT) | **CONSORT 2025** (*BMJ* 2025;389:e081123) | **30 items** across 6 sections + participant flow diagram | [consort-spirit.org](https://www.consort-spirit.org/) / [DOI](https://doi.org/10.1136/bmj-2024-081123) |
| Observational (cohort, case-control, cross-sectional) | **STROBE** (2007) | **22 items** (18 shared + 4 design-specific) | [strobe-statement.org](https://www.strobe-statement.org) |
| Animal / *in vivo* experiment | **ARRIVE 2.0** (*PLoS Biology* 2020) | **21 items** (Essential 10 + Recommended 11–21) | [arriveguidelines.org](https://www.arriveguidelines.org) / [DOI](https://doi.org/10.1371/journal.pbio.3000410) |
| Quantitative social / behavioral science | **APA 7 `JARS-Quant`** | Section-level quantitative reporting standards (original summary below) | [apastyle.apa.org/jars](https://apastyle.apa.org/jars) |

*(Note: If the study develops or validates an AI/ML prediction model, also load `references/paper-types-cs-engineering.md` once ready for **TRIPOD+AI**.)*

---

## 2. Core IMRaD Structure (ICMJE Section IV.A.3 Summary)

- **Abstract** (often structured: Background/Objective, Methods, Results, Conclusions): State purpose, core design/sample, key numeric findings (with effect sizes where available), and bounded conclusion. Do not cite unreferenced sources in the abstract.
- **Introduction**: Brief problem context, literature gap, rationale, and explicit primary/secondary objectives or hypotheses. Do not dump full literature reviews or results here.
- **Methods**: Written for independent replication:
  - *Participants / Data*: Inclusion and exclusion criteria, selection source, key demographics (e.g., age, sex/gender).
  - *Technical details*: Instruments/equipment (manufacturer + location), established-method citations, new-method rationale/limits, drugs/chemicals (generic name, dose, route).
  - *Statistics*: Enough detail for verification—statistical tests, software, units, assumption checks, missing data/dropout handling.
  - *AI in research*: Disclose AI used in data collection, analysis, or figure generation here (see [ethics-authorship-ai.md](./ethics-authorship-ai.md)).
- **Results**: Present findings logically without repeating table values verbatim in prose. Report **both absolute counts and derived percentages/rates**, plus adverse events or unexpected outcomes. Do not interpret yet.
- **Discussion**: Lead with main findings (not copied verbatim), explore plausible explanations, compare against prior literature, address **strengths and limitations** (bias, confounding, sample size, generalizability), and close with evidence-bounded conclusions.

---

## 3. Randomized Controlled Trials — CONSORT 2025 (30 Items)

*Attribution: Summary based on Hopewell et al., CONSORT 2025 statement, BMJ 2025;389:e081123 ([doi:10.1136/bmj-2024-081123](https://doi.org/10.1136/bmj-2024-081123)), CC BY 4.0.*

Replaces the 25-item CONSORT 2010 checklist with **6 sections / 30 items** (including a new **Open Science** block):

1. **Title & Abstract (Items 1a–1b)**: Identify as a randomized trial; structured abstract.
2. **Open Science (Items 2–5b)** — *new section*:
   - **Item 2**: Trial registration (registry name, ID/URL, registration date).
   - **Item 3**: Where the protocol and **Statistical Analysis Plan (SAP)** can be accessed.
   - **Item 4** *(new)*: **Data sharing** — access details for de-identified participant data, data dictionary, code, and materials.
   - **Item 5a**: Funding, non-financial support (e.g., drug supply), and funder role.
   - **Item 5b** *(new)*: Author conflicts of interest.
3. **Introduction (Items 6–7)**: Scientific background/rationale and objectives.
4. **Methods (Items 8–20)**: Highlighted 2025 additions/updates:
   - **Item 8** *(new)*: Patient and Public Involvement (PPI) in design, conduct, or reporting.
   - **Item 10** *(revised)*: Protocol amendments made after start (flagging post-hoc or unprespecified outcomes/analyses).
   - **Item 12b** *(new)*: Eligibility criteria for **sites** and **intervention providers**.
   - **Item 15** *(new)*: How harms/unintended events were defined, captured, and assessed.
   - Plus core RCT mechanics (design, allocation sequence/concealment, randomisation, blinding, sample size, interventions/comparators, outcomes, statistical methods). Check the [official 30-item checklist PDF](https://www.consort-spirit.org/) for every sub-item.
5. **Results (Items 21–28)**: Highlighted 2025 additions/updates:
   - **Items 21b–21c** *(new)*: Exact **analysis populations** and granular **missing-data** handling.
   - **Items 24a–24b** *(new)*: Actual **intervention delivery/fidelity/adherence** and **concomitant care**.
   - **Item 26** *(revised)*: Exact numbers included vs. analyzed per outcome time point; **both absolute and relative effect sizes** for binary outcomes.
   - Plus CONSORT participant flow diagram, baseline table, and harms.
6. **Discussion (Items 29–30)**: Interpretation and limitations (generalizability/applicability folded into Item 30).

---

## 4. Observational Studies — STROBE (22 Items)

*Attribution: Summary based on STROBE 2007 statement ([strobe-statement.org](https://www.strobe-statement.org)), CC BY (*PLoS Medicine*).*

18 items are identical across observational designs (title/abstract, background, objectives, setting, variables, measurement, bias, study size, quantitative variables, general stats, participants, outcome/main results, limitations, interpretation, generalizability, funding). **4 items differ by design:**

| STROBE Item | Cohort Study | Case-Control Study | Cross-Sectional Study |
| :--- | :--- | :--- | :--- |
| **6a (Selection)** | Eligibility, sources, selection, and **follow-up methods** | Eligibility, **case ascertainment, control selection**, and rationale for choice | Eligibility, sources, and selection of participants |
| **6b (Matching)** | Matching criteria + **exposed/unexposed counts** | Matching criteria + **controls per case** | *N/A* |
| **12d (Statistics)** | How **loss to follow-up** was addressed | How **matching** was addressed analytically | How **sampling strategy** (e.g., clustering, stratification, weights) was handled |
| **14c (Descriptive)** | **Follow-up time** (e.g., mean/total person-time) | *N/A* | *N/A* |
| **15 (Outcome Data)** | **Outcome events** or summary measures **over time** | Counts in each **exposure category** (or exposure summaries) | **Outcome events** or prevalence summary at one snapshot |

*(Check the [official STROBE checklists](https://www.strobe-statement.org) for items 1–22 and subgroup/sensitivity sub-items like `12e`.)*

---

## 5. Animal (*In Vivo*) Research — ARRIVE 2.0 (21 Items)

*Attribution: Summary based on Percie du Sert et al., PLoS Biology 2020;18(7):e3000410 ([doi:10.1371/journal.pbio.3000410](https://doi.org/10.1371/journal.pbio.3000410)), CC BY.*

### Essential 10 (Minimum Needed to Judge Reliability)
1. **Study design** — comparison/control groups and exact experimental unit (animal, litter, cage).
2. **Sample size** — exact units per group, total animals, and *a priori* calculation/rationale.
3. **Inclusion & exclusion criteria** — rules (*a priori* or post-hoc), excluded animals/data points with reasons, exact `n` per analysis.
4. **Randomisation** — whether used for group allocation and treatment/measurement order, plus method.
5. **Blinding** — whether group knowledge was concealed during experiment, data collection, and outcome assessment.
6. **Outcome measures** — all outcomes defined; primary outcome named for hypothesis-testing studies.
7. **Statistical methods** — tests/software used and assumption checks.
8. **Experimental animals** — species, strain/substrain, sex, age/stage, weight, provenance, health/immune/genetic status.
9. **Experimental procedures** — what, how, when, where, why (doses, routes, anesthesia, euthanasia).
10. **Results** — descriptive stats with variability (e.g., mean/SD or median/range) and effect sizes with confidence intervals where applicable.

### Recommended Set (Items 11–21)
11. **Abstract** | 12. **Background** (rationale + model relevance) | 13. **Objectives** | 14. **Ethical statement** (permissions, licenses, guidelines) | 15. **Housing & husbandry** | 16. **Animal care & monitoring** (distress mitigation, humane endpoints) | 17. **Interpretation / scientific implications** | 18. **Generalisability / translation** | 19. **Protocol registration** | 20. **Data access** | 21. **Declaration of interests & funding** (including funder role).

---

## 6. Quantitative Social / Behavioral Papers — APA 7 `JARS-Quant` (Original Summary)

Copyrighted standard — **link to [apastyle.apa.org/jars](https://apastyle.apa.org/jars) for official tables** rather than reproducing APA tables. Key requirements to verify when drafting:

- **Method transparency**: Sampling procedure, participant inclusion/exclusion, exact sample-size justification/power analysis, measurement reliability/validity, and data-collection context.
- **Participant flow & missing data**: Document attrition/dropouts across stages and explain how missing values or outliers were handled.
- **Statistical reporting completeness**: Avoid bare "significant / not significant" claims; report exact test statistics, degrees of freedom, **exact *p* values**, **effect sizes**, and **confidence intervals** where applicable (use `[INSERT STAT]` if missing from user data—never fabricate).
- **Cross-cutting context (`JARS-REC`)**: Where variables involve race, ethnicity, or culture, conceptualize and justify their use carefully rather than treating demographic labels as unexplained proxies.

---

## 7. Quick Pre-Draft Guardrails for Any Empirical Paper
- Confirm study design **before** outlining (e.g., observational findings must not use causal trial verbs like "proved" or "caused").
- Flag missing experimental details (`[INSERT N]`, `[INSERT POWER CALC]`, `[INSERT EXACT P-VALUE]`, `[INSERT EFFECT SIZE]`, `[INSERT APPROVAL ID]`).
- Pair every claimed takeaway in the Abstract and Conclusion with a matching Results table/figure and Limitations caveat.
