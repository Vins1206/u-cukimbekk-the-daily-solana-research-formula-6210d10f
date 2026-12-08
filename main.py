"""Daily Solana research formula.

Writes the reusable formula to /output/entry.txt (1-600 chars).
Pure stdlib. No network, no secrets, deterministic output.
"""

import os

FORMULA = (
    "SOLANA DAILY LOOP - 07:00 UTC run, 15-min checks. "
    "1) INGEST: Birdeye price/volume, Helius RPC/webhooks (whales, new pools), "
    "DexScreener, DefiLlama TVL, LunarCrush sentiment, Pyth; SQLite, timestamped. "
    "2) SCORE: SOL +-5%/1h, volume >3x 20d median, whale >$500k, TVL +-10%/24h, "
    "sentiment z>2, new pool >$100k + holders +20%. Need 2+ signals, else log only. "
    "3) ALERT: Telegram urgent for 2+ strong; 18:00 UTC digest for singles. "
    "Dedup token+signal, 4h cooldown, max 3/day/token. "
    "4) SAFE: retry 3x backoff, cache last-good feed, Solscan fallback if feeds "
    "down; halt alerts after 2 missed runs."
)


def main() -> None:
    text = FORMULA.strip()  # gate: 1-600 chars, checked below
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of 1-600"
    assert text.strip(), "entry must not be whitespace-only"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
