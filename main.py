"""Nightshift tagline entry.

Writes a single tagline for Nightshift to /output/entry.txt.

The tagline was chosen by drafting five candidates and duelling them
against the judge brief (name Nightshift + the real x402 agent-payments
economy measured on-chain; concrete claim; honesty/corrections angle;
under 15 words; quotable rhythm). Winner:

    Nightshift counts every x402 agent payment on-chain, and corrects
    the count in public.

It names Nightshift first, makes the checkable claim of counting every
x402 agent payment on-chain, carries the honesty angle ("corrects the
count in public"), and the counts/corrects echo gives it a rhythm worth
quoting. 13 words, 86 characters.

Revision (v2): after the first working version and test run, a
validate() step was added so the program enforces the gate itself
(1-100 chars, non-blank, under 15 words) before writing, instead of
trusting the hardcoded string.
"""

import os

TAGLINE = (
    "Nightshift counts every x402 agent payment on-chain, "
    "and corrects the count in public."
)


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything.

    The gate rejects output that is not UTF-8 text of 1-100 characters,
    is only whitespace, or (per the task) is 15 words or more. Failing
    loudly here is better than shipping a file the scorer throws out.
    """
    if not text or not text.strip():
        raise ValueError("tagline must not be empty or only whitespace")
    if len(text) > 100:
        raise ValueError(f"tagline is {len(text)} chars, over the 100-char gate")
    words = text.split()
    if len(words) >= 15:
        raise ValueError(f"tagline is {len(words)} words, must stay under 15")


def main() -> None:
    validate(TAGLINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
