#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Prints exactly one line: a deadpan excuse in which the keys are treated
as a party that broke a domestic agreement.
"""
import os

EXCUSE = (
    "Sorry I'm late — my keys broke our 7:00 agreement, hid in yesterday's "
    "coat, and are now refusing to attend the disciplinary hearing."
)


def main() -> None:
    print(EXCUSE)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
