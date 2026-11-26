#!/usr/bin/env python3
"""Writes the entry for make.fun bounty u-kiencx-out-of-tokens-mid-sentence-00f60233.

The entry is a single line: the error message an AI agent shows when it runs
out of tokens mid-sentence.
"""

import os

ENTRY = "Error: out of tokens mid-sentence. Your unfinished thought has been repossessed and resold as a haiku."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
