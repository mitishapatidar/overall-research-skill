# Theoretical, Conceptual & Humanities Papers

Last verified against official sources: `2026-12-30`.

> **Copyright rule:** The *MLA Handbook* (9th ed.) and *The Chicago Manual of Style* (18th ed.) are proprietary copyrighted manuals. This file contains **original concise summaries and official links only**—always verify exact punctuation/edge-case rules against the official guide or institution rubric.

## 1. Pick the Paper Type & Style Standard

| Discipline / Paper Type | Core Argument Mode | Common Style Guide | Official Source |
| :--- | :--- | :--- | :--- |
| Theoretical math / CS / formal modeling | Definitions → Assumptions → Lemmas/Theorems → Complete Proofs → Consequences | Venue template (often LaTeX/ACM/IEEE/journal) | Target venue guide |
| Conceptual / position / philosophy / theory-building | Thesis → Conceptual framing → Logical argument → Counterarguments & replies → Implications | APA 7, MLA 9, or Chicago 18 (venue-dependent) | Target venue guide |
| Literature, languages, cultural studies | Close reading / textual evidence → Interpretive thesis → Secondary scholarship | **MLA Handbook (9th ed.)** | [style.mla.org](https://style.mla.org) |
| History, philosophy, arts, religion | Archival/primary-source analysis → Historiographical context → Footnoted argument | **Chicago Manual of Style (18th ed.)** (Notes-Bibliography) | [chicagomanualofstyle.org](https://www.chicagomanualofstyle.org) |

---

## 2. Theoretical & Formal Papers (Structure & Rigor)

- **Scope & motivation**: Define the exact problem, why existing definitions/bounds/frameworks fall short, and state the main theoretical contribution(s) precisely.
- **Notation & preliminaries**: Define every symbol, space, quantifier, and assumption **before** using it; avoid reusing the same symbol for different objects.
- **Explicit assumptions**: List all hypotheses/assumptions required for each theorem, proposition, or lemma (aligned with reproducibility expectations such as the NeurIPS checklist's theory items).
- **Proof completeness**: Every step must follow logically or cite a verified theorem/lemma. Do **not** skip hard steps with vague phrases like "obviously" or "trivially" unless genuinely immediate—if a step is unverified or left to the human author, insert `[VERIFY PROOF STEP]`.
- **Tightness & limitations**: Note when bounds are not known to be tight, where assumptions break down, and include counterexamples or edge cases if relevant.

---

## 3. Conceptual / Humanities Argument Structure

Unlike IMRaD, humanities and conceptual papers are driven by a **defensible interpretive or analytical thesis**, not a lab experiment:

1. **Introduction**: Context, scholarly debate/tension, clear research question or interpretive problem, and an explicit, arguable thesis (not a descriptive topic announcement).
2. **Conceptual / Historiographical Framing**: Define key terms and situate the thesis in relation to primary texts and major secondary scholars (showing *agreement, refinement, or disagreement*, not merely listing sources).
3. **Argumentative Body Sections**: Each section advances one claim tied to primary evidence (textual quotes, archival records, legal texts, philosophical premises) plus analysis explaining *how* the evidence supports the claim.
4. **Objections / Counterarguments**: Steelman the strongest competing interpretation or limitation and answer it directly with evidence or reasoning.
5. **Conclusion**: Synthesize what the thesis changes in the field's understanding, scope limits, and open questions—without introducing unargued brand-new evidence.

---

## 4. MLA 9th Edition — Key Formatting Summary

Official portal: [style.mla.org](https://style.mla.org) (verify institution/instructor overrides).

- **Page setup**: 1-inch margins; legible 12-pt font (e.g., Times New Roman); double-spaced throughout (including block quotes and Works Cited); 0.5-inch first-line paragraph indent.
- **Header & title**: Running header top-right with `LastName PageNumber` (0.5 in from top). Normally **no separate title page**—flush-left block on page 1 (Author, Instructor, Course, Date), followed by centered title (plain text, no bold/underline/all-caps).
- **In-text citations**: Author–page with **no comma**: `(Rao 45)`; if author is named in the sentence, use `(45)`.
- **Works Cited**: New page at the end, alphabetized by author surname, 0.5-inch hanging indent. Build entries using MLA's 9 Core Elements framework (Author, Title of source, Title of container, Other contributors, Version, Number, Publisher, Publication date, Location).

---

## 5. Chicago 18th Edition (Notes–Bibliography) — Key Formatting Summary

Official portal: [chicagomanualofstyle.org](https://www.chicagomanualofstyle.org).

- **Page setup**: 1-inch margins; legible 11- or 12-pt font; double-spaced main text; single-spaced block quotes, footnotes/endnotes, and bibliography entries. Major papers/theses commonly include a title page (confirm rubric).
- **Notes (Footnotes or Endnotes)**: Superscript note marker in text → full publication details on **first note** → shortened form (`LastName, Short Title, Page`) on subsequent notes. Chicago 18 **strongly discourages `ibid.`**; use the shortened note form even for consecutive citations of the same source.
- **Bibliography**: New page titled `Bibliography`, alphabetized by author surname, hanging indents.
- **Notable 18th-edition updates to watch**:
  - **No place of publication** required for books (omit publisher city).
  - Updated author truncation limits (verify exact count in official Chicago 18 rules before finalizing long multi-author lists).
  - Includes explicit guidance on citing AI-generated outputs (tool/prompt details—also check target venue disclosure rules in [ethics-authorship-ai.md](./ethics-authorship-ai.md)).

---

## 6. Anti-Fabrication Guardrails (Theory & Humanities)
- **Never invent direct quotations**, page numbers, archive box/folio identifiers, manuscript dates, or citations—use `[INSERT QUOTE]` and `[VERIFY PAGE]`.
- **Never invent a proof step** or claim a theorem holds when a lemma is unproven—flag `[VERIFY PROOF STEP]`.
- **Keep interpretive claims calibrated**: Distinguish what a primary text *literally states* from *your interpretation* and from *prior scholars' readings*.
