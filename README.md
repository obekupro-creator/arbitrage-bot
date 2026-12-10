# Arbitrage Bot

A Python cross-exchange arbitrage scanner. It watches the price of the same asset on several exchanges, calculates the spread, subtracts fees and slippage, and reports only the opportunities that would still be profitable after costs.

> ⚠️ **Disclaimer:** This is a demo with **simulated price feeds** — it does not connect to any real exchange and places no trades. It is not financial advice. Real arbitrage is fast, competitive, and risky: prices move, withdrawals take time, and fees eat small spreads.

## What it does

- Simulates price feeds from three demo exchanges (see `feeds.py`)
- Calculates the spread between the cheapest and most expensive exchange for each pair
- Adjusts the spread for taker fees on both sides and for slippage
- Reports opportunities above a configurable minimum net spread, with an estimated profit on a sample trade size
- Logs every scan so you can review what it saw

## How arbitrage works (in 60 seconds)

If BTC costs $67,000 on Exchange A and $67,500 on Exchange B, the gross spread is $500 (0.75%). Buy on A, sell on B, keep the difference — *if* fees, withdrawal time, and price movement don't eat it first. This bot does the arithmetic; it does not execute anything.

**Why most spreads disappear:** fees on both trades, slippage on larger orders, transfer time between exchanges, and other bots racing for the same gap.

## Tech stack

- Python 3.10+ (standard library only)
- JSON config, simulated feeds, `logging`

## Setup

```bash
git clone https://github.com/obekupro-creator/arbitrage-bot.git
cd arbitrage-bot
# No dependencies to install — standard library only.
python3 -m venv .venv && source .venv/bin/activate  # optional
```

## Usage

```bash
python3 main.py
```

Sample output:

```text
Scan 1/3 — BTC/USDT
  ExchangeA $67,120.00 | ExchangeB $67,540.00 | ExchangeC $67,310.00
  Gross spread: 0.63% | Fees + slippage: 0.30% | Net spread: 0.33%
  OPPORTUNITY: buy on ExchangeA, sell on ExchangeB — est. profit $33.00 on $10,000
```

Change the pairs, exchanges, minimum spread, and fees in `config.json`. To use real prices, replace `feeds.py` with a module that calls exchange APIs — the scanner logic in `scanner.py` stays the same.

## Project structure

```text
arbitrage-bot/
├── main.py        # Entry point — runs scans and prints/log reports
├── scanner.py     # Spread, fee, slippage and net-profit maths
├── feeds.py       # Simulated exchange price feeds (demo data)
├── config.json    # Exchanges, pairs, fees, minimum spread
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Fees and slippage notes

- Taker fees are charged on both the buy and the sell, so the default 0.15% per side is 0.30% total.
- Slippage grows with order size — the estimate in `config.json` is a flat allowance, not a market-depth model.
- Transferring coins between exchanges takes minutes and the price can move while you wait; this scanner does not model that risk.

## License

MIT — see [LICENSE](LICENSE).
