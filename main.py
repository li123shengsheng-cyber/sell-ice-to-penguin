"""Sell Ice to a Penguin in One Line.

Writes a single pitch line (<= 199 characters) to /output/entry.txt.

The line was chosen by drafting three candidates and scoring each against
the judge brief's criteria, in order: on-subject, funny, convincing,
original (sidestepping the snow/cold/fish jokes), and good use of the 199
characters. The winner is a VIP-nightclub angle: the penguin is not sold
ice because it is cold (it lives on ice) but because this one cube is
exclusive, reserved, and flattering to the penguin in the tuxedo.
"""

import os

ENTRY = (
    "Forget the colony discount \u2014 this cube comes with a velvet rope, "
    "a bouncer, and a sign that says 'Reserved for the penguin in the "
    "tuxedo.' Tonight, you're the only one on the list."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 199):
        raise ValueError(f"entry is {len(text)} chars, must be 1-199")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Write exactly the line, with no trailing newline, so the gated
    # character count is the line itself and nothing else.
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
