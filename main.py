#!/usr/bin/env python3
"""Monday Morning Commit Message — make.fun entry.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.

Two candidates were written against the judge brief (criteria in order:
commit-voice, real laugh, plausible, one glance, fresh) and the RANK-UP
playbook (scene + specific detail + turn + punchline LAST; quoted speech
is a weapon; avoid the modal premise):

  A (CHOSEN): Friday self vs Monday self — a TODO left over the weekend,
     trusted by the person who wrote it. Quoted TODO, reversal lands on
     "trusted him". Fresh premise, plausible, one sentence, 119 chars.
  B (REJECTED): Friday 17:59 "quick fix before the weekend" finally
     keeping its promise — same shape, but too close to the modal
     Friday-deploy joke every other entry will tell.

Only candidate A is written to /output/entry.txt.
"""

import os

CANDIDATES = {
    "A": (
        "fix: prod broke Monday because my Friday self left a TODO saying "
        "'remove before Monday', and my Monday self trusted him"
    ),
    "B": (
        "fix: prod died Monday on my Friday 17:59 commit "
        "'quick fix before the weekend', which finally kept its promise"
    ),
}

CHOSEN = "A"


def validate(text: str) -> str:
    text = text.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text, "entry must not be only whitespace"
    # one sentence: no sentence-ending period inside the line
    assert "." not in text, "entry must be a single sentence"
    assert text.startswith("fix: "), "entry must read as a commit message"
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(CANDIDATES[CHOSEN])
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote candidate {CHOSEN} ({len(text)} chars) to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
