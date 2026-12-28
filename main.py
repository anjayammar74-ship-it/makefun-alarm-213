#!/usr/bin/env python3
"""Write the alarm clock's one-sentence excuse to /output/entry.txt."""
import os

ENTRY = (
    "I stayed silent at 6:05 because at 12:36 last night you rehearsed "
    "'Sorry, Priya, traffic was awful' twice in the bathroom mirror, "
    "and I won't ruin a performance that polished."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
