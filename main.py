#!/usr/bin/env python3
"""Entry for BTC Tomorrow: Sharpest One-Line Call (top10f resubmit candidate)."""

import os
import sys

ENTRY = "BTC/USD closes at $45,918.40 tomorrow as FBTC's $41M Dec 10 outflow strands $769M of dip buyers and Saturday stops break the Dec 8 low of $46,191."


OPENING = "BTC/USD closes at $45,918.40 tomorrow as "
REQUIRED = ("FBTC's $41M Dec 10 outflow", "$769M of dip buyers", "Dec 8 low of $46,191")


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry is %d chars; gate is 1-160" % len(text))
    if not text.startswith(OPENING):
        raise ValueError("entry must open with the exact close call")
    for segment in REQUIRED:
        if segment not in text:
            raise ValueError("entry must carry the verified segment: %s" % segment)
    if ". " in text or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print("entry ready: %d chars at %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
