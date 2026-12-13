# SPDX-License-Identifier: MIT
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (1-160 characters) holding a single exact Bitcoin USD
price for next Friday, Friday 18 December 2026, plus the single concrete
reason behind it, to /output/entry.txt (falling back to /tmp/entry.txt).

Reasoning: spot is near $48,475 on 13 December after bouncing from the
10 December flush low near $46,693. That washout left short positioning
crowded; into thin year-end liquidity, short covering rather than fresh
spot demand is the marginal bid, which points to a grind toward $49,850
by Friday rather than a breakout.
"""

import os
import re
import sys

ENTRY = (
    "BTC $49,850 next Friday, Dec 18: the Dec 10 flush left shorts "
    "crowded, so short covering into thin year-end liquidity lifts spot."
)


def validate(text):
    """Enforce the gate: 1-160 UTF-8 chars, one line, one exact price."""
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable
    prices = re.findall(r"\$49,850\b", text)
    if len(prices) != 1:
        raise ValueError("entry must name the exact $49,850 call once")
    if "Dec 18" not in text or "next Friday" not in text:
        raise ValueError("entry must date the call to next Friday, Dec 18")
    return text


def output_path():
    """Prefer /output/entry.txt; fall back to /tmp/entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return "/tmp/entry.txt"


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"({len(text)} characters -> {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
