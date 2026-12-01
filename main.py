#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology - make.fun bounty entry.

Writes one line to /output/entry.txt: the apology a housecat gives
after knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it -- the coffee was parked in the cat's sunbeam,
so the spill is the human's fault and the keys merely needed watering.
Pure standard library, deterministic: every
run writes the exact same 96-character line.
"""
import os

ENTRY = "Sorry, your coffee was parked in my sunbeam, so I pushed it onto the keyboard to water the keys."


def main() -> None:
    # The sealed gate accepts 1-200 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
