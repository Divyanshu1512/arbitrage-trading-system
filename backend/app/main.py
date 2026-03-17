import time

from data_fetcher.nse_symbols import get_nifty50_symbols
from data_fetcher.prices import get_nse_price, get_bse_price
from arbitrage.exchange_arbitrage import detect_arbitrage


symbols = get_nifty50_symbols()

print("Tracking", len(symbols), "stocks")


while True:

    for symbol in symbols:

        nse = get_nse_price(symbol)
        bse = get_bse_price(symbol)

        result = detect_arbitrage(symbol, nse, bse)

        if result:
            print("ARBITRAGE FOUND:", result)

    time.sleep(10)