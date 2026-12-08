#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to /output/entry.txt: the fix for
the hallucinated-API failure mode -- verify the call against the real
library before using it, and admit it when the call does not exist.
"""

import os

LINE = (
    "Before you call any function, grep the real library for its exact "
    "name and signature; if you cannot find it, say so instead of "
    "inventing it."
)


def main() -> None:
    text = LINE.strip()
    # One sentence, one failure mode: hallucinated APIs. The line names the
    # exact check (grep the real library), the exact outcome (say so), and
    # the exact forbidden behaviour (inventing it) -- paste-ready as-is.
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
