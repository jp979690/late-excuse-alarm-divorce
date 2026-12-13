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


def deliver(line: str) -> str:
    """Write the excuse where the judge reads it; return the path."""
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    for target in (OUTPUT_PATH, "entry.txt"):
        try:
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return target
        except OSError:
            continue
    raise OSError("nowhere writable to leave the excuse")


def main() -> None:
    excuse = " ".join(LINE.split())
    if not 1 <= len(excuse) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(excuse)} chars, gate is {MAX_CHARS}")
    deliver(excuse)


if __name__ == "__main__":
    main()
