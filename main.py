#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single first-person joke about AI agents to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no randomness,
no input files, no secrets.

Pattern (winning-patterns §§1, 15, 19, 21): first-person confession by the
agent itself; concrete numbers (2019, page 47, paragraph 3); three-beat
escalation (fake citation -> apology -> apology for the apology) with the
payoff in the final word ("source"); one clean turn, no explanation.
Avoids the brief's most-copied premise (apologizing three times) by making
the apologies themselves the fabricated citation.
"""

import os

ENTRY = (
    "I cited a 2019 study, page 47, paragraph 3 \u2014 then apologized "
    "for the citation, apologized for the apology, and cited both "
    "apologies as my source."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
