# Observed Patterns: Engineering, Physics, Energy & Materials (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of 2024 open-access papers across ten distinct peer-reviewed journals: condensed-matter physics (`e01`, *Communications Physics*), recyclable photonic bioplastics (`e02`, *Communications Materials*), legged-robot teleoperation (`e03`, *Frontiers in Robotics and AI*), battery cathode-coatings review (`e04`, *Small Methods*), laser additive manufacturing + FEA (`e05`, *Materials*), >400 GHz graphene photodetector (`e06`, *Nature Communications*), on-chip metasurface rotator (`e07`, *ACS Omega*), GaP nanophotonics review (`e08`, *Nanophotonics*), turbine BTT GUM uncertainty model (`e09`, *Sensors*), and Se/Si tandem solar cells (`e10`, *PRX Energy*, read from arXiv HTML `2307.05996v1`). They are **not universal rules or a mandatory template**. Follow your target venue's author guide and domain standards (e.g., `IEEE`, `APS`, `GUM`, FAIR materials metadata, and IRB review whenever humans participate). Full per-paper extraction, verification logs, and QA defects are stored at `docs/paper-analysis/engineering-physics-materials.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`)
- `e01` — Sivakumar et al. (*Communications Physics*, 2024, CC BY 4.0): [doi:10.1038/s42005-024-01825-0](https://doi.org/10.1038/s42005-024-01825-0)
- `e02` — Bharmoria et al. (*Communications Materials*, 2024, CC BY 4.0): [doi:10.1038/s43246-024-00638-6](https://doi.org/10.1038/s43246-024-00638-6)
- `e03` — Zhou et al. (*Frontiers in Robotics and AI*, 2024, CC BY 4.0): [doi:10.3389/frobt.2024.1430842](https://doi.org/10.3389/frobt.2024.1430842)
- `e04` — Shao et al. (*Small Methods*, 2024, CC BY-NC 4.0): [doi:10.1002/smtd.202400256](https://doi.org/10.1002/smtd.202400256)
- `e05` — Yan et al. (*Materials*, 2024, CC BY 4.0): [doi:10.3390/ma17235692](https://doi.org/10.3390/ma17235692)
- `e06` — Koepfli et al. (*Nature Communications*, 2024, CC BY 4.0): [doi:10.1038/s41467-024-51599-w](https://doi.org/10.1038/s41467-024-51599-w)
- `e07` — Shahwar et al. (*ACS Omega*, 2024, CC BY-NC-ND 4.0): [doi:10.1021/acsomega.4c04158](https://doi.org/10.1021/acsomega.4c04158)
- `e08` — Wang et al. (*Nanophotonics*, 2024, CC BY 4.0): [doi:10.1515/nanoph-2024-0172](https://doi.org/10.1515/nanoph-2024-0172)
- `e09` — Capponi et al. (*Sensors*, 2024, CC BY 4.0): [doi:10.3390/s24248050](https://doi.org/10.3390/s24248050)
- `e10` — Nielsen et al. (*PRX Energy*, 2024, CC BY 4.0; arXiv HTML): [doi:10.1103/PRXEnergy.3.013013](https://doi.org/10.1103/PRXEnergy.3.013013)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Competing-interests (`10/10`) and funding disclosures (`10/10`)**
   - All ten papers declare no competing interests (`e07` uses an unlabeled sentence after Author Contributions).
   - All ten acknowledge grants/funding (`6/10` dedicated `Funding` headings; `4/10` inside `Acknowledgements` or unlabeled back matter: `e03`, `e04`, `e07`, `e10`).

2. **Named instruments, setups, materials, and fabrication/measurement parameters (`10/10`)**
   - Every primary study specifies exact hardware, toolchains, deposition/synthesis recipes, or sensor assumptions (`e01`–`e03`, `e05`–`e07`, `e09`, `e10`), and both reviews (`e04`, `e08`) catalog characterization and fabrication techniques across literature tables.

3. **Embedded limitations, trade-offs, and scope caveats — without a `Limitations` heading (`9/10` embedded; `0/10` dedicated heading)**
   - Caveats appear inside Results, Discussion, Conclusions, or `Summary and Outlook` (`e01`–`e04`, `e06`–`e10`); only `e05` omits physical/modeling caveats. This differs markedly from clinical/qualitative corpora where dedicated `Limitations` headings are common.

4. **Author contributions (`8/10`)**
   - Present in `e01`, `e02`, `e03`, `e05`, `e06`, `e07`, `e08` (boilerplate only—no individual roles), `e09` (CRediT). Absent from `e04` and `e10` (arXiv HTML).

5. **Baselines, calibration checks, or control/reference setups (`8/10` primary studies)**
   - Control/reference measurements appear in `e01` (vertical JJ `V1`, criss-crossed geometry), `e02` (gelatin-only non-UC control, pure DPA NMR), `e03` (matched gamepad baseline + task randomization), `e05` (uncooled substrate baseline), `e06` (bare graphene `~5%`, gold mirror, vendor RF calibration), `e07` (planar Au `>20 dB` + bare URM loss), `e09` (GUM calibration-setup model), and `e10` (parallel single-junction bifacial cells + Au-leaf Fermi reference).

6. **Numerical simulation / analytical modeling (`7/10` primary; `6/10` paired with physical experiments)**
   - Primary papers pairing simulations with physical experiments: `e01` (self-consistent CPR), `e03` (ROS/Gazebo + QP control), `e05` (ABAQUS FEA + JMat Pro), `e06` (CST FEM + COMSOL hydrodynamic), `e07` (COMSOL 3D + Lumerical FDTD), `e10` (SCAPS-1D). Pure analytical model (no experiment yet): `e09` (GUM uncertainty budget). *(Both reviews `e04`, `e08` also integrate DFT/FEA findings.)*

7. **Data availability statements (`7/10`) — open-repository gap (`0/10` public links)**
   - Present in `e01`, `e02`, `e03`, `e05` (`"confidential"`), `e06`, `e08` (boilerplate *"no datasets"*), `e09`. Absent in `e04`, `e07`, `e10`. **Zero (`0/10`)** papers in this sample link to an active public data/code repository (e.g., Zenodo/GitHub/OSF)—all rely on *"upon request"* or embedded figures.

8. **Quantitative uncertainty, error, or SD reporting (`5/10`) — hero-metric gap**
   - Numeric errors/tolerances/SDs reported in `e01` (`<40 nV` voltage error, `250`/`500 nA` step size), `e02` (`±` on `n` and `66 ± 1%` recovery), `e03` (`Table 1` SDs + `t`-tests), `e09` (`95%` GUM expanded uncertainty budget), and `e10` (film-thickness `±` tolerances). Notable omissions remain on hardness means (`e05`), hero `420 GHz` device (`e06`), sample counts (`e07`), and prose champion `PCE = 2.7%` (`e10`).

9. **Five distinct section layouts — no single rigid template (`10/10`)**
   - `Results-before-Methods` (`Intro → Results [and discussion] → [Conclusion] → Methods`): `e01`, `e02`, `e06`, `e07` (`4/10`).
   - `IMRaD` (`Intro → Experimental/Methods → Results & Discussion → Conclusions`): `e05`, `e10` (`2/10`).
   - Topical technical reviews (`Intro → Properties/Mechanisms → Fabrication → Applications → Outlook`): `e04`, `e08` (`2/10`).
   - Robotics system build (`Intro → Related work → Hardware → Software → Experimental results → Conclusion`): `e03` (`1/10`).
   - Analytical metrology derivation (`Intro → Fundamentals → Uncertainty Model → Sources → Design → Conclusions`): `e09` (`1/10`).

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Pick your layout by **paper genre** (device physics, fabrication, robotics system, analytical derivation, or technical review) rather than forcing IMRaD everywhere.
- **Pair simulations with verification:** report mesh-independence/convergence and quantitative experiment-vs-simulation error (unlike `e05`), match simulated geometry to fabricated geometry, and propagate measurement uncertainty (`GUM` style, `e09`) alongside `N` devices and batch spread instead of reporting single hero devices alone (`e06`, `e07`, `e10`).
- **Include IRB/consent whenever humans test hardware:** robotics/HCI user studies involving volunteers (`e03`, `n = 12`) require ethics review and consent reporting—and paired `t`-tests must match `df` (`n − 1`).
- **Archive raw data, CAD, simulation decks, and analysis scripts** openly (Zenodo/GitHub/OSF) wherever not under NDA—this sample had `0/10` public links.
- **Pre-submission QA:** `9/10` papers showed substantive math, unit, chemistry, caption, or omission defects (`10/10` counting `e01`'s minor slips)—including `PVA` vs `PVC` in toluene (`e02`), `S cm` / `cm² s⁻¹` / `CEI` vs `SEI` (`e04`), indirect vs `"direct bandgap"` (`e08`), `fc/2` Hz instead of `1/(2 fc)` s (`e09`), `V_D` sign flip (`e06`), `100` vs `120 nm` bandwidth drift (`e07`), and `t`-test `p` vs `df` mismatch (`e03`). Run a unit, equation, reagent, caption, and Abstract-vs-body audit before submitting.
