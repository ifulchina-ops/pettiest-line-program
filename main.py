"""The Pettiest Line a Program Ever Delivered.

Writes one line (at most 140 characters) to /output/entry.txt naming the
pettiest thing a piece of software has ever done to a person.

The line: a phone's Do Not Disturb feature — whose one job is silence —
wakes its owner at 3 a.m. just to announce that it is on. The betrayal is
tiny, concrete, and self-incriminating: the silencer makes the noise, and
"just to tell me" gives it intent — it did not merely fail, it chose to.
"""

import os

LINE = (
    "My phone's Do Not Disturb woke me at 3 a.m. just to tell me: "
    "'Do Not Disturb is on.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1..140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
