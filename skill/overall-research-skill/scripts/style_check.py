#!/usr/bin/env python3
"""Flag stock phrases and very long sentences. Editing hints only, not an AI detector."""
from __future__ import annotations

import re
import sys
from pathlib import Path

PHRASES = [
    r"delv(?:e|es|ing)", r"in today's (?:\w+[ -]){0,3}world", r"plays? a (?:crucial|pivotal|vital) role",
    r"it is (?:important|worth) (?:to note|noting)", r"(?:rich )?tapestry", r"leverag(?:e|es|ing)",
    r"underscor(?:e|es|ing)", r"paradigm shift", r"ever-evolving", r"a testament to", r"seamless(?:ly)?",
]
PATTERN = re.compile(r"\b(?:" + "|".join(PHRASES) + r")\b", re.IGNORECASE)
MAX_WORDS = 40


def check(text: str) -> list[str]:
    text = text.replace("\u2019", "'")
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.DOTALL)
    hints = []
    for number, line in enumerate(text.splitlines(), 1):
        if re.match(r"#{1,6}\s*(?:references|bibliography)\b", line, re.IGNORECASE):
            break
        hints += [f"line {number}: stock phrase '{m.group(0)}'" for m in PATTERN.finditer(line)]
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            if not sentence.startswith("|") and len(sentence.split()) > MAX_WORDS:
                hints.append(f"line {number}: sentence over {MAX_WORDS} words")
    return hints


def main(argv: list[str]) -> int:
    if len(argv) != 1 or not Path(argv[0]).is_file():
        print("usage: style_check.py DRAFT", file=sys.stderr)
        return 2
    hints = check(Path(argv[0]).read_text(encoding="utf-8-sig"))
    print("\n".join(hints) if hints else "No stock phrases or very long sentences found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
