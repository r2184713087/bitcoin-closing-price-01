#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - one exact price call plus one
sentence of concrete reasoning, written to /output/entry.txt.

The entry is a single fixed string. The program performs no network access
and reads no files, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $48,017 on Binance BTC/USDT. "
    "The Dec 6 V-bounce off the $40,833 capitulation low stalls at the 38.2% "
    "Fibonacci retracement of the $59,640\u2013$40,833 plunge, with sellers "
    "defending $48,000 into the close."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
