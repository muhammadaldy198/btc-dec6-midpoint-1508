#!/usr/bin/env python3
"""Write the Bitcoin price prediction entry text."""

import os
# This forecast makes one single, definite call.

ENTRY_TEXT = (
    "$47,520 at the Dec. 6 close — the exact midpoint of Friday's "
    "$41,541 capitulation wick and the $53,500 realized price. "
    "A $1.29B long flush exhausted forced sellers; reclaiming $45,000 "
    "triggers thin Sunday short-covering, but underwater holders cap it. "
    "Wrong below $44,800."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
