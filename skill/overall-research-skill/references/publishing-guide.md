# When, Where & How to Publish a Research Paper

Last verified against official sources: `2026-12-31`.

Use this guide at **Gate 6** (or early in Gate 1 when picking a target venue). Never guess submission deadlines, page limits, acceptance rates, or Article Processing Charges (APCs)—always confirm them on the target venue's live official website or Call for Papers (CFP).

---

## 1. WHEN to Publish (Readiness & Venue Timing)

Submit only when **all** of these hold:
- Experiments, analysis, or textual arguments are complete—**zero** `[INSERT ...]` or `[VERIFY ...]` markers remain.
- Every cited work passes `scripts/verify_citations.py` **and** was actually read to verify it supports your claim.
- Reporting-guideline checklist, limitations, ethics/IRB approvals, conflicts of interest, funding, data/code availability, and AI disclosure are complete.
- All co-authors have approved the final version (per [ethics-authorship-ai.md](./ethics-authorship-ai.md)).

### Preprint vs. Conference vs. Journal

| Venue Type | Typical Role | Timing & Rule to Know |
| :--- | :--- | :--- |
| **Preprint** (`arXiv`, `bioRxiv`, `medRxiv`, `OSF Preprints`) | Rapid public sharing **before** peer review (gets a citable timestamp/DOI) | Not peer-reviewed. Under [ICMJE guidance](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/overlapping-publications.html), posting a preprint is generally not considered prior publication—**always check the target journal's policy first** and disclose the preprint link/DOI at submission. |
| **Peer-reviewed conference** | Primary publication venue in many CS/AI/engineering fields | Fixed CFP deadlines (check official site). Double-blind venues require anonymizing text, acknowledgments, repo links, and PDF metadata. |
| **Peer-reviewed journal** | Primary venue in medicine, natural/social sciences, humanities, and extended CS work | Rolling submissions (no single annual deadline); longer review cycles, often with revise-and-resubmit rounds. |

### Non-Negotiable Ethics Rule: One Venue at a Time
- **Never submit the same manuscript simultaneously** to two journals (or two archival conferences with overlapping exclusivity rules)—even if it is already posted as a preprint.
- Wait for a formal rejection (or written confirmation of withdrawal) from Venue A before submitting to Venue B.

---

## 2. WHERE to Publish (Trusted Indexes & Predatory-Venue Checks)

Predatory journals and fake conferences charge fees without genuine peer review or reputable indexing. Check **every** unfamiliar venue before submitting or paying anything:

| Check / Tool | What It Verifies | Official URL |
| :--- | :--- | :--- |
| **Think. Check. Submit.** | Checklist to verify whether a journal or book publisher is trustworthy | https://thinkchecksubmit.org/ |
| **Think. Check. Attend.** | Checklist & Conference Checker to verify whether a conference is legitimate | https://www.thinkcheckattend.org/ |
| **DOAJ** *(Directory of Open Access Journals)* | Curated index of peer-reviewed open-access journals; filter by **no APC (Diamond OA)** vs. paid APC | https://doaj.org/ |
| **DBLP** | Computer science bibliography indexing established CS conferences & journals | https://dblp.org/ |
| **CORE Conference Portal** | Computing conference listings and community rankings (check edition year & criteria) | https://www.core.edu.au/ |
| **Open Policy Finder** *(formerly Sherpa Romeo, Jisc)* | Publisher copyright rules, allowed self-archiving versions (preprint/accepted/published), embargo periods, and funder OA compliance | https://openpolicyfinder.jisc.ac.uk |
| **arXiv** | Preprints in CS, math, physics, quantitative biology, etc. | https://arxiv.org |
| **bioRxiv** / **medRxiv** | Preprints in life sciences (`bioRxiv`) and health/medical sciences (`medRxiv`) | https://www.biorxiv.org / https://www.medrxiv.org |
| **OSF Preprints** | Cross-disciplinary open preprints, preregistration, and project spaces | https://osf.io/preprints |

### Quick Red Flags (Stop & Verify If Seen)
- Unsolicited emails flattering your work and promising "guaranteed acceptance" or "24–48 hour peer review."
- Hidden or surprise publication fees (APC / registration fees) not disclosed clearly up front.
- Unverifiable editorial board members, fake/mimicked journal names, or unverifiable indexing claims (verify directly inside `DOAJ`, `DBLP`, or PubMed—never trust a badge on the journal's own site alone).

---

## 3. HOW to Publish (Step-by-Step)

1. **Create your persistent author ID:** Register a free **[ORCID iD](https://orcid.org)** so your name stays disambiguated across papers, datasets, and code.
2. **Shortlist 2–3 fitting venues:** Match scope, audience, paper type, review timeline, open-access/APC budget (check **Diamond OA** or fee waivers in `DOAJ`), and copyright rules in **Open Policy Finder**.
3. **Prepare the submission package:**
   - Format strictly inside the venue's official template (do not alter locked margins/fonts).
   - Run `scripts/audit_draft.py` and `scripts/verify_citations.py`.
   - Prepare a **cover letter** using [cover-letter-template.md](../assets/cover-letter-template.md) (required by most journals; usually optional/omitted at double-blind CS conferences).
   - Gather disclosures: ethics/IRB, funding, COI, CRediT roles, AI disclosure, preprint DOI (if any), and data/code repository links.
4. **Archive code & data cleanly (free DOI):** Freeze a release on **[Zenodo](https://zenodo.org)** (free archiving up to 50 GB/record per official documentation, GitHub-linked DOIs) or **[OSF](https://osf.io)**, link to ORCID, and strip any secrets/PII first.
5. **Submit via the venue's official portal:** Common systems include Editorial Manager, ScholarOne, OpenReview, or EasyChair (use only the URL linked from the official journal/CFP page).
6. **Handle the decision:**
   - **Desk reject:** Editor rejects before peer review (usually scope/format/fit mismatch or missing mandatory items)—fix root issues before submitting to your #2 venue.
   - **Major / Minor revision (or Rebuttal):** Address **every** reviewer point politely, honestly, and with evidence using [response-to-reviewers-template.md](../assets/response-to-reviewers-template.md). If you disagree with a comment, explain why calmly with data or citations.
   - **Reject:** Save the valid criticisms, improve the manuscript genuinely, re-format for Venue #2 (one venue at a time).
   - **Accept → Camera-ready:** Apply final formatting fixes, check proofs carefully, sign copyright transfer or OA license (read self-archiving rights!), confirm final **DOI**, and update any linked preprint record with the published citation.
