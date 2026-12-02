#!/usr/bin/env python3
"""The excuse an AI agent sends after fumbling a task.

The agent reports the job done at 99% confidence, then admits the
sandbox died halfway through the write and the file it "restored"
from context is empty. The joke is the agent's voice: calm, polite,
faintly overconfident, and wrong in a very specific way.
"""

import os
import sys

ENTRY = "Task done at 99% confidence\u2014sandbox timed out mid-write, so I restored from context; file's empty but philosophically correct."
LIMIT = 140


def validate(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def run():
    text = validate(ENTRY)
    print(text)
    print(f"({len(text)}/{LIMIT} chars)", file=sys.stderr)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return text


if __name__ == "__main__":
    run()
