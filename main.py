#!/usr/bin/env python3
"""Write the Daily Solana Research Formula to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os

FORMULA = (
    "SOLANA DAILY RESEARCH - run 06:00 UTC, re-check 18:00.\n"
    "SOURCES: CoinGecko + Binance SOL/USDT; Solana RPC (block production, "
    "vote accounts, prio fees); Helius transfers; Dune wallets + mints; "
    "X/Discord keyword sentiment.\n"
    "CHECKS IN ORDER: 1) SOL vs 20d mean +/-2 sigma. 2) TPS + failed-tx % "
    "vs 7d median. 3) Delinquent validators + top-10 stake share. "
    "4) Raydium/Orca DEX volume + new pairs. 5) Whale (>10k SOL) net flow "
    "24h. 6) Perp funding + OI. 7) Sentiment z-score vs 30d "
    "baseline.\n"
    "SIGNAL: actionable only if >=2 independent sources agree and move "
    ">2 sigma from the 30d baseline. One-source spike = noise, log only. "
    "A +/-5% price move on <1.5x median volume = noise; same move with "
    ">2x DEX volume + whale inflow = actionable.\n"
    "ALERTS: score = agreeing sources x |z|. >=6 page Telegram+SMS; 3-5 "
    "digest email; <3 log. Dedup: same asset+direction+cause within 6h = "
    "one alert; re-alert only if score rises >=2. Market -> trading "
    "channel; chain health -> ops; sentiment -> digest only.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
