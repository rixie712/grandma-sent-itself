"""Grandma's one-liner, revised for voice.

No capitals, no punctuation, and the message argues with the phone
itself. That is the whole joke, and it reads like a real grandma
text in a single glance. Kept well under 120 characters.
"""

import os

TEXT_FROM_GRANDMA = "dear how do i stop this typing it sent itself again love grandma"


def main() -> None:
    assert TEXT_FROM_GRANDMA == TEXT_FROM_GRANDMA.lower(), "grandma never finds caps"
    assert len(TEXT_FROM_GRANDMA) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT_FROM_GRANDMA + "\n")


if __name__ == "__main__":
    main()
