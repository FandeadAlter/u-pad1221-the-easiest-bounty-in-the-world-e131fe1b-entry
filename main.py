"""Write exactly one word to /output/entry.txt."""

import os

WORD = "petri"
WORD += "chor"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(WORD)


if __name__ == "__main__":
    main()
