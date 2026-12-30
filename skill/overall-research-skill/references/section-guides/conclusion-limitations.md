# Section Guide: Discussion, Limitations & Conclusion

Load this file only when drafting or revising Discussion, Limitations, Implications, or Conclusion. This is where credibility is earned—overclaiming destroys trust faster than admitting real boundaries.

## 1. Discussion Flow (Move From Specific Findings → Broad Meaning)
1. **Concise synthesis of main findings** (2–3 sentences, plain language—not copied verbatim from Results or Abstract).
2. **Comparison with prior evidence**: Where findings agree, diverge, or refine earlier studies—explaining *plausible* causes for differences (population, design, assumptions, scale) without presenting speculation as fact.
3. **Mechanisms & practical/theoretical meaning**: Carefully separate *observed evidence* from *proposed explanation* ("may reflect…", "consistent with…", rather than "proves…").
4. **Strengths & Limitations** (dedicated subsection strongly recommended—mandatory at venues like NeurIPS and CONSORT/STROBE/PRISMA).
5. **Bounded implications**: Specific takeaways for practitioners, policymakers, or researchers matching the actual evidence strength.

## 2. Categorize Limitations Honestly (Not Token Apologies)

Generic lines like "sample size was small, future work will improve this" tell reviewers nothing. Group limitations by **exact threat type** and state *which conclusion* each limits:

| Limitation Category | Concrete Questions to Address |
| :--- | :--- |
| **Scope / external validity** | Which populations, languages, hardware, datasets, periods, or geographies were **not** tested? |
| **Data & measurement** | Missing data, self-report/recall bias, proxy variables, synthetic data realism, unmeasured confounders, annotation noise |
| **Method / assumptions** | Theoretical assumptions that fail in practice, hyperparameter sensitivity, unverified causality, single-coder bias, protocol deviations |
| **Evaluation & resources** | Single-seed or short follow-up, missing external validation, compute/cost barriers, inability to share restricted data |
| **Societal / ethical risk** *(where relevant)* | Potential misuse, subgroup performance gaps/inequity, privacy exposure, unintended clinical or policy harm |

State the **direction and severity** of bias when known (e.g., likely overestimates effect vs. conservative lower bound)—avoid defensive phrasing.

## 3. Conclusion Blueprint (Short, Bounded, Zero New Evidence)
- **Length**: Usually 1 tight paragraph (or 2 short paragraphs in long journal papers).
- **Do include**:
  1. Direct answer to the research question/thesis stated in Section 1.
  2. Core validated contribution and key takeaway bounded to its tested scope.
  3. 1–3 concrete, falsifiable open questions or next steps tied directly to the stated limitations.
- **Do NOT include**:
  - Brand-new statistics, citations, figures, or arguments absent from the body.
  - Copy-pasting the Abstract word for word.
  - Unbounded promises ("revolutionizes", "solves", "guarantees").

## 4. Quick Closing Check
- [ ] Every takeaway stays inside the evidence scope established in Results.
- [ ] Causal language matches study design (no causal claims from observational/correlational work).
- [ ] Limitations name real threats to validity (not superficial disclaimers) and connect to concrete future work.
- [ ] Zero new results or unverified citations introduced in Conclusion.
