"""The Other Cat Says Hi — one-line 3 A.M. cat text entry."""

import os

ENTRY = (
    "been staring at the corner for 20 minutes. don't ask. "
    "also, the other cat says hi. you don't have another cat."
)


def main() -> None:
    # One line, within the 120-character limit.
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
