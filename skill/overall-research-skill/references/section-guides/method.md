# Section Guide: Method / Approach / Study Design

Load this file only when drafting or revising Methods, Methodology, System Design, Research Design, or Theoretical Setup. Write this section so a knowledgeable peer **could independently verify, critique, or reproduce the work** from the text (plus linked code/protocols/appendices).

## 1. Pick the Matching Framing by Paper Type

| Paper Type | Primary Goal of This Section | Must-Cover Blocks |
| :--- | :--- | :--- |
| **Empirical / Clinical / Observational** | Reproducible protocol + bias control | Design, setting/dates, eligibility/sampling, interventions/exposures, outcomes/instruments, sample-size rationale, randomization/blinding or confounding control, statistical plan, ethics/consent, AI in research |
| **Systematic / Scoping Review** | Auditable search & synthesis | Databases + **last-search dates**, full query strings, eligibility, screening/extraction process & independence, risk-of-bias tool, effect measure/synthesis/sensitivity plan, protocol/registration |
| **Qualitative / Mixed Methods** | Methodological integrity & transparency | Approach/paradigm, reflexivity/positionality, setting/recruitment, interview/collection guide, coding/analysis process, trustworthiness checks; *(mixed: sequence + explicit integration step)* |
| **CS / Engineering / ML Systems** | Clear architecture + fair setup | Formal problem formulation & notation, overview, module-by-module design, loss/objective/algorithm, compute/complexity notes, AI/LLM role in data/code/models |
| **Theoretical / Formal** | Complete, sound derivations | Definitions, symbol table (optional), explicit assumptions/hypotheses, lemmas/theorems, complete proofs (or pointer to appendix proof) |

*(Cross-check exact checklist items in the matching `references/paper-types-*.md` file.)*

## 2. Start With a 1-Paragraph Overview (+ Diagram When Helpful)
Before diving into subsections, orient the reader:
- Restate inputs, outputs, and high-level goal in plain language.
- Outline the main stages/components **using the exact same names** as the upcoming subsections and overview figure labels.
- Reference the matching overview diagram or flow chart (e.g., system architecture, CONSORT/PRISMA flow, mixed-methods procedural diagram).

## 3. The Component Triad (For Every Key Module or Method Choice)
Whenever presenting a technical module, analytical choice, or experimental design block, cover **all three elements**—otherwise the section reads like an arbitrary list of patches:

1. **Purpose / Motivation**: What specific failure mode, confounder, constraint, or gap from Section 1/2 forces this component to exist?
2. **Exact Specification**: How it works mathematically, procedurally, or operationally—inputs, outputs, parameters, transformations, decision rules, or equations with every symbol defined before use.
3. **Rationale / Trade-off**: Why this design was preferred over the obvious simpler alternative (what accuracy, validity, bias, interpretability, or cost advantage it provides—and what assumption or limit it introduces).

## 4. Three-Level Readability Check
1. **Logic level**: Do subsections progress in execution order (data → prep → core method → evaluation/stats) with zero forward-reference surprises?
2. **Notation / term level**: Does every symbol, variable, dataset name, and acronym mean **one** thing everywhere? Avoid reusing the same letter for two different concepts.
3. **Reproducibility level**: Could a peer re-run it without guessing thresholds, random seeds, software versions, inclusion rules, missing-data handling, or prompts? Where details are missing from user notes, insert `[INSERT PARAM]` / `[INSERT SOFTWARE]` / `[INSERT APPROVAL ID]`—never invent defaults.

## 5. Ethics, AI & Implementation Placement
- Place **AI/LLM usage inside research conduct** (synthetic data, screening automation, extraction, code generation, analysis, figure generation) here inside Methods—check publisher-specific placement rules in [ethics-authorship-ai.md](../ethics-authorship-ai.md).
- Keep granular tuning grids, hyperparameters, software versions, hardware specs, and full search strings in a clean **Implementation Details** subsection (or appendix if page-limited).

## 6. Quick Method Check
- [ ] Written as a coherent design (not "we tried X, it failed, then bolted on Y").
- [ ] Every key module covers motivation, exact specification, and trade-off/advantage.
- [ ] All symbols, units, sample sizes, and abbreviations defined before reuse.
- [ ] Zero fabricated parameters, seed counts, IRB numbers, or query dates.
