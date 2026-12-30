# Citation Styles & Output Formatting (Markdown, LaTeX, DOCX)

Last verified against official sources: `2026-12-30`.

Use this guide in Gate 6 (and during Gate 3 outline setup) to match the target venue's citation format and deliverable file type cleanly.

## 1. Citation Style Quick Comparison Matrix

| Style | Common Fields | In-Text Format | Reference List Ordering | Key Watch-Out |
| :--- | :--- | :--- | :--- | :--- |
| **IEEE** | Engineering, CS, electronics | Numbered square brackets `[1]`, `[2]–[4]` inside punctuation | **Order of first appearance** (not alphabetical) | Reuse the exact first-assigned number for repeat cites; abbreviate journal names per IEEE style |
| **ACM (`ACM-Reference-Format`)** | Computing, HCI, SIG proceedings | Numbered (default on most SIGs) or author–year (check venue option) | Per `ACM-Reference-Format.bst` | Include DOIs/URLs cleanly; avoid altering `acmart` formatting |
| **APA 7** | Psychology, education, social sciences | Author–year `(Smith, 2024)` / `(Smith, 2024, p. 12)` | Alphabetical by first author surname | Include DOIs as `https://doi.org/...` when available; hanging indent |
| **NLM / Vancouver** | Medicine, biomedical journals (ICMJE) | Numbered (superscript or brackets; journal-specific) | Order of first appearance | Verify journal-specific punctuation rules against official instructions |
| **MLA 9** | Literature, languages, cultural studies | Author–page, **no comma**: `(Rao 45)` | Alphabetical (`Works Cited`) | 9 Core Elements; normally no separate title page |
| **Chicago 18 (Notes–Bib)** | History, philosophy, arts, religion | Superscript note number → full first note, shortened later notes | Alphabetical (`Bibliography`) | Omit publisher city for books; **avoid `ibid.`** (use shortened form) |

*Note: Never mix two citation styles in one manuscript. When a venue specifies a custom style or CSL file, follow the venue rule over generic defaults.*

---

## 2. BibTeX / `.bib` Integrity Rules

- **Verify every entry from a primary source** (DOI / Crossref / publisher page / arXiv / PubMed / Consensus). Never invent authors, volume, issue, page numbers, or DOIs.
- **Stable citation keys**: e.g., `lastnameYearKeyword` (lowercase ASCII, no spaces: `page2021prisma`).
- **Protect capitalization** in `.bib` titles only for acronyms, proper nouns, and method names (e.g., `{PRISMA} 2020`, `{BERT}`, `{DNA}`), because BibTeX styles often lowercase titles automatically.
- **Flag incomplete entries explicitly** with a note/comment (`% [VERIFY: DOI/pages]`) rather than leaving guessed fields silently.
- **Zero unused/orphan keys**: Run the deterministic citation check script (`scripts/audit_draft.py`) to confirm every `\cite{...}` / `[@key]` maps to a real `.bib` key and list uncited `.bib` entries.

---

## 3. Output Format Workflows

### A. Markdown (`.md`) — Best for Drafting & Reviews
- Store metadata cleanly in YAML frontmatter (`title`, `author`, `date`, `bibliography`, `csl`).
- Use Pandoc-compatible citations (`[@page2021prisma]`, `[@smith2024; @jones2025]`) so the same draft converts cleanly to DOCX, PDF, or LaTeX later.
- Keep `# References` (or venue heading) at the end; Pandoc `--citeproc` appends the formatted reference list there.
- Keep figures in a relative subfolder (e.g., `figures/`) with descriptive captions and alt text.

### B. LaTeX (`.tex` + `.bib`) — Best for IEEE, ACM, Math & CS Conferences
- **Use official venue class files** — do **not** invent custom margins, font sizes, or `\vspace` hacks to game page limits (risks desk rejection, especially in ACM TAPS and IEEE Xplore).
  - ACM: `\documentclass[sigconf]{acmart}` (or `[sigconf,manuscript]` for single-column review) + `\bibliographystyle{ACM-Reference-Format}` + `\bibliography{references}`
  - IEEE: Official `IEEEtran` conference/journal class from IEEE Author Center + `\bibliographystyle{IEEEtran}`
- **Cross-references**: Use `\label{...}` and `\ref{...}` (or `cleveref`) instead of hardcoding "Section 3" or "Table 2".
- **Compilation check**: Verify clean compilation (`latexmk -pdf main.tex` or `pdflatex` → `bibtex` → `pdflatex` → `pdflatex`) with zero undefined citations (`Citation '...' undefined`) or missing `\ref` warnings (`??`).

### C. DOCX / Word — Official Pandoc Workflow
Per the [Pandoc User's Guide](https://pandoc.org/MANUAL.html), use Pandoc's built-in `--citeproc` engine (not the deprecated external `pandoc-citeproc` filter):

```bash
pandoc input.md \
  --citeproc \
  --bibliography=references.bib \
  --csl=style.csl \
  --reference-doc=custom-reference.docx \
  -o output.docx
```

- **CSL style files** (e.g., `apa.csl`, `ieee.csl`, `chicago-notes-bibliography.csl`): Download from the official [Zotero Style Repository](https://www.zotero.org/styles).
- **Custom styling (`--reference-doc`)**:
  1. Generate a baseline template: `pandoc --print-default-data-file reference.docx > custom-reference.docx`
  2. Open in Microsoft Word or LibreOffice Writer and adjust styles (*Normal*, *Heading 1/2*, *Body Text*, *Bibliography*)—**do not delete built-in style names**, because Pandoc maps elements by those names.
  3. Pass `--reference-doc=custom-reference.docx` on export.
- **Locked publisher Word templates** (e.g., official IEEE/ACM Word templates): Paste/apply styles inside the official publisher `.docx` rather than overriding layout with a generic Pandoc export.
- **Manual visual check**: Open the resulting `.docx` in Word/LibreOffice to verify margins, page breaks, equations, tables, figure resolution, hanging indents, and headers/footers before submission.

---

## 4. Literature Search & Verification Sources (Optional Tooling)

This skill works with **any AI agent**, whether or not external plugins are connected:
- **User-supplied sources**: PDFs, `.bib` files, exported CSVs, reading notes (highest priority ground truth).
- **Free, no-key scholarly APIs** (when network tools are available):
  - **OpenAlex**: `https://api.openalex.org` (docs: [docs.openalex.org](https://docs.openalex.org/))
  - **Crossref**: `https://api.crossref.org` (docs: [CrossRef/rest-api-doc](https://github.com/CrossRef/rest-api-doc); optional `mailto` for Polite Pool)
  - **Europe PMC**: `https://www.ebi.ac.uk/europepmc/webservices/rest` (docs: [europepmc.org/RestfulWebService](https://europepmc.org/RestfulWebService))
  - **arXiv**: `https://export.arxiv.org/api/query` (docs: [info.arxiv.org/help/api](https://info.arxiv.org/help/api/index.html); polite ~3s pacing)
  - *(Do **not** scrape Google Scholar or bypass anti-bot/CAPTCHA gates; Google Scholar has no official free public API.)*
- **Optional Consensus MCP / REST API** (for semantic scholarly search across peer-reviewed literature):
  - Hosted MCP endpoint: `https://mcp.consensus.app/mcp` (OAuth login; docs at [docs.consensus.app/consensus-mcp](https://docs.consensus.app/consensus-mcp))
  - REST API: `https://api.consensus.app/v1/search` with `x-api-key: $CONSENSUS_API_KEY` (never commit API keys to Git!)
  - Even when using Consensus or any search tool, **verify key quotes, statistics, and metadata directly against the primary paper** before making strong claims.
