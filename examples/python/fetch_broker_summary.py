import os
import requests

API_KEY = os.getenv("INDEXALPHA_API_KEY")
BASE_URL = "https://api.indexalpha.id"

def get_broker_summary(ticker: str, from_date: str, to_date: str, investor: str = "all"):
    url = f"{BASE_URL}/stocks/broker-summary"
    params = {
        "ticker": ticker,
        "from": from_date,
        "to": to_date,
        "investor": investor,
    }
    headers = {"Authorization": f"Bearer {API_KEY}"}
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    data = get_broker_summary("BBCA", "2026-03-26", "2026-03-26")
    for broker in data.get("data", []):
        print(f"{broker['code']}: buy={broker['buy_volume']:,} sell={broker['sell_volume']:,}")
