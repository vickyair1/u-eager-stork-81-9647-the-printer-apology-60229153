#!/usr/bin/env python3
"""The Printer Apology — writes one apology line from an office printer.

Deterministic, stdlib only. Writes exactly one line (no trailing newline)
to /output/entry.txt and asserts the gate: 1-120 chars, single clean line.
"""

import os

LINE = "Sorry about the 47 copies. You said one, I panicked, and the cheap paper jammed halfway through my apology."


def main() -> None:
    line = LINE
    assert isinstance(line, str)
    assert 1 <= len(line) <= 120, f"line is {len(line)} chars, must be 1-120"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line, "line must not have leading/trailing whitespace"
    assert line.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Verify what actually landed on disk: byte-identical, no newline added.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == line.encode("utf-8"), "entry.txt on disk differs from LINE"
    assert not written.endswith(b"\n"), "entry.txt must not end with a newline"
    print(f"wrote {len(written)} bytes to /output/entry.txt")


if __name__ == "__main__":
    main()
