# Section Guide: Abstract

Load this file only when drafting or revising an abstract. Keep the abstract completely self-contained—readers and indexing engines decide whether to read (or reject) the paper from this single block.

## 1. Choose Structured vs. Unstructured Format

| Format | Where It Is Used | Typical Headings / Elements |
| :--- | :--- | :--- |
| **Structured** | Medical/health journals, RCTs, observational studies, systematic reviews (`ICMJE`, `CONSORT 2025`, `PRISMA 2020`, `TRIPOD+AI`) | Background/Objective, Methods, Results, Conclusions *(check venue's exact heading list and word cap—commonly 150–300 words)* |
| **Unstructured (single paragraph)** | Most CS/engineering conferences (`IEEE`, `ACM`), theoretical papers, social sciences, humanities | 4–6 sentences covering problem, gap/insight, approach, key evidence, and bounded takeaway |

*(Always confirm the target venue's word limit, citation restriction—most forbid unreferenced citations—and whether clinical-trial IDs or dataset names belong in the abstract.)*

## 2. Three Original Abstract Blueprints

### Blueprint A — Problem → Gap → Method → Result → Boundary (Empirical / CS / Engineering)
1. **Context & task** (1 sentence): State the problem and why it matters to a specific population or system.
2. **Gap / limitation** (1 sentence): Name the specific constraint in prior approaches that prevents solving it reliably.
3. **Approach** (1–2 sentences): Summarize the proposed study design, model, or method and its core mechanism—without jargon dumps.
4. **Key evidence** (1–2 sentences): Report the primary numeric or qualitative findings (`[INSERT METRIC]`, `[INSERT 95% CI]` / comparator baseline / sample `n`).
5. **Bounded takeaway** (1 sentence): State what the evidence actually supports, plus key scope limit (e.g., dataset/setting tested).

### Blueprint B — Scope → Question → Method → Synthesis → Implication (Reviews & Qualitative)
1. **Context & rationale**: Why this synthesis or inquiry is needed now.
2. **Objective / design**: Exact review type (e.g., PRISMA systematic review, scoping review, narrative survey) or qualitative design (e.g., semi-structured interviews, ethnography).
3. **Sources & corpus**: Databases/date cutoff + included study count (`[INSERT N STUDIES]`) **or** participant count/setting (`[INSERT N PARTICIPANTS]`).
4. **Main synthesis / themes**: Principal pooled finding (with interval/heterogeneity/certainty) **or** core interpretive themes grounded in data.
5. **Implications & limits**: What changes for practice, theory, or future research, bounded by evidence quality.

### Blueprint C — Debate → Thesis → Evidence / Proof → Contribution (Theoretical / Humanities)
1. **Scholarly tension**: Identify the unresolved question, paradox, or competing interpretation in the field.
2. **Central thesis / main result**: State your arguable claim or formal theorem plainly in one sentence.
3. **Method of argument**: Indicate the textual archive, philosophical framework, formal assumptions, or proof strategy.
4. **Payoff**: Explain how the thesis revises existing readings or bounds prior theory, noting where assumptions stop holding.

## 3. Drafting Rules & Guardrails
- **Write the abstract last** (or revise it last) so every claim matches the finished Results/Arguments section.
- **No fabricated numbers**: Keep `[INSERT METRIC]`, `[INSERT N]`, `[INSERT P/CI]` until the author supplies real outputs.
- **No vague hype**: Replace "achieves remarkable/state-of-the-art performance" or "proves conclusively" with exact comparisons, conditions, and scope.
- **Self-contained terms**: Avoid undefined internal acronyms (define on first use only if reused inside the abstract; skip if used once).
- **Zero unverified citations**: Most venues ban `[1]` or `(Author, Year)` in abstracts; refer to concepts generically unless the venue asks for a named prior work.

## 4. Quick Abstract Audit Checklist
- [ ] Word count verified against venue cap.
- [ ] Every quantitative/qualitative claim appears verbatim in the body Results/Analysis.
- [ ] Primary comparator/baseline and sample/corpus size included where applicable.
- [ ] Main scope limitation or assumption reflected rather than overstated.
- [ ] Zero unresolved `[INSERT ...]` / `[VERIFY ...]` markers before final submission.
