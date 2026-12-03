#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt. Deterministic, no
network, no input read: the review is a fixed string baked into this file.

Chosen review (two sentences, 134 characters):
    One star. I asked for directions and was told to turn left at the
    café that closed in 2019, by a man who then asked me for directions.
"""

import os

TEXT = (
    "One star. I asked for directions and was told to turn left at the "
    "caf\u00e9 that closed in 2019, by a man who then asked me for directions."
)

# Gate the kit enforces on /output/entry.txt: 1-250 UTF-8 characters,
# not only white space; at most two sentences.
assert 1 <= len(TEXT) <= 250, f"text is {len(TEXT)} chars, gate allows 1-250"
assert TEXT.strip() == TEXT and TEXT.strip(), "entry must not be only whitespace"
assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
assert TEXT.count(".") == 2, "entry must be at most two sentences"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters, and the entry
    # must be exactly one line of plain text.
    with open("/output/entry.txt", "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
