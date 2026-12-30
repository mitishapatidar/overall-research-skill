# Section Guide: Introduction

Load this file only when drafting or revising the Introduction. A strong Introduction convinces a skeptical reader of three things before they ever see a formula or table: **the problem matters**, **a real gap exists**, and **your work addresses that gap credibly**.

## 1. Plan Backwards Before Writing Forwards

Answer these four questions on paper *first*—then write paragraphs in forward reader order:

1. **What exact claim or finding will the paper prove/support?** (From Results / Main Theorem / Thesis.)
2. **What is the narrowest, sharpest gap that makes that claim necessary?** (Not "little work exists," but *why* existing approaches fail on a specific condition, population, assumption, or textual question.)
3. **What core mechanism, study design, or interpretive lens enables your answer?**
4. **Who actually cares about this problem, and under what concrete scenario?**

Planning backwards prevents introducing broad textbook history that never connects to your actual contribution.

## 2. Four Opening Strategies (Pick One)

| Strategy | Best For | Opening Move |
| :--- | :--- | :--- |
| **Scenario / stakes first** | Applied science, health, policy, systems | Lead with a concrete real-world cost, decision, or failure mode, then narrow to the research task |
| **Task / phenomenon first** | Empirical science, ML/engineering benchmarks | Define the core task/phenomenon precisely in 1–2 sentences, then note why it matters downstream |
| **Bottleneck / puzzle first** | Tight page-limit conferences, theoretical notes | Open directly with a surprising observation, contradiction, or unresolved theoretical paradox |
| **Scholarly debate first** | Humanities, qualitative, conceptual papers | Frame two competing interpretations or assumptions in the literature, then locate the unanswered question |

## 3. Framing the Gap Fairly (Without Straw-Manning)

Use one of three gap patterns based on what your verified sources actually show:

- **Limitation in existing approaches** *(established problem)*: Acknowledge what current methods accomplish, pinpoint the exact condition where they break down (bias, missing confounders, cost, violated assumption, unexamined context), and cite primary papers verifying that limitation (`[VERIFY CITATION]`).
- **Evidence conflict or translation gap** *(reviews, social/clinical sciences)*: Point out divergent findings across populations, designs, or settings, explaining why existing syntheses leave the question unresolved.
- **New setting / unaddressed question** *(emerging task or archival discovery)*: Explain clearly why established tools cannot be transferred unchanged without losing validity or missing key constraints.

Never claim "nobody has studied X" unless backed by a documented systematic search; prefer precise, bounded wording ("within the reviewed studies…", "under resource-constrained settings…").

## 4. Paragraph-by-Paragraph Spine

A clean 4-to-6-paragraph Introduction follows this arc (adapt length to venue limits):

1. **Context & stakes**: What problem/phenomenon is under study and why it matters.
2. **Current knowledge / approaches**: Concise summary of how the field currently addresses it (citing key verified sources).
3. **Specific gap / tension**: What remains broken, contested, or unverified—and why fixing it is non-trivial.
4. **This paper's approach / thesis**: High-level design, study protocol, or interpretive thesis, explicitly tied back to the gap in paragraph 3. *(Optional: reference an overview/teaser figure if present.)*
5. **Summary of contributions (1–4 tight bullets)**: Verifiable, falsifiable statements (method/design, dataset/corpus, theoretical result, empirical evaluation, or synthesis), **each tied to a later section or table**—never restate generic goals.
6. **Optional roadmap sentence** *(longer journal papers / theses only; skip in tight 4–8 page conferences)*.

## 5. Common Introduction Anti-Patterns
- **Textbook throat-clearing**: Spending half a page explaining "AI is transforming the world" or "health is important."
- **Contribution inflation**: Claiming "first ever", "novel", "generalizable", or "clinically ready" when only tested on one cohort, benchmark, or archive.
- **Laundry-list literature dump**: Dumping 15 unrelated citations instead of saving granular comparisons for Related Work.
- **Unanchored preview numbers**: Dropping results in the Introduction that do not match the exact conditions in Results.
- **Missing design signal**: Hiding whether the paper is an RCT, observational study, scoping review, benchmark paper, or conceptual essay until Section 3.

## 6. Quick Introduction Check
- [ ] Every paragraph has one clear job mapping back to the gap → contribution chain.
- [ ] Claims about prior work are fair, specific, and linked to verified citations.
- [ ] Each bulleted contribution points to real evidence/proof later in the draft (no vaporware bullets).
- [ ] Study design / paper type and main scope boundaries are clear before Section 2.
