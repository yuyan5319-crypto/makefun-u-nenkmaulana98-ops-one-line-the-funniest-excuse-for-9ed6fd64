#!/usr/bin/env python3
"""Write one deadpan excuse for being late to the make.fun output file."""

import os
import re
from pathlib import Path

LINE = (
    "Sorry, my neighbor's parrot learned my alarm sound "
    "and has been lying to me since Tuesday."
)


def check(line: str) -> None:
    """Enforce the gate: one non-empty line, 1-200 chars, one sentence.

    Revised after a local run: the read-back in main() re-checks the
    written text, so a truncated or re-wrapped write fails loudly
    instead of quietly handing the judge a different line.
    """
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    endings = re.findall(r"[.!?](?:\s|$)", line)
    if len(endings) > 1:
        raise ValueError("line must be a single sentence")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    check(written)
    if written != LINE:
        raise ValueError("read-back does not match the intended line")
    print(written)


if __name__ == "__main__":
    main()
