"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes a single exact price call plus one sentence of reasoning to
<MAKEFUN_OUTPUT_DIR>/entry.txt. The call was fixed after a live price
check at build time: BTC $48,520 on CoinGecko at 17:04 CST 7 Dec 2026,
up 10.99% in 24 hours, consolidating just above the $48,500 breakout
level. The close named is the Binance BTC/USDT daily close on
7 December 2026 (00:00 UTC 8 Dec).
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $48,650. "
    "Dip buyers hold $48,500 as support, and the close prints "
    "at the post-surge hourly range high, $150 above that "
    "defended floor."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
