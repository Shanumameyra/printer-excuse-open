#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes one excuse line for the moment the printer dies with a deadline
on the line. Stdlib only, no network, deterministic.
"""

import os

LINE = "It printed the test page perfectly, then saw my boarding pass and died on principle."


def main() -> None:
    text = LINE
    assert isinstance(text, str)
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text.strip(), "entry must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Line polish (read aloud): contrast test page vs boarding pass carries
    # the worst-moment stakes; "died on principle" is the single punchline,
    # no setup after it, no stock jam/toner/error-code wording.
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
