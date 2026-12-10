"""Spread, fee and slippage maths for the arbitrage scanner.

All functions are pure calculations on prices supplied by the caller,
so they can be unit-tested without any exchange connection.
"""


def gross_spread_pct(low_price, high_price):
    """Gross spread as a percentage of the cheaper (buy) price."""
    return (high_price - low_price) / low_price * 100


def net_spread_pct(low_price, high_price, taker_fee_pct, slippage_pct):
    """Net spread after paying the taker fee on both sides plus slippage.

    taker_fee_pct is the fee on one trade; arbitrage pays it twice
    (once to buy, once to sell).
    """
    gross = gross_spread_pct(low_price, high_price)
    return gross - (2 * taker_fee_pct) - slippage_pct


def estimate_profit(trade_size_usd, net_spread_pct_value):
    """Estimated profit in USD on a trade of ``trade_size_usd``."""
    return trade_size_usd * net_spread_pct_value / 100


def find_best_opportunity(prices, pair, taker_fee_pct, slippage_pct, min_net_spread_pct):
    """Find the best buy/sell pair of exchanges for ``pair``.

    ``prices`` is {exchange: {pair: price}}. Returns a dict describing
    the opportunity, or None when no exchange pair clears the threshold.
    """
    quotes = [(ex, data[pair]) for ex, data in prices.items() if pair in data]
    if len(quotes) < 2:
        return None
    buy_ex, low = min(quotes, key=lambda q: q[1])
    sell_ex, high = max(quotes, key=lambda q: q[1])
    gross = gross_spread_pct(low, high)
    net = net_spread_pct(low, high, taker_fee_pct, slippage_pct)
    if net < min_net_spread_pct:
        return None
    return {
        "pair": pair,
        "buy_exchange": buy_ex,
        "sell_exchange": sell_ex,
        "buy_price": low,
        "sell_price": high,
        "gross_spread_pct": round(gross, 3),
        "net_spread_pct": round(net, 3),
    }
