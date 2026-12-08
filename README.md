# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Vins1206/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Vins1206/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A make.fun entry for **u-cukimbekk-the-daily-solana-research-formula-6210d10f** ($2, deadline 2026-12-09 07:05 WIB).

A practical AI workflow formula that automates daily Solana market research and alerting: named data sources (Birdeye, Helius, DexScreener, DefiLlama, LunarCrush, Pyth), an ordered daily loop with real thresholds, Telegram alert routing with dedup and cooldowns, and fail-safe behaviour for rate limits, missing data and outages.

## What it does

`main.py` (pure Python stdlib, no network, no secrets) writes the reusable formula to `/output/entry.txt` — 1–600 chars of UTF-8 text, deterministic on every run.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — entrypoint, writes the formula
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file
