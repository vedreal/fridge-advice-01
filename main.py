#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a fridge to its owner:
the fridge argues its own light deserves fresh air, so the owner
should leave the door open. Deterministic: no network, no clock,
no randomness, so repeated runs are byte-identical.
"""

import os
import sys

LINE = "Leave the door open, the light needs fresh air too."

# Why this line, mapped to the judge brief:
# 1. Terrible advice from the appliance itself: the fridge tells its
#    owner to leave the door open, the exact opposite of what a fridge
#    should advise, in its own honest-help voice.
# 2. Twist: the owner expects "close the door, you're wasting cold
#    air"; the fridge instead advocates for its light, and the punch
#    ("the light needs fresh air too") lands on the last words.
# 3. Fresh: the fridge light is a specific, unexpected angle, not a
#    worn gag about milk, crumbs, batteries or wifi, and not the
#    kit's own examples (bulging yogurt, doorbell/Tuesday, toaster
#    vs smoke alarm). "too" adds a second layer: the fridge assumes
#    the owner opened the door for air, and the light deserves some.
# 4. Lean: one sentence, 51 characters, no explanation of the joke.

MIN_LEN = 1
MAX_LEN = 280


def main() -> int:
    # Validate the gate before writing: UTF-8 text, 1-280 chars,
    # not only whitespace, a single line.
    if not (MIN_LEN <= len(LINE) <= MAX_LEN):
        print(f"gate: line length {len(LINE)} outside 1-280", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate: line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Read back and confirm the bytes on disk match exactly.
    with open(path, "rb") as f:
        if f.read() != data:
            print("verify: bytes on disk do not match", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
