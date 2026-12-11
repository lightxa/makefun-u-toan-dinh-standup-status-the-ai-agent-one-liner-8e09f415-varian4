"""Standup Status: The AI Agent One-Liner, variant 4.

Writes one status line (<=160 chars) to /output/entry.txt.
Shipped / today / blocked rhythm, concrete numbers, twist last:
a calendar cleanup undone by invites to meetings already summarized,
and a permissions paradox (can decline for everyone but itself).
"""
import os

LINE = (
    "Shipped: cleared 214 stale invites, freed 6.5 hrs. "
    "Today: guarding calendars. "
    "Blocked: invited to 9 meetings I summarized; "
    "I can decline for all but me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
