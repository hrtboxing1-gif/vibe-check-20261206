#!/usr/bin/env python3
"""Vibe Check entry for make.fun.

The entry is one sentence naming the vibe this codebase gives off: a junk
drawer that achieved sentience. The sentence lives in entry.txt next to this
file. This program's job is to prove the sentence fits the sealed gate
(1 to 199 characters, one line, not blank, one sentence) and then hand the
exact same text to the judge through the output file.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_CHARS = 199
# The three concrete details the line turns on; if any of them is missing
# the sentence is not the entry we meant to submit.
REQUIRED_BITS = ("junk drawer", "final_v2_REAL", "do-not-touch")


def read_entry():
    """Load the recorded sentence from entry.txt."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8")


def gate_failures(line):
    """Collect every way the line breaks the sealed gate."""
    faults = []
    stripped = line.strip()
    if stripped == "":
        faults.append("entry is blank")
    if line != stripped:
        faults.append("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        faults.append("entry must be a single line with no tabs")
    if len(line) < 1 or len(line) > MAX_CHARS:
        faults.append(
            "entry is %d characters, outside the 1-%d range"
            % (len(line), MAX_CHARS)
        )
    if line.count(".") != 1 or not line.endswith("."):
        faults.append("entry must be exactly one sentence")
    if "!" in line or "?" in line:
        faults.append("entry must be exactly one sentence, not two")
    if any(ord(ch) < 32 for ch in line):
        faults.append("entry must not contain control characters")
    if "vibe" not in line.lower():
        faults.append("entry must name the vibe")
    for bit in REQUIRED_BITS:
        if bit not in line:
            faults.append("entry lost its detail %r" % bit)
    return faults


def emit(line):
    """Write the line where the judge reads it, then verify it round-trips."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(out_dir) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    reread = destination.read_text(encoding="utf-8")
    if reread != line:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(line)
    print("emitted %d-character entry to %s" % (len(line), destination))


def main():
    line = read_entry()
    faults = gate_failures(line)
    if faults:
        for fault in faults:
            print("refusing to emit entry: " + fault, file=sys.stderr)
        sys.exit(1)
    emit(line)


if __name__ == "__main__":
    main()
