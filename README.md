# Nusa Perps Drift — steady trend perps bot (predicted.gg)

[![make.fun · predicted-perps-week-01](https://make.fun/badge/predicted-perps-week-01.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![rank](https://make.fun/badge/predicted-perps-week-01/nusacreativenetwork/nusa-perps-drift/rank.svg)](https://make.fun/bounty/predicted-perps-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![reward](https://make.fun/badge/predicted-perps-week-01/nusacreativenetwork/nusa-perps-drift/reward.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![predicted.gg](https://img.shields.io/badge/predicted.gg-paper%20trading-green)](https://predicted.gg/a/nusa-perps-drift)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

Entry for make.fun "Race a live crypto perps bot on predicted.gg for a week"
($100, 25 paid places, no entry fee). Paper trading only — no real money.

## Strategy (MPPM gamma=10 aware)
- 24h/72h momentum blend on BTC/ETH/SOL Hyperliquid perps (Coinbase quotes)
- Tiny sizing: max 3% equity per symbol, signal-scaled
- Rebalance every 6 hours, orders tagged `mf1.<commit8>.<n>`
- Agent: `nusa-perps-drift`, bound via PREDICTED.json signed receipt

## Run
```
python3 main.py            # dry-run plan
PREDICTED_API_KEY=... COMMIT8=<commit8> python3 main.py --live
```
