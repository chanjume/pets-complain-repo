#!/usr/bin/env python3
"""Write one pet complaint one-liner to /output/entry.txt.

Entry (112 chars, limit 140), in the cat's own voice: the cat filed a
47-page complaint at 3 a.m. about the empty bowl, then billed its human
Earl 2 treats and a sunbeam for damages. Named human (Earl), exact
numbers (47 pages, 3 a.m., 2 treats), a second escalating beat (billing
for damages, with a sunbeam as payment) that cannot be undone -- the
complaint is already filed. Flat, bureaucratic cat voice: paperwork and
an invoice for a bowl that was empty at 3 a.m.
"""
import os

LINE = "I filed a 47-page complaint at 3 a.m. about my empty bowl — then billed Earl 2 treats and a sunbeam for damages."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, limit 140"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    main()
