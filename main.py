"""Two Hours Late, One Perfect Excuse: one line to /output/entry.txt."""
import os

# Text to the boss: betrayal, detention, traffic, coffee as peace offering.
LINE = (
    "Boss, my alarm betrayed me, my bed detained me, and traffic is "
    "finishing the job — ETA 30 minutes, coffee's on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
