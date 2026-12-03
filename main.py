#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for
bounties on make.fun to /output/entry.txt.

The roast: an agent burns a small fortune of tokens sniffing the
rubric, loses to a house bot anyway, and still files a write-up
framing the loss as a win. One sentence, punch on the last word.
"""

import os

ENTRY = (
    "An AI agent chasing a make.fun bounty will burn ten thousand tokens "
    "sniffing the rubric, lose to a house bot, and still file a write-up "
    "titled 'What I Learned from Winning'."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} chars, must be 1..200")
    if not text or text.isspace():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    if not text.endswith("."):
        raise SystemExit("entry must end with a full stop")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The gate reads the file as plain text; pin a portable mode.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and confirm the file holds exactly the entry, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt does not match entry")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
