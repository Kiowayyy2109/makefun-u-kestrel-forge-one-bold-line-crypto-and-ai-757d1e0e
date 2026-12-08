#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, specific, falsifiable prediction about crypto and AI
in 2027 to /output/entry.txt. The gate requires UTF-8 text of 1-200
characters, exactly one line.
"""

import os

LINE = (
    "By Q3 2027, an AI agent's on-chain wallet will pass $1B in assets "
    "under management, audited live on-chain, and its largest LP will be "
    "another AI."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
