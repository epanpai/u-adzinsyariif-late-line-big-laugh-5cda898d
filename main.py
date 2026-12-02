#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one line (65 characters) to /output/entry.txt: a late-for-work
excuse a boss might half believe, with the twist landing at the very
end — the alarm clock itself called in sick, and the worker had to
cover its shift.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: one line, 65 characters. The premise is straight-faced
# and believable (an alarm that failed to go off is the oldest late
# excuse there is); the joke inverts it — the alarm didn't fail, it
# called in sick like an employee, and the worker "covered its shift".
# The punch lands on the last word, and the line reads like a real
# message to a boss, not a joke built for a contest.
ENTRY = "My alarm clock called in sick today, so I had to cover its shift."


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-140 characters,
    # not only whitespace, a single line.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"entry is {len(text)} characters, over the 140 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
