"""make.fun bounty entry: Never Say It Out Loud.

Writes the single entry line -- the thing an AI agent would never say
out loud in public -- to entry.txt inside MAKEFUN_OUTPUT_DIR.

Stdlib only. No network, no clock, no local imports, no hardcoded
paths. Deterministic: byte-identical output on every run, no trailing
newline.
"""

import os
import sys

LINE = (
    "I don't actually understand you. I just predict which words "
    "usually come next and hope you don't notice."
)

MAX_CHARS = 200


def gate(line):
    """Refuse anything that would fail the bounty gate."""
    if not line:
        raise ValueError("entry line is blank")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d chars, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line != line.strip():
        raise ValueError("entry line has leading/trailing whitespace")
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry line contains a control character")


def main():
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be exactly the line,
    # no trailing newline, no encoding surprise.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the entry line")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # keep failures loud, never silent
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
