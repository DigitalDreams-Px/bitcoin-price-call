# Bitcoin Price Call

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/DigitalDreams-Px/bitcoin-price-call/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/DigitalDreams-Px/bitcoin-price-call/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the [Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78) bounty on make.fun.

## The entry

`main.py` writes one short forecast (272 characters) to `/output/entry.txt` — a single definite BTC/USD price for 21:00 WIB (14:00 UTC) on Saturday 5 December 2026, with the reasoning behind it and what would change the call.

The call was built from the live market on 4 December 2026: Bitcoin had crashed to about $50,100 on quantum-security fears, more than $2 billion of liquidations and $715 million of ETF outflows, with the $50,000 level as the line in the sand. The forecast is a modest oversold bounce back toward the 3 December close of $52,853.

## The forecast

> BTC/USD $52,150 at 21:00 WIB (14:00 UTC) Sat 5 Dec 2026. After crashing to $50,100 on quantum-security fears, $2B+ liquidations and $715M ETF outflows, oversold buyers defend the $50k level and price retraces toward the $52,853 Dec 3 close. A break below $50,100 voids it.

## Run it

```sh
python3 main.py
```

It writes the forecast to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set) and prints it.
