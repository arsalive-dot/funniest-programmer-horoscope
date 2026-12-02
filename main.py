#!/usr/bin/env python3
"""Write the funniest one-line programmer horoscope entry."""
import os

ENTRY = "Your sign today: the junior dev will ask why the tests are red, and you will discover the answer is a commit from you, six months ago, titled 'fix'."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 159:
        raise SystemExit(f"entry must be 1-159 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
