"""Missed meeting excuse entry for make.fun."""
import os

# One line excuse, no follow-up needed.
ENTRY = "Sorry I missed it — I was still emotionally in the meeting where we scheduled this meeting."
MAX_CHARS = 200


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
