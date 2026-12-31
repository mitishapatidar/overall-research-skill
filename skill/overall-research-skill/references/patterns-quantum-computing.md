# Observed Patterns: Quantum Computing Papers (`n = 10` Small Sample)

Last updated: `2026-12-31`.

> **Important disclaimer:** These are **observations from a small sample (`n = 10`)** of peer-reviewed open-access papers across five venues (*Quantum*, *Nature Communications*, *npj Quantum Information*, *PLOS One*, *Entropy*), **not universal rules or a mandatory template**. Treat them as optional checks alongside your target venue's Call for Papers (CFP) and author instructions. Full per-paper extraction and verification logs are stored at `docs/paper-analysis/quantum-computing.md` in the repository root.

Every pattern below appeared in **at least 4 of the 10** papers and is paraphrased in original wording (no copied sentences, figures, or tables).

## Sources Analyzed (`10/10` Full Text Read, `10/10` `VERIFIED`, All CC BY 4.0)
- `p01` — Quetschlich et al. (*Quantum*, 2023): [doi:10.22331/q-2023-07-20-1062](https://doi.org/10.22331/q-2023-07-20-1062)
- `p02` — Higgott & Gidney (*Quantum*, 2025): [doi:10.22331/q-2025-01-20-1600](https://doi.org/10.22331/q-2025-01-20-1600)
- `p03` — Bravo-Prieto et al. (*Quantum*, 2023): [doi:10.22331/q-2023-11-22-1188](https://doi.org/10.22331/q-2023-11-22-1188)
- `p04` — Alexeev et al. (*Nature Communications*, 2025): [doi:10.1038/s41467-025-65836-3](https://doi.org/10.1038/s41467-025-65836-3)
- `p05` — Li et al. (*Nature Communications*, 2025): [doi:10.1038/s41467-025-64738-8](https://doi.org/10.1038/s41467-025-64738-8)
- `p06` — Ruiz et al. (*Nature Communications*, 2025): [doi:10.1038/s41467-025-56298-8](https://doi.org/10.1038/s41467-025-56298-8)
- `p07` — Pennington et al. (*npj Quantum Information*, 2026): [doi:10.1038/s41534-026-01334-8](https://doi.org/10.1038/s41534-026-01334-8)
- `p08` — Lowe et al. (*npj Quantum Information*, 2026): [doi:10.1038/s41534-026-01350-8](https://doi.org/10.1038/s41534-026-01350-8)
- `p09` — Ugail & Howard (*PLOS One*, 2026): [doi:10.1371/journal.pone.0361139](https://doi.org/10.1371/journal.pone.0361139)
- `p10` — Raubitzek et al. (*Entropy*, 2026): [doi:10.3390/e28111237](https://doi.org/10.3390/e28111237)

---

## Observed Writing & Structure Patterns (`≥ 4/10`)

1. **Concrete technical bottleneck defines the gap before pitching the proposal (`10/10`)**
   - Observed in: `p01`, `p02`, `p03`, `p04`, `p05`, `p06`, `p07`, `p08`, `p09`, `p10`.
   - Rather than claiming "little work exists," these introductions pinpoint a specific technical barrier in prior approaches (e.g., single-level suites, separate Dijkstra step, deep FTQC circuits, long-range 2D connectivity, assumed well-conditioned matrices, scalar noise summaries, or hardware-only reviews) and then connect the paper's contribution directly to that barrier.

2. **Future work / outlook ties directly to unresolved bottlenecks shown in the paper (`10/10`)**
   - Observed in: `p01`, `p02`, `p03`, `p04`, `p05`, `p06`, `p07`, `p08`, `p09`, `p10`.
   - Closing sections name concrete next engineering or theoretical steps linked to limits encountered earlier (e.g., parallel streaming decoders, finite-shot noise, non-i.i.d. data, integrated photonics, sector-native solvers, or pre-registered multi-run replications) instead of generic closing remarks.

3. **Early explicit scope boundaries and non-claims (`9/10`)**
   - Observed in: `p02`, `p03`, `p04`, `p05`, `p06`, `p07`, `p08`, `p09`, `p10`.
   - Almost all papers bound what they *do not* claim—such as separating simulation from hardware, heuristics from worst-case proofs, narrative review from PRISMA systematic review, `AI for quantum` from `quantum for AI`, or absence of demonstrated advantage from proof of equivalence.

4. **Limitations live inside relevant technical subsections or appraisal sections—not only in one generic paragraph (`9/10`)**
   - Observed in: `p02`, `p03`, `p04`, `p05`, `p06`, `p07`, `p08`, `p09`, `p10`.
   - Several papers embed caveats right where assumptions bite (e.g., per-section `Key limitations` blocks in the review `p04`, assumption caveats beside complexity tables in `p06`/`p08`, dedicated `Critical Appraisal` in `p10`, or an unresolved deep-circuit stress case logged openly in an appendix in `p09`).

5. **Side-by-side comparison against baselines, theoretical limits, or prior benchmarks (`8/10`)**
   - Observed in: `p02`, `p03`, `p05`, `p06`, `p07`, `p08`, `p09`, `p10`.
   - Claims are anchored against concrete reference points—previous decoder versions, classical solvers, DMRG/exact simulation, idealized theoretical curves, or study-quality rubrics—while stating when comparisons rely on differing error models or assumptions.

6. **Explicit model, noise, and parameter assumptions declared before interpreting outputs (`8/10`)**
   - Observed in: `p02`, `p03`, `p05`, `p06`, `p07`, `p08`, `p09`, `p10`.
   - Authors pin down error channels (e.g., depolarizing vs biased cat-qubit vs graphlike noise), shot/twirl/ZNE settings, convergence tolerances, data-distribution assumptions, or adversary classes before drawing conclusions from plots or theorems.

7. **Uncertainty, variability, or statistical caveats accompany quantitative findings (`8/10`)**
   - Observed in: `p02`, `p03`, `p05`, `p06`, `p07`, `p08`, `p09`, `p10`.
   - Empirical and numerical papers report error bars, parenthetical digit uncertainties, runtime distributions, bootstrap intervals, seed counts, or explicitly state when finite sampling or repeated trials were omitted (and `p10` penalizes reviewed studies that lacked them).

8. **Heavy proofs, algorithmic edge cases, and experimental configs move into `Methods` or `Appendices` (`7/10`)**
   - Observed in: `p02`, `p03`, `p05`, `p06`, `p07`, `p08`, `p09`.
   - Main narratives stay readable by placing full lemmas/proofs, negative-weight handlers, circuit decompositions, optimizer settings, ZNE model-selection rules, or stress cases in dedicated `Methods` or appendix sections.

9. **Public code/data repositories or released tool artifacts accompany empirical/software claims (`7/10`)**
   - Observed in: `p01`, `p02`, `p05`, `p06`, `p07`, `p08`, `p09` *(plus `p10` includes a formal N/A data-availability statement)*.
   - Where new code, benchmarks, or experimental data support results, papers typically link a public GitHub/PyPI/Figshare artifact (note: check target venue double-blind rules before embedding identifying URLs during review).

10. **Summary / trade-off tables organize concepts, parameters, or comparisons (`7/10`)**
    - Observed in: `p02`, `p04`, `p06`, `p07`, `p08`, `p09`, `p10`.
    - Tables concisely cross-compare architectural costs, complexity scaling before/after a theorem, concept mappings, sensitivity checks, or literature appraisal criteria rather than burying dense matrices inside prose.

11. **Explicit competing-interests / conflict-of-interest statements (`6/10`)**
    - Observed in: `p04`, `p05`, `p06`, `p07`, `p08`, `p10`.
    - Journal-format papers explicitly declare whether authors hold commercial affiliations (e.g., quantum hardware/software companies) or none. *(Absence in the arXiv HTML extracts of `p01`–`p03` reflects venue/format differences rather than missing ethics.)*

12. **Section-by-section roadmap paragraph closing the Introduction (`5/10`)**
    - Observed in: `p01`, `p02`, `p04`, `p09`, `p10`.
    - Common in *Quantum*, *PLOS One*, *Entropy*, and long reviews, but **absent** in the four *Nature Communications* / *npj Quantum Information* research articles (`p05`, `p06`, `p07`, `p08`)—showing section signposting depends on venue style rather than field-wide rule.

13. **Observed section-order split (`4/10` vs `3/10` vs `2/10` vs `1/10`) — no single fixed layout**
    - `Intro → Results → Discussion → Methods`: `p05`, `p06`, `p07`, `p08` (**4/10** — all *Nature Communications* / *npj Quantum Information* research articles).
    - `Intro → Background/Methods → Results → Discussion/Conclusion`: `p01`, `p02`, `p09` (`3/10`).
    - Domain-structured review/survey sections: `p04`, `p10` (`2/10`).
    - `Intro → Results → Discussion → Appendices`: `p03` (`1/10`).

---

## How to Use (Optional Guidance, Not a Rigid Checklist)
- Pick a section order that matches your **target venue** (do not force `Results-before-Methods` onto an IEEE/PLOS paper or vice versa).
- When drafting claims, ask: *Did I declare the noise/assumption model, bound what I am not claiming, and tie results to concrete baselines + uncertainty?*
- Never invent hardware metrics, error bars, repo URLs, or citations—use `[INSERT ...]` / `[VERIFY ...]` placeholders until measured or verified.
