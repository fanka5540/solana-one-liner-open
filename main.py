"""Entry for "The Solana One-Liner Open" make.fun contest.

Writes a single one-liner joke about Solana to /output/entry.txt.
"""

import os

LINE = "Solana is so fast my wallet confirmed the transaction before my brain confirmed the decision."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
