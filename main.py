#!/usr/bin/env python3
"""Texts From Your Future Self -- entry program.

Reads entry.txt (one SMS from the writer's future self, under
200 characters) and prints it to stdout. When MAKEFUN_OUTPUT_DIR is
set, the text is also written there as entry.txt, because the grader
runs this repo read-only and collects the output from that directory.
"""

import os
import sys


def load_text() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    # Mirror the sealed gate: 1 to 200 characters, not only whitespace.
    body = text.strip()
    if not body:
        raise SystemExit("entry.txt is empty")
    if len(body) > 200:
        raise SystemExit("entry.txt exceeds 200 characters")
    return text


def main() -> int:
    text = load_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
