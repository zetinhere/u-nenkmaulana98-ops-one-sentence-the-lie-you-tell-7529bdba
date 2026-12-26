#!/usr/bin/env python3
"""Write the entry sentence to /output/entry.txt."""

import os

SENTENCE = (
    "With my feet on the cold floor and my elbows on my knees, I tell "
    "myself it's only one minute on the edge of the bed while I wake "
    "up, as if that minute has ever once stayed a minute."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
