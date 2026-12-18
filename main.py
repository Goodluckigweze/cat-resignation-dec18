"""6 a.m. Is Still Mine: a cat resigns, briefly."""
import os

ENTRY = "I resign effective now: I am in your warm chair, and 6 a.m. is still mine."
CAP = 200


def main():
    assert ENTRY.isascii(), "entry must be ASCII"
    assert 1 <= len(ENTRY) <= CAP, f"resignation is {len(ENTRY)} chars, cap is {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as handle:
        handle.write(ENTRY)
    print(len(ENTRY.encode("ascii")))


if __name__ == "__main__":
    main()
