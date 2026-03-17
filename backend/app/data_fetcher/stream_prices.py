import asyncio
from app.data_fetcher.prices import get_nse_price, get_bse_price


async def stream_prices(symbols):

    while True:

        market_data = []

        for symbol in symbols:

            nse = get_nse_price(symbol)
            bse = get_bse_price(symbol)

            market_data.append({
                "symbol": symbol,
                "nse": nse,
                "bse": bse
            })

        yield market_data

        await asyncio.sleep(2)