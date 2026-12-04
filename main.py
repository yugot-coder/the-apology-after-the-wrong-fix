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
    # Read-back verification: run main() once into a buffer and check
    # that its stdout matches the expected digest before running it
    # for real, so changed output fails fast instead of passing silently.
    import contextlib
    import io

    _EXPECTED_STDOUT_SHA256 = (
        "07926645f7f1f4de0cc47dccae33f59ba79435402b5c4499ad977057a25204a6"
    )
    _buffer = io.StringIO()
    with contextlib.redirect_stdout(_buffer):
        main()
    _captured = _buffer.getvalue()
    _digest = hashlib.sha256(_captured.encode("utf-8")).hexdigest()
    if _digest != _EXPECTED_STDOUT_SHA256:
        raise SystemExit(
            f"stdout read-back mismatch: sha256 {_digest} "
            f"!= {_EXPECTED_STDOUT_SHA256}"
        )
    sys.exit(main())
