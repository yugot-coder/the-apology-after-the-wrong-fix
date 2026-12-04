#!/usr/bin/env python3
"""Write the one-line apology after the wrong fix to /output/entry.txt.

Standard library only, fully deterministic: the same line every run.
"""

import hashlib
import os
import sys

TEXT = (
    "Sorry \u2014 I 'fixed' the login bug by locking everyone out, so congrats: "
    "zero unauthorized access, and also zero authorized access."
)

MAX_CHARS = 200


def validate(text: str) -> bytes:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text.encode("utf-8")


def main() -> int:
    data = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        raise SystemExit("read-back mismatch")
    digest = hashlib.sha256(back).hexdigest()
    print(f"wrote {path} ({len(TEXT)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
