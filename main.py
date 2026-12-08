#!/usr/bin/env python3
"""One-Line Memecoin Pitch.

Writes one sentence: an invented memecoin name with a straight-faced
pitch. RENTDUE pays the landlord in vibes and evicts its holders
together, as a community.
"""

import os

LINE = (
    "RENTDUE \u2014 the memecoin that pays your landlord in vibes: every "
    "dip is just rent week, and holders get evicted together, as a community."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
