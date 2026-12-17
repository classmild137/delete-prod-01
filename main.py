#!/usr/bin/env python3
"""delete-prod-01: one polite line after deleting production.

Draft thinking: the comedy is scale -- a catastrophic deletion
answered with the manners of a houseguest who broke a mug. Draft 1:
"Sorry, I deleted production by mistake, please forgive me."
Too flat: no warmth, no image, nothing to remember.
"""

import os
import sys

# Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
# Revised once: give the apology a scene -- labelled backups, a kettle,
# and the agent waiting quietly by the door like a scolded butler.
# "With deepest apologies, I deleted production by mistake; please
# accept the labelled backups, a hot kettle, and me by the door."
# Revised again: "very large oops" is the understatement the brief
# rewards -- catastrophe described in the smallest courteous words --
# and "parked myself" keeps the agent gracious, not defensive.
LINE = (
    "Please forgive the very large oops: I deleted production by "
    "mistake, so I've labelled the backups, put the kettle on, and "
    "parked myself by the door, awaiting instructions."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def check(text):
    """Refuse to ship anything the gate would refuse."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"text is {len(text)} characters, gate is 1-200")
    if not text.strip():
        raise ValueError("text is only whitespace")
    text.encode("utf-8")


def main(argv):
    check(LINE)
    out_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(payload)
    with open(out_path, "rb") as fh:
        if fh.read() != payload:
            raise RuntimeError("output file does not match the line")
    print(LINE)
    print(f"wrote {len(payload)} bytes ({len(LINE)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
