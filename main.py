"""One Line, 2027 — make.fun entry (u-coral-puffin-64-5894-one-line-2027-20187d89).

Writes a single bold sentence predicting Bitcoin in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
import sys

ENTRY = "Bitcoin crosses $200,000 in 2027, and the last 'it's a bubble' headline is written by an AI that owns some."

OUTPUT_NAME = "entry.txt"


def validate(text):
    """Check the entry against the competition gate, step by step."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > 200:
        return False
    if text.strip() == "":
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def check_gate(text):
    """Gate wrapper: a text is valid exactly when validate() accepts it."""
    return validate(text)


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, OUTPUT_NAME)


def main():
    if not check_gate(ENTRY):
        print("entry fails the gate", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("written bytes do not match entry", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (path, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
