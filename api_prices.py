import yfinance as yf

MARKETS = {
    "NQ":"NQ=F",
    "ES":"ES=F",
    "GC":"GC=F",
    "BTC":"BTC-USD",
    "ETH":"ETH-USD",
}

def get_live_price(name):
    try:
        symbol = MARKETS.get(name, name)
        price = yf.Ticker(symbol).info["regularMarketPrice"]
        return round(price, 2)
    except: 
        return None