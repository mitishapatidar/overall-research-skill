# Observed Patterns: Carbon-Credit dMRV, Canopy Height Models, Digital Platforms & Algorithms (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of peer-reviewed open-access papers across eight venues (*Nature Ecology & Evolution*, *Scientific Data*, *Nature Communications*, *Frontiers in Plant Science*, *Carbon Balance and Management*, *iScience*, *Scientific Reports*, *Plants*), spanning canopy height models (CHMs), digital monitoring/reporting/verification (dMRV) and trading platforms, biomass ML/DL/probabilistic algorithms, and an AI-for-carbon-management review. They are **not universal rules or a mandatory template**. Always follow your target venue's Call for Papers (CFP) and author instructions. Full per-paper extraction, verification logs, and observed editorial defects are stored at `docs/paper-analysis/carbon-dmrv-chm.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`)
- `d01` — Lang et al. (*Nature Ecology & Evolution*, 2023, CC BY 4.0 VoR; full text read via arXiv HTML): [doi:10.1038/s41559-023-02206-6](https://doi.org/10.1038/s41559-023-02206-6)
- `d02` — Brandt et al. (*Scientific Data*, 2026, CC BY 4.0): [doi:10.1038/s41597-026-07882-0](https://doi.org/10.1038/s41597-026-07882-0)
- `d03` — Morford et al. (*Scientific Data*, 2026, CC BY 4.0): [doi:10.1038/s41597-026-07549-w](https://doi.org/10.1038/s41597-026-07549-w)
- `d04` — Wan et al. (*Nature Communications*, 2026, CC BY-NC-ND 4.0): [doi:10.1038/s41467-026-77531-y](https://doi.org/10.1038/s41467-026-77531-y)
- `d05` — Xiang et al. (*Frontiers in Plant Science*, 2026, CC BY 4.0): [doi:10.3389/fpls.2026.1964480](https://doi.org/10.3389/fpls.2026.1964480)
- `d06` — Cao et al. (*Carbon Balance and Management*, 2026, CC BY-NC-ND 4.0): [doi:10.1186/s13021-026-00479-5](https://doi.org/10.1186/s13021-026-00479-5)
- `d07` — Song et al. (*Carbon Balance and Management*, 2026, CC BY-NC-ND 4.0): [doi:10.1186/s13021-026-00499-1](https://doi.org/10.1186/s13021-026-00499-1)
- `d08` — Wang et al. (*iScience*, 2026, CC BY-NC-ND 4.0): [doi:10.1016/j.isci.2026.115346](https://doi.org/10.1016/j.isci.2026.115346)
- `d09` — Saeed, Wen & Afzal (*Scientific Reports*, 2025, CC BY-NC-ND 4.0): [doi:10.1038/s41598-025-12562-x](https://doi.org/10.1038/s41598-025-12562-x)
- `d10` — Zhu et al. (*Plants*, 2026, CC BY 4.0): [doi:10.3390/plants15152387](https://doi.org/10.3390/plants15152387)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Prominent, multi-part limitations tied to real acquisition and deployment constraints (`10/10`)**
   - Observed in: `d01`, `d02`, `d03`, `d04`, `d05`, `d06`, `d07`, `d08`, `d09`, `d10`.
   - Authors explicitly disclose failure modes—cloud/haze, off-nadir angles, leaf-on/leaf-off mismatch, terrain shadows, missing understory signal, sparse tall-tree samples, aleatoric-only intervals, single-site scope, regulatory non-recognition, or unverified synthetic assumptions—rather than presenting outputs as universal truth.

2. **Policy, MRV, carbon-accounting, or operational decision framing (`10/10`)**
   - Observed in: `d01`, `d02`, `d03`, `d04`, `d05`, `d06`, `d07`, `d08`, `d09`, `d10`.
   - Both introductions and closings tie technical pipelines to concrete governance uses: dMRV for climate finance, UNFCCC/national greenhouse gas inventories, IPCC Tier 1 comparisons, blue-carbon conservation, protected-area tracking, audit-ready reporting, or peer-to-peer credit settlement.

3. **Explicit data-curation, quality filtering, or feature-selection pipeline before modeling (`9/10`)**
   - Observed in: `d01`, `d02`, `d03`, `d04`, `d05`, `d06`, `d07`, `d08`, `d10`.
   - Papers document screening rules (e.g., GEDI quality/degradation/sensitivity flags, cloud/building/water masks, few-shot anomaly removal, 3D spatiotemporal noise filtering, PCA, Pearson+VIF, Chatterjee-Boruta, RFE, or PSO-based dual-criteria selection) and report how much raw data was removed.

4. **Explicit competing-interests (`9/10`) and funding (`9/10`) disclosures**
   - COI confirmed in parsed text: `d02`, `d03`, `d04`, `d05`, `d06`, `d07`, `d08`, `d09`, `d10` (absent in `d01` arXiv preprint HTML).
   - Funding confirmed in parsed text: `d01`, `d02`, `d03`, `d04`, `d05`, `d06`, `d07`, `d08`, `d10` (absent in `d09` parsed XML).

5. **Multi-source / multi-modal data fusion justified by single-sensor trade-offs (`8/10`)**
   - Observed in: `d01`, `d02`, `d03`, `d04`, `d05`, `d06`, `d08`, `d10`.
   - Studies combine sparse vertical-structure sensors (GEDI, ICESat-2, ALS, UAV-LiDAR) with wall-to-wall optical (Sentinel-2, Landsat 8, NAIP, Maxar, SDGSAT-1), radar (Sentinel-1), terrain/climate/soil covariates, or IoT/statistical streams—and explicitly state what each modality contributes.

6. **Independent or external validation beyond one random split (`8/10`)**
   - Observed in: `d01`, `d02`, `d03`, `d04`, `d05`, `d07`, `d08`, `d10`.
   - Models are tested against independent sensors/inventories (airborne LiDAR/LVIS/NEON, GEDI/ICESat-2, PlanetScope visual checks, ESA CCI AGB, national inventories, external public plot datasets) or compared against published global maps and baselines.

7. **Spatial leakage, geolocation mismatch, or domain-shift checks addressed explicitly (`8/10` empirical, plus review `d06`)**
   - Observed in: `d01`, `d02`, `d03`, `d04`, `d05`, `d07`, `d08`, `d10` (`d06` also discusses OOD/data bias at review level).
   - Examples include tile- or original-plot-level splits (not random subplot splits), in-fold feature selection/bias correction, minimum sampling distances, optical–LiDAR registration, distant spatial/temporal holdouts, K-S/MMD distribution tests, or explicitly admitting when spatial block CV was omitted (`d03`, `d10`).

8. **Algorithm/module baselines or ablations justify architectural choices (`8/10`)**
   - Observed in: `d01`, `d02`, `d04`, `d05`, `d06`, `d07`, `d08`, `d10`.
   - Authors compare competing learners, loss terms, sampling mixes, transfer strategies, or simpler parametric formulas (e.g., `d04` choosing a simpler power-law over ML for temporal stability; `d05` choosing log-linear AGB over direct high-dimensional ML under `n = 32` plots).

9. **Uncertainty quantification, error propagation, or variability intervals accompany headline metrics (`7/10`; plus error variance partitioning in `d03`)**
   - Observed in: `d01` (ensemble + Gaussian NLL + UCE/AUCE), `d04` (propagated `σ_bio`/classification/`σ_scheme`), `d05` (2,000-iter bootstrap 95% CIs), `d06` (CI/range/error columns), `d07` (NGBoost distribution, CRPS/NLL, PI coverage), `d08` (Monte Carlo error decomposition), `d10` (repeated 10-fold CV `mean ± SD`). Additionally, `d03` runs mixed-effects variance partitioning of prediction error across height, land cover, and ecoregion.

10. **Upper-tail saturation / tall-canopy compression explicitly acknowledged (`6/10`)**
    - Observed in: `d01`, `d02`, `d03`, `d04`, `d05`, `d07`.
    - Optical/SAR/ML canopy-height and biomass models systematically underpredict the tallest/highest-biomass tail; authors either mitigate it (category sampling, height-reweighted loss, SAR/LiDAR fusion) or warn users about propagation through nonlinear allometry.

11. **Persistent open data/code artifacts deposited (`6/10`, with `3/10` hosting cloud/interactive platforms)**
    - Persistent repositories/cloud releases: `d01` (GEE + project site/app), `d02` (AWS + Zenodo + GEE + GitHub + Hugging Face), `d03` (HTTP COGs + GCS + GEE + Zenodo + GitHub MIT + Colab), `d04` (Code Ocean), `d08` (Zenodo code), `d10` (Zenodo processed feature matrices with coordinates stripped for confidentiality).
    - Four papers (`d05`, `d07`, `d09`, review `d06`) do not link a public code/data repository in the parsed XML.

12. **Explainable AI (`SHAP`) for predictor attribution and auditability (`4/10`)**
    - Observed in: `d05` (SHAP on mangrove CH XGBoost), `d06` (review section on SHAP/LIME for MRV policy trust), `d07` (dual Interventional TreeSHAP separately on `μ` and `σ`), `d08` (SHAP showing spectral→terrain importance shift across transfer).

13. **Multiple section orders — no single universal template (`10/10` split across 4 layouts)**
    - `Intro/Background → Methods/Materials → Results → Discussion → Conclusion(s)`: `d05`, `d07`, `d10` (`3/10`).
    - `Intro → Results → Discussion → Methods` (including hybrid summary-then-STAR Methods): `d01`, `d04`, `d08` (`3/10`).
    - *Scientific Data* schema (`Background & Summary → Methods → Data Record(s) → Technical Validation → Usage Notes`): `d02`, `d03` (`2/10`).
    - Review / system-simulation custom order: `d06`, `d09` (`2/10`).

---

## Algorithm, Sensor & Platform Role Map (Paraphrased from `d01–d10` Only)

Quick qualitative guide to what each algorithm/platform family **actually did** in this 10-paper sample (no invented rankings—match the choice to your data volume, spatial structure, and MRV auditability needs):

| Role / Problem | Algorithm / Platform Seen | Typical Inputs & Why Chosen in Sample | Key Caveat Noted in Source |
| :--- | :--- | :--- | :--- |
| Global/national wall-to-wall CHM from sparse LiDAR or ALS | CNN ensemble + Gaussian NLL (`d01`), DINOv3 SSL ViT + DPT decoder (`d02`), U-Net + CBAM + FiLM (`d03`), U-Net (`d04`) | Dense optical (`S2`, `NAIP`, `Maxar`) ± `S1` ± climate/soil/DEM fused with GEDI/ALS labels; exploits crown texture and context beyond single pixels | Compute-heavy; still compresses extreme tall canopies; sensitive to off-nadir, leaf-off, cloud, and registration noise |
| Regional/plot CH or AGB regression with tabular features | XGBoost, Random Forest, LightGBM, SVR (`d05`, `d06`, `d08`, `d10`) | Extracted spectral indices, GLCM texture, SAR backscatter, terrain, or LiDAR metrics under medium/small plot counts | Tree ensembles do not natively extrapolate to unseen biomes (`d08`); require leak-free CV and hyperparameter tuning |
| Small-sample biomass upscaling without overfitting | Log-linear structural-spectral + Baskerville (`d05`), power-law `CH × WD` (`d04`), LASSO benchmark (`d05`) | Bridges CH to AGB when field plot count is small (`n = 32` in `d05`) or temporal stability matters across years (`d04`) | Relies on allometric assumptions; sensitive to species mix and height-error propagation |
| Probabilistic prediction + uncertainty explanation | NGBoost (Log-Normal) + dual TreeSHAP (`d07`), Monte Carlo error propagation (`d08`), QRF (`d07`) | Separates drivers of expected value (`μ`) from aleatoric spread (`σ`) or propagates GEDI interval error into predictions | NGBoost captures aleatoric variance only—intervals under-cover without epistemic/conformal calibration (`d07`) |
| Feature selection & sampling under limited field plots | Pearson+VIF (`d05`), Chatterjee-Boruta (`d07`), Pearson+RFE (`d08`), DCAFS + BALSO + DOA (`d10`) | Cuts correlated remote-sensing/LiDAR redundancy and balances spatial/feature coverage | Must run **inside** CV folds to avoid leakage (`d05`, `d07`); metaheuristics increase compute cost (`d10`) |
| Cross-regional transfer & temporal monitoring | Direct transfer, fine-tuning, retraining (`d08`), spatiotemporal 3D/Mann–Kendall filtering (`d04`) | Tests zero-shot drop vs target-data adaptation; suppresses false year-to-year height jumps | Direct transfer degraded sharply in complex terrain (`d08`); spectral features drifted more than terrain/texture |
| Emissions prediction, monitoring & MRV integration | CNN/U-Net, LSTM, GNN, Transformer, DBSCAN, federated learning, MAS/LLMs (`d06` review) | Matches model family to data type (images, sequences, cross-region graphs, low-cost IoT sensors, privacy-limited enterprise data) | High data/compute demands for DL; governance requires audit trails, traceability, and rebound-effect checks |
| Digital platforms & credit-trading settlement | GEE + COGs + AWS/GCS/Zenodo/Colab (`d01–d03`), Code Ocean (`d04`), Ethereum/Ganache smart contracts + IT2-FLC CDA (`d09`) | Lowers access barrier for reproducible monitoring (`d01–d04`); tests decentralized settlement mechanics (`d09`) | Blockchain settlement **does not replace physical MRV/oracles**—`d09` used synthetic microgrid profiles only and noted regulatory non-recognition |

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Match section order to your **target venue** (*Scientific Data* data-paper schema vs *Nature*/*iScience* vs IMRaD vs engineering/review).
- For CHM/AGB/dMRV drafts, explicitly verify: sensor/data roles, registration or geolocation noise, spatial/plot-level split design (or why omitted), upper-tail saturation/compression, uncertainty decomposition (aleatoric vs epistemic vs allometric), external validation sources, and whether claims stay strictly within measured vs simulated evidence.
- **Extra QA check motivated by real sample defects:** Run `scripts/audit_draft.py` and check captions vs body text, equation signs, table rendering, and `[insert ...]` placeholders before submission—even published OA papers in this sample let those slip through.
- Never copy sentences, tables, or figures from reference papers, and never fabricate accuracy scores, carbon stocks, credit prices, or blockchain throughput—use `[INSERT ...]` / `[VERIFY ...]` placeholders.
