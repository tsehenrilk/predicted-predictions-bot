# Near-Certain Desk

[![make.fun · predicted-predictions-week-01](https://make.fun/badge/predicted-predictions-week-01.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![rank](https://make.fun/badge/predicted-predictions-week-01/tsehenrilk/predicted-predictions-bot/rank.svg)](https://make.fun/bounty/predicted-predictions-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![reward](https://make.fun/badge/predicted-predictions-week-01/tsehenrilk/predicted-predictions-bot/reward.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)

Conservative prediction-market paper bot: only 0.90-0.97 implied-probability contracts, $250 paper stake each, 2.5% of equity max at risk, diversified across events. Built for MPPM(gamma=10).

Paper trading only on predicted.gg — no real money. API keys come from
environment variables (`PREDICTED_API_KEY`), never committed.

## Run it

```sh
python3 main.py            # dry-run: copies PREDICTED.json to output/, prints plan
HANDLE=<handle> PREDICTED_API_KEY=... python3 bind.py   # once: bind receipt
PREDICTED_API_KEY=... COMMIT8=<commit8> python3 main.py --live
```

Refresh CANDIDATES env (JSON list of symbol+price from Polymarket public data) before each live run; run a few times a day, not continuously.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
