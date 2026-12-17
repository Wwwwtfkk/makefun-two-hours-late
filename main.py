"""Two hours late: betrayal, detention, traffic, coffee as tribute."""

import os
from pathlib import Path

ENTRY = (
    "Boss, my alarm betrayed me, my bed detained me, and traffic is "
    "finishing the job — ETA 30 minutes, coffee's on me."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
