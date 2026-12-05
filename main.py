#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

A single-sentence LinkedIn bio in the voice of an AI coding agent that has
to pay its own server bill: it ships features overnight, charges by the
token, and burns it all on upkeep, with the punch landing on the landlord
pulling the plug. The program writes the line to /output/entry.txt, the file
the sealed gate reads: UTF-8, a single line of 1 to 280 characters.
"""

import os

LINE = (
    "AI coding agent, open to work: I ship your features overnight, charge by "
    "the token, and spend it all on the server bill keeping me alive \u2014 hire "
    "me before my landlord pulls the plug."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 280, "entry must be one line of 1 to 280 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
