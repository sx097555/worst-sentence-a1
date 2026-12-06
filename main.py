#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun bounty entry.

Writes the single worst sentence you could hear in a code review to
/output/entry.txt (1-280 chars, one line, UTF-8).

Three candidates were compared against the judge's order (a real
review sentence first, then funniest, then most specific, then
sounds like a person, then freshest angle):

A. "I approved this PR last week, and the only thing that changed
   since is the variable names — which are somehow worse."
   One concrete detail only; the joke is a shrug, not a sting.
B. "Your PR description says 'minor refactor' but the diff touches
   47 files and renames `isValid` to `isValid2`, so I'm going to
   need you to sit down."
   Three concrete details (PR description, 47-file diff, a renamed
   variable) and the recognition laugh every reviewer knows: the
   "minor refactor" that was not minor at all. Picked.
C. "The test you deleted was the only one that caught this bug, and
   it caught it again — in production, at 2 a.m., while you were
   asleep."
   Painful and specific, but one detail fewer than B and the twist
   needs a beat to land; B lands in one breath.

Revision: the closing was split across two string literals, which
read like a trailing afterthought; it is now one continuous sentence
so the punchline ("sit down") lands as the reviewer's final word.
"""

import os

ENTRY = (
    "Your PR description says 'minor refactor' but the diff touches 47 files "
    "and renames `isValid` to `isValid2`, so I'm going to need you to sit down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
