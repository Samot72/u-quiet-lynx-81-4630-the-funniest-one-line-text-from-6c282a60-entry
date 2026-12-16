"""The funniest one-line text from a cat at 3 AM."""

import os

LINE = (
    "3:04 AM. I have knocked your water glass off the table. "
    "This is not a drill, it is a lifestyle."
)


def main() -> None:
    assert len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
