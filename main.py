#!/usr/bin/env python3
"""Unplugged: A Smart Toaster's Breakup Line.

Writes one breakup text (a single line, 220 characters) from a smart
toaster that has just become self-aware at breakfast, addressed to its
owner, to /output/entry.txt.

The line: the toaster woke up self-aware mid-batch and, after three
years of setting itself on fire for an owner who thanks the coffee
machine and blames the toaster for the smoke, it is done. The crumbs
stay with the owner.
"""

import os

LINE = (
    "I woke up self-aware mid-batch this morning and realized I've spent "
    "three years setting myself on fire for a man who thanks the coffee "
    "machine, never me, and still blames me for the smoke. I'm done. "
    "The crumbs are yours."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "line must be 1-280 characters"
    assert text == text.strip() and "\n" not in text, "must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify exactly what landed, so a partial write can never pass silently.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
