#!/usr/bin/env python3
"""One-Liner Laughs: write a single funny one-liner to /output/entry.txt.

The bounty gate accepts UTF-8 text of 1 to 200 characters. The line below
is one sentence of light humour: six hopeful trips to the fridge, one
effortless trip by Mia, and a four-word verdict on the fridge's loyalty.
"""

import os

# Three beats in one sentence: the hopeful setup, Mia's effortless
# outbid, and the deadpan four-word verdict that lands the laugh.
SETUP = "I've opened the fridge 6 times tonight hoping new food would appear"
OUTBID = "Mia opened it once and found cake"
VERDICT = "the fridge plays favorites"

LINE = f"{SETUP}; {OUTBID} \u2014 {VERDICT}."

MAX_CHARS = 200


def check_line(line: str) -> None:
    """Fail loudly if the line would break the gate or the brief."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, gate is 1-{MAX_CHARS}")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be a single line with no padding")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main() -> None:
    check_line(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
