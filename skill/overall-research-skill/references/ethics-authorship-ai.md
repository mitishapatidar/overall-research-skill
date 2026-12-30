# Ethics, Authorship, Contributor Roles, and AI Disclosure

Last verified against official sources: `2026-12-30`.

> Always check the **target venue's latest author instructions** before submission. Policies on AI disclosure, ethics approvals, and authorship evolve frequently and can be stricter at specific journals, conferences, or SIG tracks than the publisher defaults summarized below.

## 1. Authorship Eligibility (ICMJE 4 Criteria)

Under [ICMJE Recommendations](https://www.icmje.org/recommendations/) (Section II.A.1), an individual qualifies as an author only when meeting **all four** conditions (summarized, not verbatim):

1. Substantial contribution to conception/design, **or** data acquisition, analysis, or interpretation.
2. Drafting the manuscript **or** critically reviewing it for important intellectual content.
3. Final approval of the version to be published.
4. Agreement to be accountable for all aspects of the work (including investigating and resolving accuracy or integrity questions).

Contributors who do not meet all four criteria should be listed in **Acknowledgments** (with their consent), not in the author byline.

## 2. Contributor Roles Taxonomy (CRediT — `ANSI/NISO Z39.104-2022`)

Standardized by NISO ([credit.niso.org](https://credit.niso.org/), documentation licensed CC BY 4.0). CRediT records *who contributed what*; it does **not** by itself override a journal's authorship eligibility rules (such as ICMJE).

Use the applicable roles below for each author:

| Role | What It Covers |
| :--- | :--- |
| **Conceptualization** | Formulating overarching research goals and aims |
| **Data Curation** | Annotating metadata, cleaning, and maintaining research data/code for use and reuse |
| **Formal Analysis** | Applying statistical, mathematical, computational, or other formal analysis/synthesis methods |
| **Funding Acquisition** | Securing financial support for the project |
| **Investigation** | Conducting experiments or collecting data/evidence |
| **Methodology** | Designing or developing methods and models |
| **Project Administration** | Coordinating and managing project planning and execution |
| **Resources** | Providing materials, samples, participants, instruments, or compute resources |
| **Software** | Writing, implementing, documenting, or testing code and algorithms |
| **Supervision** | Oversight, leadership, and mentorship of the research activity |
| **Validation** | Independently or internally verifying reproducibility/replication of results and outputs |
| **Visualization** | Preparing figures, charts, and data presentations |
| **Writing – Original Draft** | Writing the initial manuscript draft (including substantive translation) |
| **Writing – Review & Editing** | Critically reviewing, commenting on, or revising drafts pre- or post-publication |

*Attribution: Role names based on CRediT (`ANSI/NISO Z39.104-2022`), © NISO, CC BY 4.0 — original concise descriptions.*

## 3. Publisher & Body AI Disclosure Matrix

All four bodies summarized below agree on two non-negotiable rules: **AI tools cannot be listed as authors or co-authors**, and **human authors remain fully responsible** for accuracy, originality, plagiarism checks, code, figures, and citations.

| Body / Policy | AI as Author? | Substantive Use / Research Use Disclosure | Writing / Grammar-Only Editing | Key Extra Rules |
| :--- | :--- | :--- | :--- | :--- |
| **ICMJE** (Sections II.A.4, IV.A.3.d, V) — [source](https://www.icmje.org/recommendations/) | No | Disclose in **both** cover letter and manuscript: Acknowledgments for writing assistance; Methods for data collection, analysis, or figure generation | Basic spelling/grammar checks do not require extensive disclosure | Do not cite AI as an author or primary source; verify output for bias, errors, and plagiarism (text + images) |
| **COPE** — [source](https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools) | No | Disclose which tool was used and how it was applied (e.g., Methods or Acknowledgments) | Disclose substantive AI text/image generation; confirm journal policy for minor copyediting | Humans stay liable for any ethics breach, legal agreement, or conflict-of-interest disclosure |
| **IEEE** (PSPB Manual §8.2.1.B.10) — [source](https://www.ieee.org/author-center/index.html) | No | Disclose AI-generated text, code, figures, or images in **Acknowledgments**: name the AI system, list affected sections, and describe extent of use; cite AI system in affected sections | Basic editing, spelling, and grammar enhancement generally exempt (disclosure still recommended); avoid running automated grammar tools over the reference list | Check target transaction/conference call for papers for stricter venue-level rules |
| **ACM** (updated Policy on Authorship) — [source](https://www.acm.org/publications/policies/policy-on-authorship) | No | Mandatory detailed disclosure in **Methods** when AI contributes to research design, data selection/generation, code, models, simulations, analysis, validation, or research figures/artifacts | Separate formal disclosure no longer required solely for general writing, grammar, or copyediting assistance | Individual SIGs or conference tracks may still ask for extra endmatter notes; unverified AI hallucinations can trigger rejection or retraction |
| **Other publishers** (e.g., Springer Nature, Elsevier, Taylor & Francis, university theses) | Verify current policy | **Do not guess** — look up the venue's live author guidelines and record requirement before drafting disclosure | Verify current policy | Treat undisclosed substantive AI use as high risk |

## 4. Safe Disclosure Drafting Template (Human Must Edit & Verify)

Insert only **accurate** facts supplied by the human author; never guess tool versions or claim "no AI was used" if AI assisted substantively.

```markdown
### AI Use Disclosure (Verify Against Target Venue Policy)
- **Tool(s) and version/provider:** [INSERT TOOL + VERSION]
- **Where used (sections / artifacts):** [INSERT SECTIONS, CODE, TABLES, OR FIGURES]
- **Purpose and extent of use:** [e.g., outlining, language editing, drafting assistance, code debugging, analysis — describe accurately]
- **Human verification:** All claims, statistics, citations, figures, and code were independently reviewed and verified by the human author(s), who take full responsibility for the final manuscript.
```

## 5. Pre-Submission Ethics & Integrity Checklist

Verify before marking any draft submission-ready:

- [ ] **Plagiarism & attribution:** Every borrowed idea, paraphrase, direct quote, figure, or table has accurate citation (and permission where copyright requires it).
- [ ] **No fabricated artifacts:** All data, results, sample sizes, citations, DOIs, and figures trace to real verified sources; no `[INSERT ...]` or `[VERIFY ...]` markers remain.
- [ ] **Ethics / IRB / consent:** Human-subject studies note IRB/ethics approval or exemption and informed consent; animal studies note institutional approval and welfare protocol; sensitive data is properly de-identified.
- [ ] **Conflicts of interest & funding:** Financial/non-financial competing interests and grant/sponsor roles are explicitly disclosed (or explicitly stated as none).
- [ ] **Data, code, and asset licenses:** Released datasets, models, and third-party assets carry explicit licenses/terms of use (and restricted data access limits are justified).
- [ ] **Privacy & confidentiality:** No confidential peer-review manuscripts, private PII/patient data, unpublished third-party submissions, or secrets/API keys were pasted into unapproved tools or committed to public repos.
