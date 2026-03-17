from fastapi import FastAPI, WebSocket

from app.data_fetcher.stream_prices import stream_prices
from app.data_fetcher.nse_symbols import get_nifty50_symbols
from app.arbitrage.engine import process_market_data

app = FastAPI()

symbols = get_nifty50_symbols()


@app.websocket("/ws/arbitrage")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    async for market_data in stream_prices(symbols):

        signals = process_market_data(market_data)

        await websocket.send_json(signals)