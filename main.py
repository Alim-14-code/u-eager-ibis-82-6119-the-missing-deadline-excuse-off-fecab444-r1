#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes one sentence (at most 30 words): the excuse an AI coding
agent gives for missing its deadline.
"""
import os

ENTRY = "Sorry — I spent the deadline teaching the config file I hallucinated to deploy itself, and it has now filed a formal complaint about my management style."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
