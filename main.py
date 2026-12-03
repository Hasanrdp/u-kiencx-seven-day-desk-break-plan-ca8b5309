#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry for make.fun.

Writes one short text to /output/entry.txt: a day-by-day seven-day
desk-break plan for office workers. One routine per day, five minutes
or less, no equipment. Every day covers all four elements the brief
asks for: a stretch, eye rest, posture work and a breathing reset.
Every move is gentle, seated or standing at the desk, with an exact
hold or repeat count and a time of day, so a beginner can follow it
cold. Stop any move that hurts.

Deterministic: the same bytes are written on every run.
"""

import hashlib
import os
import sys

PLAN = """SEVEN-DAY DESK-BREAK PLAN - 5 min a day, no equipment, at your desk. Stop any move that hurts.
Day 1 09:30 Neck: chin tucks 10x5s, ear tilt 2x15s; eyes: far gaze 20s; shoulders roll 10x; breathe 4-in/6-out x4.
Day 2 10:30 Shoulders: rolls 10x, shrugs 10x3s, chest opener 2x15s; eyes: far gaze 20s; sit tall; breathe 4-in/6-out x4.
Day 3 13:00 Back: gentle twist 2x15s a side, side bends 2x15s; eyes: far gaze 20s; sit tall; breathe 4-in/6-out x4.
Day 4 14:30 Hands: wrist circles 10x each way, prayer stretch 2x15s; eyes: far gaze 20s; shoulders down; breathe 4-in/6-out x4.
Day 5 15:30 Posture: chin tucks 10x5s, blade squeeze 10x5s; eyes: far gaze 20s; feet flat; breathe 4-in/6-out x4.
Day 6 16:30 Eyes: far gaze 20s x3, slow blinks 10x; neck: ear tilt 2x15s; sit tall; breathe 4-in/6-out x4.
Day 7 11:00 Full reset: chin tucks 10x5s, shoulder rolls 10x, gentle twist 2x15s; eyes: far gaze 20s; breathe 4-in/6-out x4.
Each day is 5 minutes or less. Repeat any day when you feel stiff."""

# Pinned expected output: filled in after the first trial run verified
# the text against the gate (1-1000 UTF-8 characters, not only
# whitespace) and confirmed the bytes are stable across runs.
EXPECTED_SHA256 = "bc67165350dc60b8c24c181abf2b329844a655044a4a3942d5edd5cab59b973c"
EXPECTED_BYTES = 987


def main() -> int:
    text = PLAN
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"gate fail: {len(text)} characters (need 1-1000)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: text is only whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_SHA256 != "PLACEHOLDER":
        if digest != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
            print(
                f"output mismatch: sha256 {digest} bytes {len(data)}",
                file=sys.stderr,
            )
            return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"wrote {out_path}: {len(text)} chars, {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
