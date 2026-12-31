# Observed Patterns: Life Sciences, Genomics, Ecology & Environmental Science (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of 2024 open-access papers across ten distinct journals: experimental stem-cell/CRISPRa (`l01`, *eLife*), evolutionary Consensus View review (`l02`, *PLOS Biology*), computational genomics benchmark (`l03`, *Genome Biology*), national soil-microbiome macroecology (`l04`, *Nature Communications*), citizen-science eDNA conservation (`l05`, *BMC Ecology and Evolution*), ecosystem-services gray-literature text mining (`l06`, *Frontiers in Ecology and Evolution*), landscape-ecology conservation (`l07`, *PeerJ*), molecular-biology DMS platform (`l08`, *Nucleic Acids Research*), genome-assembly data descriptor (`l09`, *Scientific Data*), and community ML-reporting registry (`l10`, *GigaScience*). They are **not universal rules or a mandatory template**. Follow your target venue's author guide and domain standards (e.g., ARRIVE 2.0, MIQE, MINSEQE, DOME, FAIR). Full per-paper extraction, verification logs, and editorial defects are stored at `docs/paper-analysis/life-sciences-bio.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`)
- `l01` — Petazzi et al. (*eLife*, 2024, CC BY 4.0): [doi:10.7554/eLife.94884](https://doi.org/10.7554/eLife.94884)
- `l02` — Richards et al. (*PLOS Biology*, 2024, CC BY 4.0): [doi:10.1371/journal.pbio.3002917](https://doi.org/10.1371/journal.pbio.3002917)
- `l03` — Vinceti et al. (*Genome Biology*, 2024, CC BY 4.0): [doi:10.1186/s13059-024-03336-1](https://doi.org/10.1186/s13059-024-03336-1)
- `l04` — Zhou et al. (*Nature Communications*, 2024, CC BY-NC-ND 4.0): [doi:10.1038/s41467-024-53753-w](https://doi.org/10.1038/s41467-024-53753-w)
- `l05` — Bonicalza et al. (*BMC Ecology and Evolution*, 2024, CC BY 4.0): [doi:10.1186/s12862-024-02338-8](https://doi.org/10.1186/s12862-024-02338-8)
- `l06` — Jackson et al. (*Frontiers in Ecology and Evolution*, 2024, CC BY 4.0): [doi:10.3389/fevo.2024.1260447](https://doi.org/10.3389/fevo.2024.1260447)
- `l07` — Dáttilo et al. (*PeerJ*, 2024, CC BY 4.0): [doi:10.7717/peerj.18386](https://doi.org/10.7717/peerj.18386)
- `l08` — Stadelmann et al. (*Nucleic Acids Research*, 2024, CC BY 4.0): [doi:10.1093/nar/gkae1052](https://doi.org/10.1093/nar/gkae1052)
- `l09` — Jian et al. (*Scientific Data*, 2024, CC BY 4.0): [doi:10.1038/s41597-024-03843-7](https://doi.org/10.1038/s41597-024-03843-7)
- `l10` — Attafi et al. (*GigaScience*, 2024, CC BY 4.0): [doi:10.1093/gigascience/giae094](https://doi.org/10.1093/gigascience/giae094)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Explicit Funding statement (`10/10`)**
   - Grant IDs listed in `8/10` (`l01`, `l02`, `l03`, `l04`, `l05`, `l08`, `l09`, `l10`); explicit "no funding received" in `2/10` (`l06`, `l07`).

2. **Dedicated Data Availability / Data Records section (`9/10`; `4/10` accessioned public repos)**
   - Present in `l01`, `l03`, `l04`, `l05`, `l06`, `l07`, `l08`, `l09` (`Data Records`), and `l10` (`Not applicable.`). Only `l02` (Consensus View review) omits the section.
   - Public accessioned repositories (`4/10`): `l01` (ArrayExpress, Addgene RRIDs, GitHub), `l03` (Zenodo, GitHub, DepMap/Figshare), `l08` (GEO, Zenodo, GitHub), `l09` (SRA, Figshare, GenBank). Supplementary files: `l04`, `l05`, `l07`; upon request: `l06`.

3. **Explicit limitations, uncertainty markers, or proxy caveats (`8/10`)**
   - Observed in: `l01`, `l02` (`*`–`*****` Fig 3 uncertainty marks + phylogenetic saturation), `l04`, `l05`, `l06`, `l07` (dedicated `Methodological limitations` subsection), `l08`, `l10` (supervised-ML scope boundary). (`l03` adds a "no one-size-fits-all" caveat; `l09` is a brief genome descriptor.)

4. **Author contributions (`8/10`) and competing-interests declarations (`8/10` sections; `6/10` populated in extracted XML)**
   - Author contributions present in `l01`, `l03`, `l04`, `l05`, `l07`, `l08`, `l09`, `l10` (`l03` and `l10` use structured CRediT roles).
   - COI sections present in the same 8 papers (`l01` & `l07` body text omitted from XML extract; `l03` and `l08` disclose consulting/equity or patent applications; `l04`, `l05`, `l09`, `l10` declare none).

5. **Pinned software versions, packages, primers, or protocol parameters (`8/10`)**
   - Observed in: `l01`, `l03`, `l04`, `l05`, `l06`, `l07`, `l08` (reagents, plasmids, sequencing kits), `l09` (exact tool versions & CLI parameters).

6. **Explicit QC, controls, orthogonal validation, or independent verification (`7/10` empirical papers)**
   - Observed in: `l01` (non-targeting gRNA, melting curves, cell-density & cell-cycle checks), `l03` (DepMap QC thresholds, 100-seed stability), `l04` (blank bottles, unlabeled natural-abundance controls), `l05` (lab spike test, tap-water negative control, qPCR positive/NTC, 3-step survey pilot + Cronbach's α), `l06` (iterative manual QC by 4 independent readers to `<10%` drift), `l08` (16 benchmark mutants, LOO-CV, external literature datasets, CD folding, mycoplasma qPCR), `l09` (BWA/minimap2 mapping, BUSCO, AED `< 0.5`, antibiotic/microscopy checks).

7. **Inferential statistical tests / regression (`6/10`) + reported spread/error bars (`6/10`)**
   - Inferential tests: `l01` (t-test, two-way ANOVA), `l03` (Brunner-Munzel, t-test, BH FDR), `l04` (ANOVA + Duncan, Spearman, partial correlation, PLS-PM), `l05` (t-test, Cronbach's α), `l06` (SAS GLMM), `l08` (LOO-CV regression, Pearson `R`).
   - Spread/dispersion on measurements: `l01` (`n=3–5`), `l03` (IQR, 100-seed SD), `l04` (IQR boxplots), `l05` (SE bars—note caption typo conflating SE and 95% CI), `l07` (mean ± SD, range), `l08` (`n=3` SD + per-mutant predicted SD).

8. **Open analysis code or reproducible scripts (`5/10`)**
   - Observed in: `l01` (GitHub + archived copy), `l03` (GitHub + Zenodo GPL-3.0), `l04` (`Supplementary Code 1`), `l06` (R-script in `Supplementary Material Data Sheet 1`), `l08` (GitHub + Zenodo).

9. **Ethics, consent, or legal-sampling compliance statement (`4/10`)**
   - Observed in: `l03` (not applicable), `l04` (complied with regional sampling laws), `l05` (university Ethics Review Committee + Participant Information Sheet consent), `l10` (note: public-data registry omits human-subjects ethics). *(Only human-survey / cell-line / fieldwork papers typically need institutional approvals—check your venue and local law.)*

10. **Five distinct section layouts — no single rigid template (`10/10`)**
    - `IMRaD` (`Intro/Background → Methods → Results → Discussion [→ Conclusion]`): `l05`, `l06`, `l07`, `l08` (`4/10`).
    - `Results-before-Methods`: `l01` (*eLife*), `l03` (*Genome Biology*), `l04` (*Nature Communications*, combining `Results and discussion`) (`3/10`).
    - `Scientific Data` data-paper (`Background & Summary → Methods → Data Records → Technical Validation`): `l09` (`1/10`).
    - `Consensus View / Review`: `l02` (`1/10`).
    - `Database / Standard implementation`: `l10` (`1/10`).

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Pick your layout from the **paper type and target journal** (data descriptor vs benchmark vs wet-lab vs ecology field survey vs consensus review), not by forcing IMRaD everywhere.
- Archive **raw data, code, and key biological resources** in persistent repositories (SRA/GEO/ArrayExpress/GenBank/Zenodo/Figshare/Addgene RRIDs) instead of relying solely on "available on request" or buried supplements (`l02` explicitly explains why supplementary dumps block reuse).
- Match **statistical tests to data scale and multiplicity** (e.g., avoid unadjusted repeated t-tests on small-`n` Likert surveys per `l05`; report effect sizes/CIs alongside p-values instead of p-values alone per `l06`).
- **Pre-submission QA:** Every paper in this small sample (`10/10`: nine substantive/numeric/unit/caption/typo slips plus minor punctuation in `l02`) showed defects—including a **100-fold pore-size typo** (`22 µm` vs `0.22 µm`, `l05`), panel-letter drift (`l01`), mismatched area/percentage totals (`l07`), repeat-% mismatch (`l09`), and `supervised` vs `unsupervised` slip (`l10`). Cross-check every table, figure panel, unit, acronym, accession ID, and abstract-vs-body number before submission.
