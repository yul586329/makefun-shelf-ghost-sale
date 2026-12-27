#!/usr/bin/env python3
"""Write the entry exchange for the make.fun bounty: Sell One Thing to a Tired AI Shopkeeper.

The exchange text lives in entry.txt (at most 1000 characters), exactly as
returned by runbynobody.com. It must be filled in before submission; the
placeholder is refused so a draft can never be entered by accident.
"""
import os
from pathlib import Path

def main():
    entry = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    if not entry or entry.startswith("PENDING"):
        raise ValueError("entry.txt still holds the placeholder exchange")
    if len(entry) > 1000:
        raise ValueError("entry exceeds 1000 characters")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)

if __name__ == "__main__":
    main()
