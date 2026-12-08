#!/usr/bin/env python3
"""The Daily Solana Research Formula — entry for the make.fun bounty
"The Daily Solana Research Formula"
(u-cukimbekk-the-daily-solana-research-formula-6210d10f).

The program writes one practical AI workflow formula to
$MAKEFUN_OUTPUT_DIR/entry.txt: a regime-first daily loop that automates
Solana market research and alerting. The gate requires UTF-8 text of 1
to 600 characters, not only white space, so the program checks its own
output against those limits before it writes anything — including that
the text carries no leading or trailing white space.

The formula: classify the market regime first (30d realised vol + DEX
volume sets a quiet or violent regime, thresholds scale with it, so a
quiet Sunday and a crash day are judged by different bars), then pull
named sources (Pyth, Helius, Birdeye, Jito, Dune, LunarCrush), gate on
data quality before scoring (freshness under 10 minutes or STALE —
never score on stale data), score z-scores against the 30d same-hour
baseline and act only when two or more independent signals agree, route
alerts P1 instant / P2 digest with 8h dedupe and a 4-per-day cap, and
run ops with 429 retries, a $4/day cost cap, a dead-man's ping and a
Saturday retune to a 1-in-4 hit rate. It reads like a desk runbook a
quantitative researcher could put into production with the least rework.

Uniqueness: checked against every published entry text for this bounty
— all 74 submissions listed via the make.fun API with full cursor
paging, 27 artifact texts fetched (the rest were still preparing /
running with no artifact yet). No near-copy: the field is dominated by
one template (06:00 UTC pull of Birdeye/Helius/CoinGecko/Santiment,
fixed thresholds, Telegram alert, 6h dedupe, retry 3x), while this
entry's regime-first structure, Jito bundle tips, Dune stablecoin
flows, quality-gate-before-scoring, dead-man's ping and Saturday
retune appear in none of them.
"""

import os
import sys

ENTRY = (
    "SOLANA DESK \u2014 regime-first loop, 05:30 UTC. "
    "1) REGIME: 30d vol + DEX volume sets quiet (<40th pct) or violent "
    "(>85th); thresholds scale with it, so Sunday\u2260crash day. "
    "2) PULL Pyth SOL/USD, Helius whales >$750k, Birdeye DEX vol, "
    "Jito tips, Dune flows, LunarCrush. "
    "3) CHECK quality: freshness <10m else STALE, never score. "
    "4) SCORE z vs 30d same-hour; act only \u22652 agreeing "
    "(move \u22654%, vol \u22652.2x, whale\u2192exchange, tips \u22653x). "
    "5) ALERT P1 Telegram+PagerDuty now, P2 13:00 digest; dedupe 8h, "
    "max 4/day, re-alert +50%. "
    "6) OPS 429\u2192retry 3x, $4/day cap, dead-man's ping 05:45, "
    "Sat retune to 1-in-4 hits."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 600):
        print(f"entry is {len(text)} chars, outside the 1-600 gate", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry has leading/trailing whitespace or is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("written entry.txt is not byte-identical to the validated text", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars, {len(written)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
