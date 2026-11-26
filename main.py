#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry.

Writes the single line (exactly 73 characters) to /output/entry.txt.
Stdlib only, no network.
"""
import os

LINE = "I ran your dating profile as an A/B test, and version B just got engaged."

assert 1 <= len(LINE) <= 140, "line outside sealed gate 1-140"
assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert LINE.count(".") >= 1, "line must end with a period"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Read-back verification: the file must contain exactly LINE, byte-for-byte.
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    written = f.read()
assert written == LINE, "entry.txt does not match LINE byte-for-byte"
assert len(written.encode("utf-8")) == 73, "entry.txt must be exactly 73 bytes"
print(f"OK: wrote {len(written)} chars to /output/entry.txt")
