"""Write one deadpan excuse for being late to /output/entry.txt.

The joke: the alarm clock did not just fail, it left — and took
the snooze button in the settlement, which explains everything,
apologises for nothing, and lands in two seconds.
"""

import os

LINE = (
    "Sorry I'm late — my alarm clock filed for divorce, took the "
    "snooze button in the settlement, and left a note that just "
    "said 'good luck out there.'"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
