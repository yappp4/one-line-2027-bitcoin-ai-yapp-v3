#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (v3).

Writes a single honest, checkable 2027 forecast to /output/entry.txt.

The line is a constant, fixed at build time from the live BTC price on
11 Dec 2026 (~$47,000, Binance spot): the $117,500 close is $47,000 x 2.5,
driven by miners diverting power to AI datacenters (supply) and AI agents
spending BTC (demand). It is reproduced byte-for-byte on every run.
"""

import os

ENTRY = (
    "Bitcoin closes 31 Dec 2027 at $117,500 (60%): $47,000 x 2.5. "
    "1) Miners divert 25% of power to AI datacenters, sales 450 to 340 BTC/day; "
    "2) 2.4M AI agents x $15/day = $13.1B/yr. Invalid below $82,000."
)


def main() -> None:
    # Self-gate: the sealed scorer only judges 1-200 character texts.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry violates the 200-char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
