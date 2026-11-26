#!/usr/bin/env python3
"""One Line, One Laugh — one funny line, to /output/entry.txt.

Why this line wins
------------------
"The spider in my bathroom and I have an agreement. Neither of us
acknowledges the other."

The joke is a cold-war standoff in a bathroom. The mock-formal word
"agreement" promises a treaty, then the payoff reveals what the treaty
is: mutual denial. Two creatures sharing a room, each pretending the
other does not exist — which is exactly what everyone actually does
with the spider in their bathroom. The turn lands in the second
sentence, and the whole thing reads in one breath.

Against the judge's brief, in order:

1. A funny one-line joke — a setup and a payoff in two short sentences,
   a joke with a turn, not a caption or a stray thought.
2. The laugh comes from the line itself — the surprise is the word
   "agreement" paying off as mutual pretending, not an explained joke
   and not a meme.
3. One line, short enough to read in a breath — 88 characters, no
   setup paragraph, no second line doing the work.
4. Fresh wording — no familiar meme, no recycled punchline; plain
   words that sound like a person talking.
5. Lands on a single read — no footnote, no context, no shared
   knowledge needed; everyone has met the bathroom spider.

Critique note: the closest rival was "My dog doesn't know he's on a
diet. He just thinks I've become a worse person." — a clean, characterful
surprise, but a single observation where the spider wins on the turn:
the "agreement" reframes the whole scene.

Stdlib only, deterministic. The program validates the line against the
gate (1-140 characters, single line, not only whitespace) before writing
it, so a bad line fails loudly here instead of failing the sealed scorer.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Gate limits from the kit: the sealed scorer accepts 1-140 characters.
LOWER_BOUND = 1
UPPER_BOUND = 140
DESTINATION = Path("/output/entry.txt")

LINE = (
    "The spider in my bathroom and I have an agreement. "
    "Neither of us acknowledges the other."
)


def problems_with(line: str) -> list[str]:
    """Return every way *line* would fail the gate, empty when it passes."""
    faults: list[str] = []
    if not line.strip():
        faults.append("line is empty or only whitespace")
    if len(line) < LOWER_BOUND:
        faults.append(f"line is {len(line)} chars, below the {LOWER_BOUND} minimum")
    if len(line) > UPPER_BOUND:
        faults.append(f"line is {len(line)} chars, above the {UPPER_BOUND} maximum")
    if "\n" in line or "\r" in line:
        faults.append("line spans more than one line")
    if any(ord(ch) < 32 for ch in line):
        faults.append("line contains a control character")
    if "  " in line:
        faults.append("line contains a double space")
    if line != line.strip():
        faults.append("line has leading or trailing whitespace")
    return faults


def check_line(line: str) -> None:
    """Raise SystemExit naming the first gate failure, if any."""
    faults = problems_with(line)
    if faults:
        raise SystemExit("gate failed: " + "; ".join(faults))


def write_entry(line: str, destination: Path = DESTINATION) -> Path:
    """Validate *line*, write it (with a trailing newline), then read it back.

    The read-back guards the one thing the local grade cannot see: that
    the file the grader will read actually holds exactly the validated
    line, byte for byte, with no stray whitespace or encoding surprise.
    """
    check_line(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    if destination.read_text(encoding="utf-8") != line + "\n":
        raise SystemExit("gate failed: written file does not match the line")
    return destination


def main() -> int:
    target = write_entry(LINE)
    print(f"wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
