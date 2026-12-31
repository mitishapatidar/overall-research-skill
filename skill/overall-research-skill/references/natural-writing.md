# Natural academic writing

Goal: prose that is specific, clear and sounds like its author. This is not a way to beat AI detectors and never a promise about their scores.

## Get the author's material first
- Ask for one or two paragraphs the author wrote themselves, and match sentence length, person (we/I) and vocabulary.
- Ask what they actually did, saw, found surprising and what failed. Use only what they say. Never invent an anecdote, observation or result.

## Revise
- Replace general claims with the number, dataset, condition or citation behind them.
- Say why a choice was made, not only what was done.
- Cut openers that carry no information ("In today's rapidly evolving world").
- Prefer plain verbs: "use" over "leverage", "show" over "underscore".
- Vary sentence and paragraph length where the content calls for it. Do not force lists of three.
- State limitations plainly; hedge once, where the evidence is uncertain.
- Never add typos, odd synonyms or grammar errors to look human. Keep technical terms consistent.

## Keep it honest
- The author reads every sentence and can explain and defend it.
- Follow the venue's or institution's AI-use and disclosure rules (see [ethics-authorship-ai.md](./ethics-authorship-ai.md)). If AI help is prohibited, give feedback instead of writing text.

Run `python skill/overall-research-skill/scripts/style_check.py draft.md` from the repository root (or `python scripts/style_check.py draft.md` from inside the skill folder). Its flags are suggestions, not errors.
