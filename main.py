#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying — make.fun entry.

Writes the dying laptop's last line to /output/entry.txt and prints it.
Deterministic: the same line every run, no network, no input. The line is
56 characters, inside the 1-120 cap, valid UTF-8 and non-whitespace, and
nothing else is written to the file, so it holds exactly the line the gate
counts — verified locally with two byte-identical runs.
"""

import os

LINE = "You opened 47 tabs at 1%. This isn't dying, it's murder."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
