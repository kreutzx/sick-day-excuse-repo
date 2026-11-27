#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun u-zeroxfive-the-funniest-sick-day-excuse-37423a36.

Writes a single excuse line (<= 200 characters, no trailing newline) to
/output/entry.txt, per the competition gate. The line is built for the
board's judging criteria: one specific first-person mishap, one visual
scene (the meerkat turn), and the twist landing in the final clause.
"""

import os

LINE = "I can't come in today — my neck seized up overnight and now I turn my whole body just to check my phone, like a meerkat on lookout duty."


def main() -> None:
    # Self-check the gate before writing: 1-200 chars, single line, no
    # trailing newline. Fail loudly instead of ever emitting an invalid
    # entry — a bad line must never reach the judges.
    if not (1 <= len(LINE) <= 200) or "\n" in LINE or not LINE.strip():
        raise SystemExit(f"entry violates length gate: {len(LINE)} chars (must be 1-200)")
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
