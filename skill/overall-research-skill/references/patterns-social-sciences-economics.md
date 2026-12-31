# Observed Patterns: Social Sciences, Economics, Education & Policy (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of open-access papers across nine distinct journals (all DOI/PMC `2024`; Crossref lists `s05` as `2025`): natural experiment + causal forest (`s01`, *Nature Human Behaviour*), pre-registered field RCT (`s02`, *Royal Society Open Science*), quasi-experimental panel DiD (`s03`, *PLOS ONE*), 2SLS household-survey analysis (`s04`, *Health Economics Review*), K-12 SNA mini-review (`s05`, *Frontiers in Psychology*), multi-university critical-quantitative observational study (`s06`, *Int J STEM Education*), within-course flipped-classroom comparison (`s07`, *Smart Learning Environments*), pre-registered VR vs 2D field experiment (`s08`, *Scientific Reports*), mixed-methods informal-STEM evaluation (`s09`, *Humanities & Social Sciences Communications*), and Arksey & O'Malley scoping review (`s10`, *Health Economics Review*). They are **not universal rules or a mandatory template**. Follow your target venue's author guide and domain standards (e.g., APA 7 `JARS-Quant`/`JARS-Mixed`, CONSORT 2025, STROBE, PRISMA-ScR, AEA/OSF norms). Full per-paper extraction, verification logs, and QA defects are stored at `docs/paper-analysis/social-sciences-economics.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`)
- `s01` — Egami et al. (*Nature Human Behaviour*, 2024, CC BY 4.0): [doi:10.1038/s41562-024-01948-y](https://doi.org/10.1038/s41562-024-01948-y)
- `s02` — Arceneaux et al. (*Royal Society Open Science*, 2024, CC BY 4.0): [doi:10.1098/rsos.240280](https://doi.org/10.1098/rsos.240280)
- `s03` — Zhou, Yuan & Geng (*PLOS ONE*, 2024, CC BY 4.0): [doi:10.1371/journal.pone.0307722](https://doi.org/10.1371/journal.pone.0307722)
- `s04` — Sanoussi, Dossou & Couchoro (*Health Economics Review*, 2024, CC BY-NC-ND 4.0): [doi:10.1186/s13561-024-00578-4](https://doi.org/10.1186/s13561-024-00578-4)
- `s05` — Black, Warstadt & Mamas (*Frontiers in Psychology*, 2024 / Crossref 2025, CC BY 4.0): [doi:10.3389/fpsyg.2024.1444570](https://doi.org/10.3389/fpsyg.2024.1444570)
- `s06` — Castle et al. (*Int J STEM Education*, 2024, CC BY 4.0): [doi:10.1186/s40594-024-00474-7](https://doi.org/10.1186/s40594-024-00474-7)
- `s07` — Harris, Schroder & Berks (*Smart Learning Environments*, 2024, CC BY 4.0): [doi:10.1186/s40561-024-00356-z](https://doi.org/10.1186/s40561-024-00356-z)
- `s08` — Banerjee & Ferreira (*Scientific Reports*, 2024, CC BY-NC-ND 4.0): [doi:10.1038/s41598-024-78970-7](https://doi.org/10.1038/s41598-024-78970-7)
- `s09` — Ludwig et al. (*HSSC*, 2024, CC BY 4.0): [doi:10.1057/s41599-024-02797-w](https://doi.org/10.1057/s41599-024-02797-w)
- `s10` — Hajizadeh et al. (*Health Economics Review*, 2024, CC BY-NC-ND 4.0): [doi:10.1186/s13561-024-00587-3](https://doi.org/10.1186/s13561-024-00587-3)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Funding / financial-support disclosure (`10/10` total; `7/10` dedicated headings)**
   - Dedicated `Funding` / `Funding Statement` headings: `s02`, `s03`, `s04`, `s05`, `s06`, `s07`, `s10`; inside `Acknowledgements` (plus front metadata on `s01`): `s01`, `s08`, `s09`.
   - QA warning observed in this sample: `s02` contradicts itself between `Acknowledgements` (thanks funder) and `Funding` ("no funding"); `s10` swaps its ethics ID into `Funding` without naming the funder. Cross-check both sections before submission.

2. **Data Availability / Data Accessibility section (`9/10`; active public link only `1/10`)**
   - Present in `s01`, `s02`, `s03`, `s04`, `s06`, `s07`, `s08`, `s09`, `s10` (`s05` omits it).
   - **Substantive gap:** only `s02` links directly to an open OSF dataset + R Markdown replication package; `s01` and `s06` document restricted third-party/IRB data with controlled access; `s08` uses future-tense promises without URLs; `s04` and `s10` print boilerplate claiming no datasets were generated/analyzed despite analyzing secondary survey data or 53 included studies.

3. **Competing-interests / conflict-of-interest declaration (`8/10`)**
   - All eight (`s01`, `s02`, `s04`, `s05`, `s06`, `s07`, `s08`, `s10`) declare no competing interests. (`s03` and `s09` omitted this block from extracted body/back XML.)

4. **Explicit limitations, validity threats, or scope caveats (`8/10`; `3/10` dedicated headings)**
   - Dedicated `Limitations` subsection: `s05`, `s06`, `s10`.
   - Embedded inside Discussion/Methods/subheadings: `s01` (conditional unconfoundedness, self-report, non-testable exclusion restriction), `s02` (blunt deactivation design, social-network limits), `s07` (voluntary survey response bias, single semester), `s08` (VR novelty, non-ideal follow-up counterfactual, demand effects), `s09` (retrospective design, small cohorts). (`s03` and `s04` omit limitations entirely.)

5. **Inferential quantitative tests (`8/10`), with a visible effect-size / CI reporting gap**
   - Quantitative estimation/hypothesis tests appear in `s01`, `s02`, `s03`, `s04`, `s06`, `s07`, `s08`, `s09`.
   - Only `s01` (standardized effects, 95% CIs, exact `P`-values) and `s02` (`d`, `p`, FDR `Q`, Bayes factors) consistently report effect sizes plus uncertainty in main prose; several others omit CIs, raw dispersion, or prose coefficients (`s03`, `s04`, `s06`, `s07`, `s09`).

6. **Author contributions statement (`7/10`)**
   - Present in `s01`, `s02`, `s04`, `s05`, `s06`, `s07`, `s10` (`s02` and `s05` use CRediT-style roles). Absent from extracted XML in `s03`, `s08`, `s09`.

7. **Ethics, IRB, or informed-consent declaration (`7/10` mentions; `5/10` substantive details)**
   - Substantive board approval, exemption, or consent protocol: `s01`, `s02`, `s06`, `s07` (admin-collected consent withheld until after grading), `s08`.
   - Boilerplate `Not applicable.`: `s04` (secondary survey) and `s10` (misplaced REC approval ID sits inside `Funding`!). Notably absent from extracted XML in `s09` (high-school minors survey/interviews).

8. **Explicit causal-identification or randomized-experimental design (`5/10`)**
   - `s01` (lottery natural experiment + OLS/PSM/2SLS/IV causal forest), `s02` (pre-registered field RCT), `s03` (quasi-natural DiD), `s04` (2SLS household IV), `s08` (pre-registered mall field experiment). Note `s07` uses a non-randomized within-course comparison without a baseline pre-test—do not treat pre-post/historical comparisons as causal identification.

9. **Robustness, sensitivity, placebo, balance, or attrition checks (`5/10`)**
   - Observed in `s01` (balance/common-support/imputation/short-period checks), `s02` (differential-attrition check + Bayes factors for nulls), `s03` (parallel trend, 500-draw placebo, PSM-DID, variable swap, endogeneity check), `s06` (duplicate-enrollment check), `s08` (balance table, White robust SEs, Young randomized-`t`).

10. **Theoretical/conceptual framework or literature review preceding Methods (`5/10`)**
    - Observed in `s03` (hypotheses subsection in Methods), `s04` (framework in Background), `s06` (Background + Theoretical perspectives + RQs), `s08` (`Literature review` replacing `Introduction`), `s09` (embedded lit review inside Theoretical framework).

11. **Multiple section layouts — no single rigid template (`10/10`)**
    - Standard `Intro/Background → Methods/Research design → Results → Discussion [→ Conclusion]`: `s02`, `s04`, `s06`, `s07`, `s08`, `s09` (`6/10`).
    - Merged `Results and discussion`: `s03` (`1/10`).
    - `Results-before-Methods`: `s01` (*Nature Human Behaviour*, `1/10`).
    - Review layouts (mini-review `s05` integrating thematic synthesis inside Methods; 6-step Arksey & O'Malley scoping review `s10`): `2/10`.

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Match your **layout and standard to the study design** (e.g., field RCT vs natural experiment/DiD/IV vs observational equity study vs mixed-methods evaluation vs scoping review) rather than forcing a single template.
- For **causal/econometric claims**, state identification assumptions explicitly (e.g., exclusion restriction, parallel trends, conditional unconfoundedness), run falsification/balance/attrition/placebo checks, and check mathematical bounds (e.g., probabilities must stay within `[0, 1]`, unlike `s04`'s `2.926` / `3.27` prose outputs).
- Pair **effect sizes with SEs/CIs** (and Bayes factors or equivalence tests when interpreting nulls) in prose as well as tables; verify every Abstract headline matches Results numbers and direction of sign (cf. `s02` sign drops, `s07` Abstract-vs-Results gaps and omitted Exam 1 dip).
- **Replace boilerplate declarations with facts:** never ship "no datasets were generated" when analyzing secondary surveys or included review studies (`s04`, `s10`), never leave future-tense repository promises without live URLs (`s08`), verify `Acknowledgements` agrees with `Funding` (`s02`), and keep ethics IDs inside `Ethics approval` (`s10`).
- **Pre-submission QA:** `9/10` papers in this small sample (`s02`–`s10`) exhibited defects—including a copy-pasted regression conclusion (`s03`), out-of-bounds probability prose (`s04`), equation typos (`s03`), swapped Funding/Ethics boilerplate (`s10`), out-of-order figures/tables (`s07`, `s09`), and mismatched review date windows (`s05`). Audit prose, tables, captions, and declarations side by side before submitting.
