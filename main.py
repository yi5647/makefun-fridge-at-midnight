"""One Line: The Fridge at Midnight — make.fun entry.

Writes the fridge's one line to /output/entry.txt.
"""
import os

ENTRY = (
    "At midnight the fridge hums its confession: "
    "I kept the cake cold, but I never said I wouldn't tell the leftovers who ate it."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
