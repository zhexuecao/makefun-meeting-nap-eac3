"""Write the meeting-nap excuse to the entry file."""

import os

LINE = (
    'Sorry, this was the third "quick sync" about the first sync, so my '
    "brain did what synced devices do at 2% battery — it went dark to "
    "save power."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
