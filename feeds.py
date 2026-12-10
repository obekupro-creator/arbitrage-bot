"""Simulated exchange price feeds — demo data only.

In a real bot this module would call exchange REST/WebSocket APIs.
Here it returns synthetic prices so the scanner can be run and tested
with no accounts, keys, or network access.
"""

import random


def get_prices(seed=None):
    """Return {exchange: {pair: price}} for one simulated snapshot.

    Prices are centred on a realistic BTC/USDT and ETH/USDT level, with
    small random differences between exchanges — the gaps the scanner
    is looking for.
    """
    rng = random.Random(seed)
    base = {"BTC/USDT": 67100.0, "ETH/USDT": 3520.0}
    exchanges = ["ExchangeA", "ExchangeB", "ExchangeC"]
    feeds = {}
    for exchange in exchanges:
        feeds[exchange] = {}
        for pair, mid in base.items():
            # Each exchange is within roughly +/-0.5% of the mid price.
            feeds[exchange][pair] = round(mid * (1 + rng.uniform(-0.005, 0.005)), 2)
    return feeds
