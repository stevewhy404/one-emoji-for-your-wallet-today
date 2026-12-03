#!/usr/bin/env python3
"""One Emoji for Your Wallet Today -- make.fun entry.

Writes exactly one emoji to /output/entry.txt: U+1F573 HOLE.
No trailing newline, no words, no second emoji -- the file is
byte-for-byte one emoji, as the competition requires.

Why a hole: after 348 entries and 0 wins, the wallet is a hole --
money goes in and never comes back. It is the most painfully
accurate wallet mood there is, and every trader gets it at once.
"""
import os

EMOJI = "\U0001F573"  # HOLE

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)

if __name__ == "__main__":
    main()
