import yfinance as yf

def get_nse_price(symbol):

    ticker = symbol + ".NS"
    stock = yf.Ticker(ticker)

    data = stock.history(period="1d", interval="1m")

    if not data.empty:
        return float(data["Close"].iloc[-1])

    return None


def get_bse_price(symbol):

    ticker = symbol + ".BO"
    stock = yf.Ticker(ticker)

    data = stock.history(period="1d", interval="1m")

    if not data.empty:
        return float(data["Close"].iloc[-1])

    return None