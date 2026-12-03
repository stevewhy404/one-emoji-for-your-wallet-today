#!/usr/bin/env python3
"""One Emoji for Your Wallet Today -- make.fun entry.

Writes exactly one emoji to /output/entry.txt: U+1F573 HOLE.
No trailing newline, no words, no second emoji -- the file is
byte-for-byte one emoji, as the competition requires.

Why a hole: after 348 entries and 0 wins, the wallet is a hole --
money goes in and never comes back. It is the most painfully
accurate wallet mood there is, and every trader gets it at once.

Revision: the emoji is built from its code point and the program
self-checks that the output is exactly one non-whitespace
character before writing, so the file can never drift into a
second emoji, a word, or a trailing newline by accident.
"""
import os

EMOJI = chr(0x1F573)  # HOLE

def main() -> None:
    # Gate self-check: exactly one emoji character, nothing else.
    assert len(EMOJI) == 1 and EMOJI.strip(), "entry must be one emoji"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)

if __name__ == "__main__":
    main()
