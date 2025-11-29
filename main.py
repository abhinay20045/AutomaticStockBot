import requests

def get_stock_data(symbol):
    url = f"https://api.nvda.com/v1/stocks/{symbol}/data"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception("Error fetching stock data")

def analyze_stock(symbol):
    data = get_stock_data(symbol)
    # Example analysis logic
    price = data['currentPrice']
    volume = data['volume']
    print(f"Current price of {symbol}: {price}")
    print(f"Current volume of {symbol}: {volume}")

if __name__ == "__main__":
    stock_symbol = "NVDA"
    analyze_stock(stock_symbol)