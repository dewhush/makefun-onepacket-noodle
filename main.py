#!/usr/bin/env python3
"""Write the bounty entry sentence to /output/entry.txt."""
import os

SENTENCE = (
    "Fold a rough amber crumble of toasted peanuts, dried shrimp, and lime leaf "
    "through the hot noodles with kecap manis — briny-sweet, lime perfume rising, "
    "crunch against silk."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
