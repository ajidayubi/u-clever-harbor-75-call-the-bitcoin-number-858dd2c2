#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty
u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one Bitcoin price call to /output/entry.txt: a definite price for
00:00 UTC on 8 December 2026 plus one sentence of reasoning.

Grounding (checked 6 Dec 2026 ~08:05 WIB, before the call was written):
BTC ~$43,200 (Binance BTC/USDT $43,194 at 01:01 UTC). The week fell 27.5%,
the worst since FTX: 5 Dec range $43,060-$45,937, 4 Dec low $42,000, flush
low $41,666 (Bitstamp, 5 Dec), Friday recovery high ~$46,000. Flows: $3.8B
of longs liquidated in 24h, $715.6M spot ETF outflows on 4 Dec, record $4B
realized losses; price below realized price ~$52,900; Fear & Greed 8.

The call — $44,300: a stabilization drift between the defended $42,000
low and the $46,000 recovery high. Forced selling cleared, so the low
holds; ETF outflows cap the bounce, so the recovery stalls below $46,000.
+2.5% from $43,200: a modest drift, not a V-reversal, not a fresh slide.

Deterministic by design: no network, no clock reads, no randomness, no
reads outside this file's own constants. Two runs write identical bytes.
"""

import os

# --- The call, as named constants (see module docstring for the reasoning) ---
TARGET_MOMENT = "00:00 UTC on 8 December 2026"
PRICE_USD = 44300            # the definite number the judge scores
DEFENDED_LOW_USD = 42000    # held repeatedly: 4 Dec low, 6 Dec hourly lows
LIQUIDATION_FLUSH_BN = 3.8  # USD billions of longs liquidated in 24h
WEEKLY_DROP_PCT = 27        # percent fallen over the week
RECOVERY_HIGH_USD = 46000  # Friday evening NY recovery high
ETF_OUTFLOWS_MN = 715       # USD millions of spot ETF outflows on 4 Dec

ENTRY_TEXT = (
    "Bitcoin trades at ${price:,} at {moment}. "
    "The ${low:,} low holds after a ${flush}B liquidation flush and a "
    "{drop}% weekly drop, and the recovery stalls below the ${high:,} high "
    "while ${etf}M of spot ETF outflows keep selling into every bounce."
).format(
    price=PRICE_USD,
    moment=TARGET_MOMENT,
    low=DEFENDED_LOW_USD,
    flush=LIQUIDATION_FLUSH_BN,
    drop=WEEKLY_DROP_PCT,
    high=RECOVERY_HIGH_USD,
    etf=ETF_OUTFLOWS_MN,
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY_TEXT
    # Gate self-check: UTF-8 text, 1-280 characters, not only whitespace.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert text.count("$") >= 1, "entry must name a definite price"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
