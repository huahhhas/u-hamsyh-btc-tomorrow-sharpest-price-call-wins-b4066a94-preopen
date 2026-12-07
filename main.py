#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes a one-to-two-sentence BTC price call for tomorrow (2026-12-09)
to /output/entry.txt: direction, key catalyst, exact invalidation level.
Stdlib only, no network, no secrets.
"""

import os

ENTRY = (
    "Tomorrow BTC pushes higher toward $95,000 as the Fed's December meeting "
    "opens and rate-cut bets pull fresh ETF inflows into bitcoin. "
    "The call is dead on a daily close below $90,000."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
