# Observed Patterns: Computer Science, AI & Machine Learning (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of open-access CS/AI/ML papers spanning systems/algorithms (`m01`), efficient fine-tuning (`m02`), self-supervised vision foundation models (`m03`), LLM cost routing (`m04`), retrieval-augmented NLP (`m05`), LLM evaluation survey (`m06`), scientific tool-use agents (`m07`), ML metrics & statistical tests (`m08`), probabilistic programming software (`m09`), and a mathematical/practical TDA tutorial (`m10`). They are **not universal rules or a mandatory template**. Follow your target venue's CFP (NeurIPS, ICML, ICLR, ACL, IEEE, ACM, TMLR, journal guidelines). Full per-paper extraction, verification logs, and editorial caveats are stored at `docs/paper-analysis/cs-ai-ml.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`)
- `m01` — Dao et al. (`arXiv:2205.14135`, 2022, arXiv non-exclusive): [doi:10.48550/arXiv.2205.14135](https://doi.org/10.48550/arXiv.2205.14135)
- `m02` — Hu et al. (`arXiv:2106.09685`, 2021, arXiv non-exclusive): [doi:10.48550/arXiv.2106.09685](https://doi.org/10.48550/arXiv.2106.09685)
- `m03` — Oquab et al. (`arXiv:2304.07193`, OpenReview, 2023, arXiv non-exclusive): [doi:10.48550/arXiv.2304.07193](https://doi.org/10.48550/arXiv.2304.07193)
- `m04` — Chen, Zaharia & Zou (`arXiv:2305.05176`, 2023, arXiv non-exclusive): [doi:10.48550/arXiv.2305.05176](https://doi.org/10.48550/arXiv.2305.05176)
- `m05` — Lewis et al. (`arXiv:2005.11401`, 2020, arXiv non-exclusive): [doi:10.48550/arXiv.2005.11401](https://doi.org/10.48550/arXiv.2005.11401)
- `m06` — Chang et al. (*ACM TIST*, 2024, CC BY 4.0 arXiv v9): [doi:10.1145/3641289](https://doi.org/10.1145/3641289)
- `m07` — Bran et al. (*Nature Machine Intelligence*, 2024, CC BY 4.0): [doi:10.1038/s42256-024-00832-8](https://doi.org/10.1038/s42256-024-00832-8)
- `m08` — Rainio, Teuho & Klén (*Scientific Reports*, 2024, CC BY 4.0): [doi:10.1038/s41598-024-56706-x](https://doi.org/10.1038/s41598-024-56706-x)
- `m09` — Abril-Pla et al. (*PeerJ Computer Science*, 2023, CC BY 4.0): [doi:10.7717/peerj-cs.1516](https://doi.org/10.7717/peerj-cs.1516)
- `m10` — Chazal & Michel (*Frontiers in Artificial Intelligence*, 2021, CC BY 4.0): [doi:10.3389/frai.2021.667963](https://doi.org/10.3389/frai.2021.667963)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Open-source code, notebooks, models, or curated artifact links (`9/10`)**
   - Observed in: `m01`, `m02`, `m03`, `m05`, `m06`, `m07`, `m08`, `m09`, `m10` (absent in `m04`).
   - Papers routinely ship runnable repositories, checkpoints, Jupyter tutorials, or maintained survey lists—often linked right from the Abstract or Section 1 footnote.

2. **Explicit limitations, failure modes, or validity caveats (`9/10`, plus benchmark caveat in `m09`)**
   - Observed in: `m01`, `m02`, `m03`, `m04`, `m05`, `m06`, `m07`, `m08`, `m10` (`m09` scopes its benchmark as illustrative/non-exhaustive).
   - Authors flag where methods fail or stop short: kernel portability, task-batching trade-offs, demographic bias gaps, benchmark contamination, LLM-judge fluency bias, closed-API non-reproducibility, resampling non-independence, or unproved bootstrap validity.

3. **Formal mathematical formulation alongside pseudocode or runnable code (`9/10`)**
   - Observed in: `m01`, `m02`, `m03`, `m04`, `m05`, `m06`, `m08`, `m09`, `m10`.
   - Core objectives, complexity bounds, test statistics, or API abstractions are written formally first and paired with algorithms (`m01`, `m10`) or reproducible code snippets (`m09`, `m10`).

4. **Strong baseline comparisons (`8/10` experimental/software papers)**
   - Observed in: `m01`, `m02`, `m03`, `m04`, `m05`, `m07`, `m08`, `m09`.
   - Proposed methods are tested against established toolkits, prior SOTA, or simpler alternatives; notably, `m02`, `m03`, and `m05` explicitly distinguish numbers copied from prior papers (`*`) from matched-setup reruns.

5. **Ablations, parameter sweeps, or sensitivity checks (`7/10`)**
   - Observed in: `m01`, `m02`, `m03`, `m04`, `m05`, `m08`, `m09`.
   - Authors isolate individual components and hyperparameters—such as block size/sparsity (`m01`), adapted weight type and rank (`m02`), loss/data/distillation/resolution (`m03`), diversity & cost budgets (`m04`), frozen vs learned retriever/BM25/top-k (`m05`), parametric vs non-parametric tests (`m08`), or dataset-size scaling (`m09`).

6. **Evaluation beyond one primary task/benchmark (OOD, transfer, or multi-domain) (`7/10`)**
   - Observed in: `m01`, `m02`, `m03`, `m04`, `m05`, `m07`, `m08`.
   - Papers test whether gains carry across distinct tasks, lengths, domains, or shifted test sets (e.g., ImageNet-A/R/C/V2, `NYUd→SUN RGB-D`, Finance/Law/QA, NLU/NLG, binary/multi-class/segmentation).

7. **Bullet-point contributions and/or explicit section roadmap in Introduction (`6/10`)**
   - Observed in: `m01`, `m02`, `m04`, `m06`, `m09`, `m10`.
   - Other papers (`m03`, `m05`, `m07`, `m08`) use concise prose previews instead—both styles appear in top venues.

8. **Concrete hardware, runtime, memory, software-version, or dollar-cost reporting (`6/10`)**
   - Hardware/runtime/memory/API cost: `m01`, `m02`, `m03`, `m04`, `m09` (`5/10`), plus exact Python/R package versions in `m08` (`6/10` total).
   - Efficiency claims are grounded in wall-clock ms/days, VRAM/checkpoint GB, ESS/s, or dated API pricing rather than FLOP counts or parameter counts alone.

9. **Explicit statistical uncertainty, CIs, error bars, or significance tests (`5/10` empirical/software; `2/10` additional conceptual coverage)**
   - Reported on empirical results: `m01` (`±` over 10 runs), `m02` (seed SDs; explains GPT-3 cost limit), `m07` (95% CIs on human vs LLM eval), `m08` (Wilcoxon/McNemar/DeLong/Shapiro–Wilk/Levene), `m09` (94% HDI, LOO-PIT, 4-run ESS/s). Survey/tutorial papers `m06` and `m10` also cover statistical testing and confidence bands.
   - *Observed gap:* Three expensive large-scale papers (`m03`, `m04`, `m05`) omit CIs/SDs in headline tables—so explicitly justify compute constraints if you cannot run multiple seeds.

10. **Human evaluation, qualitative error cases, or fairness/safety/broader-impact checks (`5/10`)**
    - Observed in: `m03` (geographical/demographic fairness + carbon footprint), `m04` (qualitative failure cases + brief env/fairness notes), `m05` (pairwise human eval + qualitative errors + Broader Impact), `m06` (robustness/ethics/bias + 6-criterion human rubric), `m07` (expert chemists vs LLM judge + hard-coded safety checks).

11. **Multiple section orders — no single rigid CS/ML template (`10/10` across 5 layout styles)**
    - `Intro → Background/Related/Problem → Method → Experiments → Limitations/Conclusion`: `m01`, `m02`, `m04` (`3/10`; `m01` defers Related Work to Appendix A; `m02` adds a post-results analysis section).
    - `Intro → Tasks/API/Theory → Case Studies/Examples → Discussion/Conclusion`: `m08`, `m09`, `m10` (`3/10`).
    - `Intro → Methods → Results → Related Work → Discussion → Broader Impact`: `m05` (`1/10`).
    - Extended foundation-model pipeline (`Intro → Related → Data → Method → Implementation → Ablations → Results → Fairness → Carbon → Discussion`): `m03` (`1/10`).
    - Portfolio / survey layouts: `m07` (*Nature* Results-before-Methods + Risk-mitigation) and `m06` (What/Where/How taxonomy + Grand Challenges) (`2/10`).

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Match section order and checklists to your **target venue** (e.g., NeurIPS/ICLR/ICML checklist, IEEE/ACM `acmart`, *Nature* Results-before-Methods, or *PeerJ CS* software walkthrough).
- For empirical ML papers, double-check: matched baseline reruns vs cited prior numbers, FLOPs vs wall-clock/memory reporting, non-parametric tests/CIs when comparing across folds or seeds (avoiding naive paired t-tests on resampled CV), OOD/ablation evidence, static-benchmark contamination risk, and explicit cost/compute justification if seeds are limited.
- Never replace human expert evaluation blindly with an LLM judge on factual/scientific tasks (`m07` shows LLM judges can prefer fluency over correctness).
- **Pre-submission QA:** Even landmark papers in this sample shipped minor table/equation/cross-reference typos (`m05`, `m06`, `m08`, `m09`, `m10`)—run `scripts/audit_draft.py` and verify every number, caption, version string, and equation manually.
