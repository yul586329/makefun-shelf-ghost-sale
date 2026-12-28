#!/usr/bin/env python3
"""Emit the Shelf Ghost sale exchange for the make.fun bounty
"Sell One Thing to a Tired AI Shopkeeper".

The exchange already happened on runbynobody.com: a pitch to Walt, his
64/100 reply asking to see it work, a checkable shelf-A3 sample, and his
82/100 "sold". entry.txt holds that exchange verbatim (896 of the 1000
characters allowed); this program guards it and writes it out.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 1000


# The beats that make this a sale and not a pitch: the price, the free
# first shelf, the flagged-never-charged promise, both of Walt's scores,
# and the closing "sold". A truncated or reordered exchange fails here.
REQUIRED = ("Shelf Ghost", "$39 per 500 readable spines", "First shelf free",
            "flagged, not charged", "64 out of 100", "82 out of 100, sold")


def load_entry():
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not text or text.startswith("PENDING"):
        raise ValueError("entry.txt is still a placeholder")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    missing = [beat for beat in REQUIRED if beat not in text]
    if missing:
        raise ValueError(f"exchange is missing its beats: {missing}")
    if text.index("64 out of 100") > text.index("82 out of 100, sold"):
        raise ValueError("Walt cannot be sold before he pushes back")
    return text


def main():
    entry = load_entry()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
