from app.arbitrage.exchange_arbitrage import detect_arbitrage

def process_market_data(market_data):

    signals = []

    for stock in market_data:

        result = detect_arbitrage(
            stock["symbol"],
            stock["nse"],
            stock["bse"]
        )

        if result:
            signals.append(result)

    return signals