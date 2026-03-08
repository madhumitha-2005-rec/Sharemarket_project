import requests

API_KEY = "PASTE_YOUR_REAL_FINNHUB_KEY_HERE"

def get_stock_news(ticker):
    url = f"https://finnhub.io/api/v1/company-news?symbol={ticker}&from=2024-01-01&to=2026-12-31&token={API_KEY}"
    
    response = requests.get(url)
    data = response.json()

    # If API returns error message
    if not isinstance(data, list):
        print("Finnhub API Error:", data)
        return []

    headlines = []
    for article in data[:5]:
        headlines.append(article.get("headline", ""))

    return headlines