"""Arbitrage scanner entry point — simulated mode only.

Runs a few scans over the simulated feeds, prints each exchange's
prices, and reports any opportunity that clears the minimum net
spread after fees and slippage. No trades are placed.
"""

import json
import logging
from pathlib import Path

from feeds import get_prices
from scanner import estimate_profit, find_best_opportunity

BASE_DIR = Path(__file__).resolve().parent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(BASE_DIR / "scan.log"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger("arbitrage-bot")


def main():
    with open(BASE_DIR / "config.json") as f:
        config = json.load(f)
    logger.info("Simulated mode — no real exchange connection, no trades placed.")
    for scan_no in range(1, config["scans"] + 1):
        prices = get_prices(seed=scan_no)
        print(f"\nScan {scan_no}/{config['scans']}")
        for pair in config["pairs"]:
            for exchange, data in prices.items():
                print(f"  {exchange:12} {pair:9} ${data[pair]:,.2f}")
            opp = find_best_opportunity(
                prices, pair,
                taker_fee_pct=config["taker_fee_pct"],
                slippage_pct=config["slippage_pct"],
                min_net_spread_pct=config["min_net_spread_pct"],
            )
            if opp is None:
                print(f"  {pair}: no opportunity above "
                      f"{config['min_net_spread_pct']}% net spread.")
                logger.info("%s: no opportunity above threshold.", pair)
                continue
            profit = estimate_profit(config["trade_size_usd"], opp["net_spread_pct"])
            msg = (f"OPPORTUNITY {pair}: buy on {opp['buy_exchange']} "
                   f"(${opp['buy_price']:,.2f}), sell on {opp['sell_exchange']} "
                   f"(${opp['sell_price']:,.2f}) — gross {opp['gross_spread_pct']}%, "
                   f"net {opp['net_spread_pct']}% — est. profit "
                   f"${profit:.2f} on ${config['trade_size_usd']:,.0f}")
            print(f"  {msg}")
            logger.info(msg)
    print("\nDone. Remember: simulated prices — verify any real spread "
          "on live exchange data before acting on it.")


if __name__ == "__main__":
    main()
