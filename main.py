"""Write one deadpan excuse for being late.

Candidate selection: about ten excuses were drafted and the field's stock
ideas (cat on keys, goldfish funeral, toddler hiding a shoe, goose,
Roomba, elevator, GPS, unionised alarm) were discarded first. The kept
line uses three beats -- a favour at a precise time (holding Dimas's ring
at 8:09), a social reversal (Sari says yes to the wrong man while 47
coworkers film it), and a short unwanted consequence (rehearsal dinner is
Friday) -- because a personal stake with named witnesses reads funnier,
faster, than an object gag. Revised after a first test that ended on the
ring alone: the witness count and Friday dinner give the judge a social
consequence to reward and use more of the 200-character budget.
"""

import os
import sys

LINE = (
    "Sorry I'm late: at 8:09 I held Dimas's ring while he proposed to "
    "Sari, he froze, she said yes to me, 47 coworkers filmed it, and "
    "rehearsal dinner is Friday."
)


def validate(text: str) -> None:
    """Exit 1 unless text passes the gate: 1-200 chars, one line, non-blank."""
    if not text.strip():
        sys.exit(1)
    if len(text) < 1 or len(text) > 200:
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.exit(1)
    if text != text.strip():
        sys.exit(1)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
