#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning I wish I could
send back to myself moments before one specific trade — a 25x ETH long
opened at 3:12 a.m. with the $800 rent money, chased as a "comeback"
after a loss. The line names the exact moment, the leverage, the
liquidation price and what is really at stake, so past me cannot
pretend it is just another trade.

Deterministic: fixed string, no time, no randomness, no network, no input.
"""

import os

LINE = (
    "Past me, don't click it: that 25x ETH long at 3:12 a.m. liquidates "
    "at $2,940, takes your $800 rent with it, and the 'comeback' you're "
    "chasing died two candles ago."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
