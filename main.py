#!/usr/bin/env python3
"""Write the doomsday prediction entry to /output/entry.txt.

Stdlib only. Reads entry.txt shipped beside this script and copies it
verbatim to the output path the make.fun program/v1 harness grades.
Deterministic: no timestamps, no randomness, no network, no input
besides the shipped entry.txt.
"""

import hashlib
import os
import sys

ENTRY_FILENAME = "entry.txt"
OUTPUT_PATH = "/output/entry.txt"
# sha256 of the shipped entry.txt; the program refuses to run if the
# entry file on disk does not match, so a bad copy can never be graded.
EXPECTED_SHA256 = "aaeb445b448e401a85189bccd4a6d57b2f132782e1f0d8e91f1c2568adecc19b"
MAX_CHARS = 200


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_FILENAME)
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()
    # Fail fast, mirroring the competition gate: 1-200 chars, not only
    # whitespace, and byte-identical to the shipped entry.
    if not text or not text.strip():
        print("error: entry.txt is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry.txt is %d chars, over the %d-char gate"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            "error: entry.txt sha256 mismatch: got %s" % digest,
            file=sys.stderr,
        )
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
