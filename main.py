"""One Line Only: The Late-for-Work Excuse Contest -- entry program.

Writes one original one-line excuse for being late to work to
/output/entry.txt, then checks it against the competition gate
(UTF-8 text, 1 to 120 characters, not only whitespace).

The line, picked from five candidates against the judge brief in
RULES.txt and revised twice:

  * C1 parrot -- "my neighbour's parrot learned my alarm sound..."
    dropped: the word "alarm" hands the judge the oversleeping
    routine the brief tells it to discount.
  * C2 piano -- "the piano won the negotiation" -- good twist, but
    the punch is a quip, not a picture.
  * C3 barista -- "forty minutes and a manager" -- relatable, but
    118 chars leaves no slack and the laugh is mild.
  * C5 goose -- "I am not arguing with a goose before coffee" --
    funny, but "before coffee" is a cliche the judge has heard.
  * C4 window -- CHOSEN. A rain-swollen front door is a fresh,
    concrete morning scramble (not traffic, alarm or flat tyre);
    climbing out the window "like a burglar with a laptop bag" is
    the absurd escalation, and the laptop bag is the one concrete
    detail that sells it straight-faced at the office door.

Revision 1 tightened the draft (127 chars, over the cap) to
"the rain swelled my front door shut, so I climbed out the
window like a burglar with a laptop bag." Revision 2 tried
adding "had to" for compulsion, and revision 3 tried swapping
"my" for "the" -- together they landed at 121 chars, over the
cap, so both were reverted: the revision-1 wording stands at
115 of the 120 allowed characters, five chars of slack.

Deterministic: the same bytes are written on every run.
"""

import os
import sys

MAX_CHARS = 120

ENTRY = (
    "Sorry I'm late \u2014 the rain swelled my front door shut, "
    "so I climbed out the window like a burglar with a laptop bag."
)

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def validate(line: str) -> bool:
    """The sealed gate: 1-120 characters, not only whitespace, one line."""
    return (
        bool(line.strip())
        and 1 <= len(line) <= MAX_CHARS
        and "\n" not in line
        and "\r" not in line
    )


def main() -> int:
    if not validate(ENTRY):
        print(
            f"gate failed: entry is {len(ENTRY)} characters",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
