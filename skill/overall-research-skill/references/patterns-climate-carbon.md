# Observed Patterns: Climate, Carbon Markets & Carbon Accounting Papers (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of peer-reviewed open-access papers across six venues (*Nature Communications*, *Carbon Balance and Management*, *PLOS One*, *PLOS Climate*, *npj Climate Action*, *Science Advances*), **not universal rules or a mandatory template**. Treat them as optional checks alongside your target venue's Call for Papers (CFP) and author instructions. Full per-paper extraction and verification logs are stored at `docs/paper-analysis/climate-carbon.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`)
- `c01` — Probst et al. (*Nature Communications*, 2024, CC BY 4.0): [doi:10.1038/s41467-024-53645-z](https://doi.org/10.1038/s41467-024-53645-z)
- `c02` — Stolz & Probst (*Nature Communications*, 2025, CC BY 4.0): [doi:10.1038/s41467-025-62970-w](https://doi.org/10.1038/s41467-025-62970-w)
- `c03` — Riley et al. (*Nature Communications*, 2025, CC BY 4.0): [doi:10.1038/s41467-025-64317-x](https://doi.org/10.1038/s41467-025-64317-x)
- `c04` — Zhou et al. (*Carbon Balance and Management*, 2025, CC BY-NC-ND 4.0): [doi:10.1186/s13021-025-00352-x](https://doi.org/10.1186/s13021-025-00352-x)
- `c05` — Ulumuddin et al. (*Carbon Balance and Management*, 2026, CC BY-NC-ND 4.0): [doi:10.1186/s13021-026-00508-3](https://doi.org/10.1186/s13021-026-00508-3)
- `c06` — Kellner et al. (*PLOS One*, 2025, CC BY 4.0): [doi:10.1371/journal.pone.0327895](https://doi.org/10.1371/journal.pone.0327895)
- `c07` — Reilly et al. (*PLOS Climate*, 2024, CC0 1.0): [doi:10.1371/journal.pclm.0000317](https://doi.org/10.1371/journal.pclm.0000317)
- `c08` — Gsottbauer & van den Bergh (*npj Climate Action*, 2025, CC BY-NC-ND 4.0): [doi:10.1038/s44168-025-00284-9](https://doi.org/10.1038/s44168-025-00284-9)
- `c09` — Heinrich et al. (*Science Advances*, 2026, CC BY 4.0): [doi:10.1126/sciadv.adz1923](https://doi.org/10.1126/sciadv.adz1923)
- `c10` — Qiao et al. (*PLOS One*, 2026, CC BY 4.0): [doi:10.1371/journal.pone.0336358](https://doi.org/10.1371/journal.pone.0336358)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Gap framed around credibility, measurement, or science-practice mismatch (`10/10`)**
   - Observed in: `c01`, `c02`, `c03`, `c04`, `c05`, `c06`, `c07`, `c08`, `c09`, `c10`.
   - Introductions tie the gap directly to real accounting or policy failures—such as missing causal syntheses, omitted biophysical terms, unvalidated global maps, weak monitoring proxies, inconsistent definitions, or single-policy blind spots—before stating the study's contribution.

2. **Explicit accounting definitions, thresholds, and conversion factors declared up front (`10/10`)**
   - Observed in: `c01`, `c02`, `c03`, `c04`, `c05`, `c06`, `c07`, `c08`, `c09`, `c10`.
   - Because terms carry different meanings across registries and disciplines, papers pin down exact operational definitions early (e.g., additionality/permanence/OAR, Scope 1/2/3 location vs market accounting, ex-ante vs ex-post, `BGB:AGB` and carbon-fraction assumptions, `GWP-CH4` horizon, salinity cutoffs, deforestation vs degradation, or subsidy structure).

3. **Findings translated into concrete registry, MRV, or policy-design implications (`10/10`)**
   - Observed in: `c01`, `c02`, `c03`, `c04`, `c05`, `c06`, `c07`, `c08`, `c09`, `c10`.
   - Discussions and conclusions connect quantitative results to actionable governance levers—narrowing eligible project types, tiered protocol updates, aligning local projects with national inventories, choosing monitoring designs, or pairing market caps with complementary instruments—rather than stopping at raw metrics.

4. **Prominent limitations covering proxies, omitted pools/factors, geographic skew, and data limits (`9/10`)**
   - Observed in: `c01`, `c02`, `c03`, `c04`, `c05`, `c06`, `c07`, `c09`, `c10`.
   - Papers openly name what their quantification leaves out (e.g., permanence, double counting, non-albedo biophysical effects, soil respiration, upstream/downstream logistics, English-only registry documents, small field validation sets, or ex-ante vs ex-post uncertainty), and `c07` explicitly cautions against immediate policy deployment.

5. **Sensitivity analyses, alternative parameters, or uncertainty ranges accompany headline numbers (`8/10`)**
   - Observed in: `c01`, `c02`, `c03`, `c05`, `c06`, `c07`, `c09`, `c10`.
   - Rather than reporting one point estimate, authors stress-test assumptions across alternate thresholds (`50%` vs `100%`), discount rates (`2.5%`–`5%`), emission factors, GWP horizons, Monte Carlo perturbations (`CV = 10%–30%`), leave-one-out checks, spatial cross-validation, or behavioural parameter sweeps—and report when intervals overlap (`c05`).

6. **Concrete future-work priorities linked to monitoring, calibration, or model gaps (`8/10`)**
   - Observed in: `c01`, `c03`, `c04`, `c05`, `c06`, `c07`, `c09`, `c10`.
   - Closing sections identify specific next steps such as higher-resolution remote-sensing products, direct gas-flux monitoring, long-term plots in underrepresented regions (Africa/Asia), local allometric calibration, or adding stochastic disruptions and multi-echelon logistics.

7. **External cross-validation against registries, public products, or IPCC/national benchmarks (`7/10`)**
   - Observed in: `c01`, `c02`, `c03`, `c04`, `c05`, `c06`, `c09`.
   - Self-reported or single-model values are routinely checked against independent sources—public registries (Verra, Gold Standard, CDM), national FRELs, IPCC Tier 1 factors, global soil maps, or independent academic/field evaluations.

8. **Explicit data/code availability statements and third-party licensing notes (`7/10` confirmed in parsed XML; `5/10` link open artifacts)**
   - Confirmed statements in parsed XML: `c01`, `c02`, `c03`, `c04`, `c05`, `c08`, `c09` (with open downloadable datasets/inventories/code in `c01`, `c02`, `c03`, `c04`, `c09`; `c02` explicitly flags third-party CDP redistribution restrictions!).
   - *(PLOS header metadata for `c06`, `c07`, and `c10` sits outside the parsed body XML and is not counted as missing or present here.)*

9. **Explicit competing-interests disclosures—including active carbon-market/registry advisory ties (`7/10` confirmed in parsed XML)**
   - Observed in: `c01`, `c02`, `c03`, `c04`, `c05`, `c08`, `c09`.
   - Three papers (`c01`, `c03`, `c09`) actively disclose advisory/board ties to registries or VCM coalitions, reflecting heightened scrutiny of author conflicts in carbon-market research.

10. **Documented search, filtering, and exclusion counts leading to the final sample (`6/10`)**
    - Observed in: `c01`, `c02`, `c03`, `c04`, `c07`, `c09`.
    - Empirical audits, project reviews, and syntheses trace how raw candidate pools were narrowed down—including exact exclusion reasons, language barriers (e.g., Thai T-VER in `c04`), outlier drops (`c02`), missing polygon/projection data (`c03`), or threshold screening (`c07`).

11. **Observed section-order split (`4/10` vs `3/10` vs `3/10`) — no single fixed layout**
    - `Intro/Background → Methods → Results → Discussion → Conclusion`: `c05`, `c06`, `c07`, `c10` (`4/10`, with `c10` adding `Literature review` and `Numerical case studies`).
    - `Intro → Results → Discussion → Methods`: `c01`, `c02`, `c03` (`3/10`, all *Nature Communications*; `c01` merges Results and Discussion).
    - Thematic/review/argument layouts: `c04` (framing → results/discussion → conclusion), `c08` (thematic policy sections → conclusion), `c09` (definitions/drivers → methods review → meta-analysis → gaps → `Methods` at end) (`3/10`).

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Match your section order to your **target venue** (do not force `Results-before-Methods` onto *PLOS*/*CBM* or vice versa).
- For any carbon-crediting or MRV paper, double-check whether you declared: accounting boundary (`ex-ante` vs `ex-post`, carbon pools, `GWP` horizon, emission factors), sensitivity ranges, registry/data cross-checks, and any VCM/advisory conflicts of interest.
- Never fabricate emission reductions, credit prices, GWP values, or study counts—use `[INSERT ...]` / `[VERIFY ...]` placeholders until traced to verified primary sources.
