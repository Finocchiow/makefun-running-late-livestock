#!/usr/bin/env python3
"""Counted as Livestock Until 7:31: a one-line excuse for running late.

The excuse works as a tiny incident report rather than a stock alibi.
A gate chained at 7:02 for a goat census gives the delay a cause, being
counted as livestock gives it an insult, and the 7:31 recount gives it
a release time. Two exact clock times make the absurd chain feel filed,
stamped, and impossible to argue with, which is why it lands in one read.
No alarm clock, no traffic, no cat on the keyboard: the landlord and his
goats carry the whole joke, and the narrator leaves as counted inventory.
"""
import os
from pathlib import Path

TEXT = (
    "My landlord chained the gate at 7:02 for a goat census, counted me "
    "as livestock, and only let me out after the 7:31 recount."
)
GATE = 140


def validate(text: str) -> None:
    """Hold the excuse to the locked gate: one line, at most 140 chars."""
    if not 1 <= len(text) <= GATE:
        raise ValueError(f"text is {len(text)} characters, gate is {GATE}")
    if "\n" in text:
        raise ValueError("excuse must stay on one line")
    # The chain needs all three beats: chained gate, census, recount.
    for beat in ("chained the gate at 7:02", "goat census",
                 "counted me as livestock", "7:31 recount"):
        if beat not in text:
            raise ValueError(f"excuse lost the {beat!r} beat")
    # Dodge the stock excuses the field is saturated with.
    for stock in ("alarm", "traffic", "snooze", "my cat", "train was late"):
        if stock in text.lower():
            raise ValueError(f"excuse fell back on stock beat {stock!r}")


def main() -> None:
    validate(TEXT)
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output still show the entry.
        print(TEXT)


if __name__ == "__main__":
    main()
