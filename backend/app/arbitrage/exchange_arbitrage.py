def detect_arbitrage(symbol, nse_price, bse_price, cost=0.5):

    if nse_price is None or bse_price is None:
        return None

    spread = bse_price - nse_price

    if spread > cost:

        return {
            "symbol": symbol,
            "buy": "NSE",
            "sell": "BSE",
            "spread": spread
        }

    elif -spread > cost:

        return {
            "symbol": symbol,
            "buy": "BSE",
            "sell": "NSE",
            "spread": spread
        }

    return None