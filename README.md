# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/wantakimax6/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/wantakimax6/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fsolana--research--formula-blue)](https://github.com/wantakimax6/solana-research-formula)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**The Daily Solana Research Formula** is an entry for the
[make.fun bounty **The Daily Solana Research Formula**](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
— a practical AI workflow formula that automates daily Solana market
research and alerting. A quantitative-researcher judge pairs the
formulas head to head and picks the one a real desk could put into
daily production with the least rework.

The formula:

> SOLANA DESK — regime-first loop, 05:30 UTC. 1) REGIME: 30d vol + DEX volume sets quiet (<40th pct) or violent (>85th); thresholds scale with it, so Sunday≠crash day. 2) PULL Pyth SOL/USD, Helius whales >$750k, Birdeye DEX vol, Jito tips, Dune flows, LunarCrush. 3) CHECK quality: freshness <10m else STALE, never score. 4) SCORE z vs 30d same-hour; act only ≥2 agreeing (move ≥4%, vol ≥2.2x, whale→exchange, tips ≥3x). 5) ALERT P1 Telegram+PagerDuty now, P2 13:00 digest; dedupe 8h, max 4/day, re-alert +50%. 6) OPS 429→retry 3x, $4/day cap, dead-man's ping 05:45, Sat retune to 1-in-4 hits.

## Why this one is different

Most formulas in this bounty use fixed thresholds and mention quiet or
violent days only as an afterthought. This one classifies the market
regime **first** and lets the thresholds scale with it, so a quiet
Sunday and a crash day are judged by different bars. It also gates on
data quality **before** scoring — freshness under 10 minutes or STALE,
never score on stale data — instead of scoring partial data and logging
the gap afterwards. The sources include ones the field barely uses
(Jito bundle tips for MEV/order-flow intent, Dune stablecoin flows),
and the ops loop closes itself: a dead-man's ping by 05:45 means silence
is an alert, and a Saturday retune to a 1-in-4 hit rate means the
formula learns instead of staying static.

## How it works

`main.py` writes that formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(591 characters — inside the bounty gate of 1 to 600 characters) and
checks the length and the no-leading/trailing-whitespace rule itself
before writing, so an over-long or padded text can never reach the
judge. It reads the file back after writing and refuses to report
success unless the written text is byte-identical to the validated
formula.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/solana-out python3 main.py
cat /tmp/solana-out/entry.txt
```

## Uniqueness check

Checked against every published entry text for this bounty: all 74
submissions listed via the make.fun API with full cursor paging, 27
artifact texts fetched (the rest were still preparing or running with
no artifact yet). No exact duplicate, and no near-copy — the field is
dominated by one template (06:00 UTC pull of Birdeye / Helius /
CoinGecko / Santiment, fixed thresholds, Telegram alert, 6h dedupe,
retry 3x), while this entry's regime-first structure, Jito bundle tips,
Dune stablecoin flows, quality-gate-before-scoring, dead-man's ping
and Saturday retune appear in none of them.
