# Evidence-Based Writing, Review, Reproducibility & Figure Rules (CC BY Sources)

Last verified: `2026-12-31`.

Distilled from **four open-access, peer-reviewed *PLOS Computational Biology* articles** (all licensed **Creative Commons Attribution / CC BY**). Written in original concise summaries with full attribution and DOIs.

---

## 1. Structuring Papers — Context–Content–Conclusion (`C–C–C`)

*Adapted from Mensh B, Kording K (2017), "Ten simple rules for structuring papers," PLOS Computational Biology 13(9): e1005619 ([doi:10.1371/journal.pcbi.1005619](https://doi.org/10.1371/journal.pcbi.1005619)), CC BY.*

- **One central contribution (Rule of One)**: Focus the paper on a single primary contribution and communicate it clearly in the title.
- **Write for naive human readers**: Avoid the "curse of knowledge"—define terms and make motivations clear to someone outside your narrow sub-topic.
- **Apply `C–C–C` at every scale** (whole paper, sections, and paragraphs): open with **Context** (what/why), deliver **Content** (how/evidence), close with **Conclusion** (what it means).
- **Avoid zig-zag flow; use parallelism**: Group related ideas together and keep terminology/structures parallel instead of jumping back and forth across topics.
- **Self-contained abstract**: Fit the full `C–C–C` arc inside the abstract itself.
- **Clear Introduction → Results → Discussion chain**: Intro justifies the gap; Results builds an ordered, figure-backed argument (not a raw data dump); Discussion closes the gap, states interpretation limits, and explains field relevance.
- **Prioritize high-leverage elements & early feedback**: Invest heavy time in the **title, abstract, figures, and outline**; test drafts on naive colleagues early to simplify the story.

## 2. Writing Literature Reviews Rigorously

*Adapted from Pautasso M (2013), "Ten Simple Rules for Writing a Literature Review," PLOS Computational Biology 9(7): e1003149 ([doi:10.1371/journal.pcbi.1003149](https://doi.org/10.1371/journal.pcbi.1003149)), CC BY.*

- Define a narrow **topic and target audience** before searching.
- **Search and re-search** systematically; log databases, keywords, and evolving queries.
- **Take structured notes while reading** (bibliographic metadata, methods, findings, critiques) so claims never lose provenance.
- Explicitly choose the **review type** (narrative, historical, scoping, systematic, or meta-analysis).
- Keep scope focused while clarifying broad relevance.
- **Be critical and consistent**: evaluate methodology, highlight contradictions/limitations, and map genuine gaps rather than merely summarizing papers.
- Choose a clear **logical structure** (conceptual, methodological, or chronological).
- Solicit **peer feedback** before submission.
- If citing your own work, evaluate it with the **same objectivity** applied to others.
- Balance **up-to-date studies** with **seminal older work**.

## 3. Computational Reproducibility Rules

*Adapted from Sandve GK, Nekrutenko A, Taylor J, Hovig E (2013), "Ten Simple Rules for Reproducible Computational Research," PLOS Computational Biology 9(10): e1003285 ([doi:10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285)), CC BY.*

1. Track **exact provenance** for every result destined for a paper or presentation.
2. **Avoid manual data edits** (GUI renaming, hand-edited spreadsheets)—script transformations instead.
3. Record or pin **exact versions** of external software/packages.
4. Put all custom scripts under **version control** (Git).
5. Save **intermediate results** in standardized formats for inspection and checkpointing.
6. Fix and record **random seeds** for stochastic analyses/training runs.
7. Store the **raw data behind every plot**, not only exported images.
8. Generate **hierarchical outputs** linking summary stats → intermediates → raw inputs.
9. **Link prose statements directly** to the exact output files/tables that generated them.
10. Share **scripts, runs, and results publicly** (where licensing/privacy permit) for verification.

## 4. Scientific Figure Quality Rules

*Adapted from Rougier NP, Droettboom M, Bourne PE (2014), "Ten Simple Rules for Better Figures," PLOS Computational Biology 10(9): e1003833 ([doi:10.1371/journal.pcbi.1003833](https://doi.org/10.1371/journal.pcbi.1003833)), CC BY.*

- Know your **audience** and isolate **one primary message** per figure.
- Adapt layout/font sizes to the **medium** (journal print column, poster, or projected slide).
- **Captions are mandatory**: explain how to read the graphic and report context/precision not visible in pixels.
- **Do not trust plotting defaults**: tune fonts, ticks, margins, and whitespace intentionally.
- Use **deliberate, colorblind-safe color** (avoid gratuitous rainbow maps; prefer sequential/diverging palettes).
- **Never mislead**: keep axis proportions, baselines, and linear vs. log scales honest.
- Cut **chartjunk** (3D effects, heavy gridlines, redundant borders/decorations).
- **Clarity beats decoration**; label series directly in the plot area when cleaner than forcing eyes back and forth to a separate legend.
