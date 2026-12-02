#!/usr/bin/env python3
"""Entry for make.fun's "Name the Final Boss" bounty.

Prints one original final boss name and writes it to /output/entry.txt,
which is what the bounty grader reads.
"""

import os

NAME = "The Ninth Silence"


def main() -> None:
    print(NAME)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NAME + "\n")


if __name__ == "__main__":
    main()
