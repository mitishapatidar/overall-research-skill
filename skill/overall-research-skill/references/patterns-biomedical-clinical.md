# Observed Patterns: Biomedical & Clinical Research (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of open-access biomedical and clinical papers spanning a Phase 2/3 drug RCT (`b01`), digital personalized-nutrition RCT (`b02`), pragmatic service-delivery RCT (`b03`), nationwide pharmacoepidemiology cohort (`b04`), prospective clinical-ML prediction cohort (`b05`), nested case-control (`b06`), living systematic review & meta-analysis (`b07`), living SR & critical appraisal of prediction models (`b08`), diagnostic accuracy study (`b09`), and an RCT protocol (`b10`). They are **not universal rules or a mandatory template**. Always follow the current official EQUATOR guideline for your study design (e.g., CONSORT 2025, STROBE, PRISMA 2020, STARD, TRIPOD+AI, SPIRIT) and your target journal's instructions. Full per-paper extraction, verification logs, XML caveats, and observed editorial defects are stored at `docs/paper-analysis/biomedical-clinical.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`)
- `b01` — Yotsuyanagi et al. (*JAMA Network Open*, 2024, CC-BY-NC-ND): [doi:10.1001/jamanetworkopen.2023.54991](https://doi.org/10.1001/jamanetworkopen.2023.54991)
- `b02` — Bermingham et al. (*Nature Medicine*, 2024, CC BY 4.0): [doi:10.1038/s41591-024-02951-6](https://doi.org/10.1038/s41591-024-02951-6)
- `b03` — Rosen et al. (*PLOS Medicine*, 2016, CC BY 4.0): [doi:10.1371/journal.pmed.1002015](https://doi.org/10.1371/journal.pmed.1002015)
- `b04` — Pasternak et al. (*The BMJ*, 2024, CC BY 4.0): [doi:10.1136/bmj-2023-078225](https://doi.org/10.1136/bmj-2023-078225)
- `b05` — Hu et al. (*eClinicalMedicine*, 2024, CC BY-NC-ND 4.0): [doi:10.1016/j.eclinm.2023.102409](https://doi.org/10.1016/j.eclinm.2023.102409)
- `b06` — Bellis et al. (*BMC Medicine*, 2013, CC BY 2.0): [doi:10.1186/1741-7015-11-238](https://doi.org/10.1186/1741-7015-11-238)
- `b07` — Buitrago-Garcia et al. (*PLOS Medicine*, 2020, CC BY 4.0): [doi:10.1371/journal.pmed.1003346](https://doi.org/10.1371/journal.pmed.1003346)
- `b08` — Wynants et al. (*The BMJ*, 2020, CC BY 4.0): [doi:10.1136/bmj.m1328](https://doi.org/10.1136/bmj.m1328)
- `b09` — Manasyan et al. (*BMJ Open*, 2023, CC BY-NC 4.0): [doi:10.1136/bmjopen-2022-065076](https://doi.org/10.1136/bmjopen-2022-065076)
- `b10` — Femminella et al. (*Trials*, 2019, CC BY 4.0): [doi:10.1186/s13063-019-3259-x](https://doi.org/10.1186/s13063-019-3259-x)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Structured abstract matched to journal format (`10/10`)**
   - Observed in: all 10 papers (e.g., Key Points in `b01`, Objective/Design/Setting/Participants/Main outcome measures/Results/Conclusions in `b04`, Background/Methods and Findings/Conclusions in `b03`/`b07`, Research in context + Summary in `b05`).

2. **Explicit study limitations / generalizability caveats (`9/10` empirical & review papers)**
   - Dedicated subsection (`Limitations`, `Strengths and limitations`, or `Strengths and weaknesses`): `b01`, `b04`, `b07`, `b08` (`4/10`).
   - Limitations paragraphs inside `Discussion`: `b02`, `b03`, `b05`, `b06`, `b09` (`5/10`). Only the trial protocol (`b10`) omits a limitations section.
   - Common targets: single-region/ethnic skew, short follow-up vs disease latency, unmeasured confounders, non-representative sampling, missing baseline data, and timing/leakage biases.

3. **Participant, cohort, or record-screening flow diagram (`8/10`)**
   - Observed in: `b01`, `b02`, `b03`, `b04`, `b05`, `b07` (supplement), `b08`, `b10` (planned CONSORT diagram). (`b09` puts site distribution in a supplement; `b06` reports counts in prose.)

4. **Ethics / IRB approval or explicit exemption statement (`8/10`) + informed consent (`6/10`)**
   - Ethics/IRB/REC reference numbers or exemption rationale: `b01`, `b02`, `b03`, `b05`, `b06` (anonymized-data waiver), `b07` (not required for SR), `b09` (8 IRB IDs), `b10` (REC/HRA/MHRA/ARSAC).
   - Consent reported: `b01`, `b02`, `b03`, `b05`, `b09`, `b10` (`6/10`).

5. **Pre-registration, trial registry ID, or public OSF protocol (`7/10`)**
   - Observed in: `b01` (`jRCT`), `b02` (`NCT`), `b03` (`NCT` + SA registry), `b07` (`OSF`), `b08` (`OSF`), `b09` (parent trial `NCT`), `b10` (`NCT` + `EudraCT`). Note that protocol amendments (`b01`) and registration-to-publication gaps (`b09`, `b10`) are useful transparency checks.

6. **Effect sizes with 95% confidence/credibility intervals (`6/10` empirical + `1/10` pre-specified SAP)**
   - Reported on headline outcomes: `b01`, `b02`, `b03`, `b04`, `b06`, `b07` (plus `b07` adds **prediction intervals** for heterogeneity), and pre-specified in `b10`'s SAP (`7/10` total).
   - *Observed gap:* `b05` (clinical ML) and `b09` (diagnostic accuracy) omit 95% CIs on headline AUC / sensitivity / specificity estimates; `b08` summarizes unpooled model ranges.

7. **Sensitivity, lag, subgroup, per-protocol, or comparator checks (`7/10`)**
   - Performed: `b02` (per-protocol, adherence tertiles, baseline stratification), `b03` (adjusted, stratified, post-randomization exclusion sensitivity), `b04` (lag 1y/2y, 1st-yr detection check, modified ITT, 3 IPCW as-treated models, competing risk, alternative active comparator), `b05` (5/10-fold & per-site CV, alternate predictor check), `b06` (removing dominant drugs fentanyl/morphine), `b07` (setting strata, preprint exclusion). Pre-specified: `b10` (per-protocol sensitivity).

8. **Explicit EQUATOR reporting or appraisal guideline named in text (`6/10`)**
   - Observed in: `b01` (CONSORT), `b02` (CONSORT + Reporting Summary), `b06` (STROBE), `b07` (PRISMA), `b08` (PRISMA, TRIPOD, CHARMS, PROBAST), `b10` (CONSORT diagram planned).
   - *Observed gap:* `b03` (service RCT), `b05` (clinical ML), `b09` (diagnostic accuracy), and `b10` (protocol body) do not explicitly name CONSORT, TRIPOD, STARD, or SPIRIT in body text—highlighting why checking the EQUATOR guideline at Gate 2 matters.

9. **Data-availability / sharing statement (`6/10` with terms; `1/10` prints `NA.`)**
   - Public repository or OSF archive: `b03` (Dryad after closure), `b07` (Harvard Dataverse DOI + UNF), `b08` (OSF). Upon-request statements: `b02`, `b05`, `b09` (note: `b02` routes requests through the commercial funder). `b10` prints `NA.`.

10. **Role-of-funder statement (`6/10`) and competing-interests disclosure in extracted text (`4/10`)**
    - Funder role stated: `b02` (explicitly notes funder **contributed** to design/collection/analysis/writing), `b03`, `b04`, `b05`, `b06`, `b07` ("no role").
    - Competing interests in extracted body/back text: `b02`, `b05`, `b06`, `b10` (`b01`, `b03`, `b04`, `b07`, `b08`, `b09` may place COI statements in publisher headers outside the extracted XML tags; `b04` back-matter notes were truncated).

11. **Harms, adverse events, or safety monitoring (`5/10`) & blinding/masking (`5/10`)**
    - Harms/safety: `b01` (MedDRA v24.0, TEAEs, SAEs, transient lab shifts), `b02` (CTCAE grades, withdrawals), `b04` (cancer-safety endpoint), `b06` (LCAT causality tool), `b10` (AE/SAE/SUSAR 24 h IDMC plan).
    - Blinding/masking stated explicitly: `b01` (double-blind + emergency unblinding), `b02` (analyst blinded; participants unblinded to CGM), `b03` (open-label/unblinded), `b09` (assessors mutually blinded + masked analysts), `b10` (double-blind + emergency unblinding).

12. **A priori sample-size / power calculation in RCTs (`4/10`) + varied section orders (`10/10`)**
    - Power calculation reported in **all four** RCT/protocol papers (`b01`, `b02`, `b03`, `b10`)—stating expected effect, variance, α (adjusted for dual primaries in `b02`), power, and dropout allowance.
    - **No single rigid layout:** `IMRaD` (`b01`, `b03`, `b04`, `b05`, `b07`, `b08`, `b09`; `7/10`, with `Conclusions` either standalone, inside `Discussion`, or prose-only), *Nature Medicine* Results-before-Methods (`b02`; `1/10`), *BMC Medicine* Background + standalone Conclusion (`b06`; `1/10`), and *Trials* protocol layout with `Trial conduct / oversight / Trial status` (`b10`; `1/10`).

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Pick the **official guideline for your study design** (`CONSORT 2025`, `STROBE`, `PRISMA 2020`, `STARD`, `TRIPOD+AI`, `SPIRIT`) rather than copying whichever layout appears most often above.
- Keep **relative and absolute effect sizes + 95% CIs** consistent and verify that every point estimate actually falls **inside** its printed CI (and matches the same transformation scale!).
- In **clinical ML prediction papers**, verify temporal/prediction-window leakage (e.g., excluding same-day events if predicting future onset, per `b05`'s limitation), report 95% CIs on AUC/calibration (not discrimination alone, per `b08`), and distinguish **temporal single-site** from **geographically independent** external validation.
- **Pre-submission QA:** Seven papers in this small sample shipped concrete numeric, CI, caption, or wording defects (`b01`, `b02`, `b03`, `b05`, `b06`, `b09`, `b10` logged in `docs/paper-analysis/biomedical-clinical.md`)—run `scripts/audit_draft.py` and manually double-check every CI, percentage sum, denominator, and abstract-vs-body figure before submission.
