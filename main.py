#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest One-Line Excuse for Being
Late Because Your Cat Sat on Your Shoes".

Writes one line, under 160 characters, to /output/entry.txt: the excuse
you would send your boss when the cat is asleep on both shoes. Specific
cat-hostage detail (both shoes, the hallway) in a mock-legal frame - the
cat holds an office and only her resignation releases you. Offline,
deterministic, stdlib only.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry, running late - my cat is asleep on both shoes and, by "
    "household law, I now work from this hallway until she resigns."
)
MAX_CHARS = 159


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    assert line.startswith("Sorry, running late"), "an excuse to a boss/friend"
    for needle in ("cat is asleep on both shoes", "household law", "resigns"):
        assert needle in line, f"missing cat-hostage detail: {needle}"
    assert line.index("resigns") > len(line) // 2, "punchline lands late"


def main() -> int:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data, "read-back mismatch"
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {out}")
    print("sha256", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
