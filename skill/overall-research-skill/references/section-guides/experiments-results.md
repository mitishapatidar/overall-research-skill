# Section Guide: Experiments, Results & Evidence Presentation

Load this file only when drafting or revising Experiments, Results, Findings, or Tables/Figures. Every sentence here must stay strictly factual and traceable to real logs, analyses, transcripts, or included studies.

## 1. Anchor Evaluation to Research Questions
Before listing tables, map each experiment or analysis directly to one concrete question:
- **Primary effectiveness / main effect**: Does the intervention, model, or method improve on valid baselines/comparators under identical conditions?
- **Component / mechanism attribution**: Which design choice drives the difference (ablations, sensitivity checks, subgroup analyses, or confound checks)?
- **Failure modes, robustness & cost**: Where does the approach degrade, what resources does it consume (time, memory, compute, adverse events, burden), and how sensitive is it to seeds/parameters/missing data?

If an experiment answers none of these, move it to an appendix or cut it.

## 2. Separate Observation From Interpretation
- **In Results / Findings**: Report what was observed—exact numbers, **absolute counts alongside percentages**, variance/dispersion (SD, IQR), **confidence intervals**, exact statistical tests/degrees of freedom/*p*-values, and effect sizes (or anchored qualitative themes + de-identified participant IDs). Use `[INSERT METRIC]` / `[INSERT CI]` when outputs are missing—never guess.
- **In Discussion**: Explain *why* it happened, compare with prior literature, discuss mechanisms, and weigh practical/theoretical importance.
- **Fair comparisons**: Verify identical data splits, preprocessing, budgets, and metrics across compared methods; disclose when a comparator number was copied from a prior paper rather than re-run (`[VERIFY SETUP]`).

## 3. Recommended Rigor Elements (Pick What Fits Your Design)
- **Empirical / quantitative**: Primary + secondary outcomes, attrition/missing-data accounting, pre-specified vs. exploratory/post-hoc labels, harms/unexpected events, assumption checks, sensitivity analyses.
- **ML / CS / engineering**: Multi-seed variance / error bars (or honest note explaining why omitted), ablations isolating one factor at a time, out-of-distribution/failure-case examples, compute/hardware/latency profile.
- **Systematic reviews**: Study-selection flow counts (verify subtraction arithmetic box-by-box!), study-characteristics table, risk-of-bias table, per-study + pooled results, heterogeneity/reporting-bias/certainty assessments.
- **Qualitative**: Clear major and minor themes, negative/deviant cases (not just confirmatory excerpts), verbatim de-identified quotes tagged `[Participant ID]` (never fabricate quotes).

## 4. Tables, Figures & Minimal-Ink Readability Rules
- **Self-contained captions**: A reader skimming only figures/tables should understand *what is shown, on what sample/dataset, what metric direction is better (↑/↓), what error bars represent, and the takeaway*.
- **No blind duplication**: Do not narrate every row of a table in prose; highlight the key pattern, magnitude, exception, and exact table/figure reference (`Table 2`, `Fig. 3`).
- **Visual hygiene**:
  - Remove unnecessary vertical grid lines, heavy borders, 3D effects, and rainbow palettes.
  - Use consistent decimal precision within each column and clear units in headers.
  - Ensure labels remain legible at print size (not tiny screenshot text) and avoid color-only encodings (use markers/line styles/hatching for colorblind and grayscale readability).
  - Never alter, hide, or cherry-pick axes, outliers, or failed runs to exaggerate an effect.

## 5. Quick Results Check
- [ ] Every headline metric in the Abstract/Intro matches an exact Results table/figure.
- [ ] Zero fabricated numbers, error bars, significance stars, or quotes.
- [ ] Variance/uncertainty, sample size `n`, and comparator conditions are explicit.
- [ ] Negative results, anomalies, adverse events, or failure cases are reported honestly.
- [ ] Every table/figure is cited in text and has a self-contained caption.
