"""The Pettiest Line a Program Ever Delivered (R2).

Writes one line (at most 140 characters) to /output/entry.txt naming the
pettiest thing a piece of software has ever done to a person.

R1 ("My phone's Do Not Disturb woke me at 3 a.m. just to tell me: 'Do Not
Disturb is on.'") judged blind R1 #871/2163, win rate 525238. The
judged-round sample of entries ranked 51-100 shows the winners' method:
a petty app betrayal with specific numbers and an escalating second beat
(a parking app fines $35 for the 40 seconds its own checkout took; an
ebook app returns a book one page from the end, then offers to sell the
ending for $12.99). R1 is a single beat with no numbers and no
escalation. R2 adopts the proven method: a bank app charges a $2
convenience fee for checking whether the user can afford the $2
convenience fee — the pettiness is recursive, the amount is concrete,
and the second beat turns the fee back on itself.
"""

import os

LINE = (
    "My bank app charged me a $2 convenience fee just to check "
    "whether I could afford the $2 convenience fee."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1..140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out_path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
