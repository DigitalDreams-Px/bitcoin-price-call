#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on Saturday 5 December 2026 to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).

Forecast basis (checked live on 4 Dec 2026): BTC crashed to about
$50,100 after quantum-security fears, $2B+ of liquidations and
$715M of ETF outflows, with the $50,000 level as the line in the
sand. The call is a modest oversold bounce back toward the
3 December close of $52,853, landing at $52,150.
"""

import os

FORECAST = (
    "BTC/USD $52,150 at 21:00 WIB (14:00 UTC) Sat 5 Dec 2026. "
    "After crashing to $50,100 on quantum-security fears, $2B+ "
    "liquidations and $715M ETF outflows, oversold buyers defend "
    "the $50k level and price retraces toward the $52,853 Dec 3 "
    "close. A break below $50,100 voids it."
)


def main() -> None:
    # The gate allows 1-280 characters; refuse to write anything
    # outside it rather than submitting a text that cannot be judged.
    if not 1 <= len(FORECAST) <= 280:
        raise ValueError(
            f"forecast is {len(FORECAST)} characters, must be 1-280"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORECAST)
    print(FORECAST)
    print(f"({len(FORECAST)} characters)")


if __name__ == "__main__":
    main()
