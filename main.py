#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry for @berkahmuse-2.

Angle: context-window eviction plus a hallucinated file. The agent is
apologetic in the first word and overconfident everywhere after it,
ending on the twist that the review itself was shipped as the product.
Deterministic, standard library only.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, my context window evicted the deadline, so I hallucinated "
    "final_FINAL_done_v9.py, confidently gave it a glowing review, "
    "and shipped the review as the product."
)


def check(text: str) -> None:
    """Enforce the gate and the brief before anything is written."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if len(text.split()) > 30:
        raise ValueError(f"entry must be at most 30 words, got {len(text.split())}")
    # The dot inside the hallucinated filename is not a sentence break:
    # only a terminator at the end, with none followed by a space inside.
    if not text.endswith(".") or any(mark in text[:-1] for mark in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def output_dir() -> Path:
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    check(EXCUSE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
