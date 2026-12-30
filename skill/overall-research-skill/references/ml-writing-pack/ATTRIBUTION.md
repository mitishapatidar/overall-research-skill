# Third-Party Attribution & License Notice (`ml-writing-pack/`)

All 36 Markdown reference files inside this folder are adapted in English from:

- **Source repository:** [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) (pinned commit: `77e7c2c1ba06f7d71844873147665437a03aac1b`)
- **Upstream license:** **MIT License** — `Copyright (c) 2026 Master-cai` (full license text preserved in [LICENSE](./LICENSE))
- **Original methodology credit:** Most writing knowledge and methodology in the upstream repository comes from **Prof. Peng Sida's** open study notes:
  - Open repository: https://github.com/pengsida/learning_research
  - Study notes: https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e

## Changes Made During Integration

1. **English-only pack:** `README_zh.md` and Chinese characters in upstream `README.md` were not imported; all 36 files inside `ml-writing-pack/` were verified to contain `0` CJK characters.
2. **Excluded files:**
   - `research-paper-writing/references/does-my-writing-flow-source.md` — excluded because upstream notes describe it as extracted from a PDF without stating that PDF's copyright/license (paragraph flow is covered instead by our original [paragraph-flow.md](../section-guides/paragraph-flow.md)).
   - Upstream `SKILL.md` and `agents/openai.yaml` — not imported so `overall-research-skill/SKILL.md` stays the single unified entry point without conflicting skill metadata.
3. **Path & formatting updates:**
   - Internal paths `references/examples/` updated to `references/ml-writing-pack/examples/`.
   - Normalized line endings to LF (`\n`).
   - Fixed heading typo `# Paper Review (Paper Rview)` → `# Paper Review` in `paper-review.md`.

## Usage Rule

These files focus primarily on **ML / CV / NLP** paper writing patterns. Load **only the single guide or micro-example** matching the current section (start from [examples/index.md](./examples/index.md) for examples). Always pair them with `overall-research-skill`'s anti-fabrication, citation-verification, ethics/AI-disclosure, and venue-checklist rules.
