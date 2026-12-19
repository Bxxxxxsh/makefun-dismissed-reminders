"""Funniest excuse for missing a meeting (15 of 20 words, one sentence).

Dismissing reminders with total confidence is the relatable crime here.
"""

from pathlib import Path

LINE = (
    "I didn't forget the meeting; my calendar hid it behind "
    "three reminders I confidently dismissed."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
