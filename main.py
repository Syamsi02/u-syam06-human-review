"""Funniest one-line review of being human.

Writes the entry line to /output/entry.txt when that directory exists,
otherwise prints it. Pure standard library.
"""

import os

ENTRY = (
    "Great graphics, terrible battery: needs eight hours of charging daily, "
    "still wakes up at 12%, and the back-pain DLC installs itself at thirty. "
    "★★☆☆☆"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
