#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late."""

import os

ENTRY = "Sorry I'm late — my alarm clock got a restraining order, so I had to be woken up through its lawyer."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
