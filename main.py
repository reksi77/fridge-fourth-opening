"""What Your Smart Fridge Judges You For at 2 AM - make.fun bounty entry.

Writes one sentence to /output/entry.txt: the message a smart fridge
posts to the family group chat after the fourth 2 a.m. door opening.
The line is fixed, so every run produces identical bytes.
"""

import os
import sys

LINE = (
    "Family, 2 a.m., fourth opening: third spoon of strawberry jam, "
    "barefoot, still claiming he came to check the lid."
)


def main() -> int:
    # Gate from the kit rules: UTF-8 text, 1-180 characters, not only
    # white space. Refuse to write anything that would fail it.
    if not 1 <= len(LINE) <= 180:
        print(f"line is {len(LINE)} characters, gate is 1-180", file=sys.stderr)
        return 1
    if not LINE.strip() or "\n" in LINE:
        print("line must be one non-empty line", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
