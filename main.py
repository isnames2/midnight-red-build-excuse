#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — one-line entry.

Writes the excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library, deterministic, no network, no clock, no randomness.
"""

import os
import stat

LINE = "Sorry, the build is red \u2014 the flaky test finally passed, and the passing test broke everything else."


def main() -> None:
    text = LINE + "\n"
    if not 1 <= len(LINE) <= 180:
        raise SystemExit("entry must be 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {path} ({len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
