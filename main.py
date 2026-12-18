"""The Pillow's Alibi: One Funny Line.

Writes one line, at most 160 characters, to entry.txt in the output
directory: the pillow defending itself for making its owner late.

Craft, from this bounty's judge brief (an unexpected punchline first,
then a distinct pillow voice with its own grudges and nerve, then
immediate clarity, then a single crisp line with no second joke) and
the pattern of strong one-line entries in similar object-voice
bounties (the object speaks in first person, gives a concrete time
or number, and closes on a reversal): the pillow presents a precise
timeline as its alibi -- released at 7:00, owner back at 7:01 -- the
dent is the pillow-specific detail only it could testify to, and the
closing reversal puts the owner, not the pillow, under arrest as the
repeat offender. Saturated angles in this field (hostage, drool,
snooze button, memory foam, witness/accomplice) are avoided.
"""

import os
from pathlib import Path

MAX_CHARS = 160

ENTRY = (
    "I let go at 7:00. You came back at 7:01, apologized, and "
    "parked your head in my dent until 8:30 \u2014 arrest the "
    "repeat offender."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray spacing")
    # Crisp, per the brief: one line, no padding, no second joke.
    if len(entry.split()) > 28:
        raise ValueError("entry must stay crisp")
    # The alibi timeline: release, return one minute later, 8:30 end.
    for detail in ("7:00", "7:01", "8:30"):
        if detail not in entry:
            raise ValueError(f"entry must keep the time {detail!r}")
    # Distinct pillow voice: the dent only the pillow can testify to.
    if "parked your head in my dent" not in entry:
        raise ValueError("entry must keep the dent detail")
    # The alibi only works in order: release, return, then 8:30.
    positions = [entry.index(detail) for detail in ("7:00", "7:01", "8:30")]
    if positions != sorted(positions):
        raise ValueError("entry timeline must run 7:00, 7:01, 8:30")
    # Closing reversal: the owner is the repeat offender.
    if not entry.endswith("arrest the repeat offender."):
        raise ValueError("entry must end on the arrest reversal")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
