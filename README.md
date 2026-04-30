# IndexAlpha API

Premium broker summary data for the Indonesian stock market.

## What is this?

A REST API delivering broker summary data for all IDX-listed stocks. Built for algo traders, quant researchers, and developers building Indonesian stock market tools.

## Quick Start

```python
import requests

url = "https://api.indexalpha.id/stocks/broker-summary"
params = {
    "ticker": "BBCA",
    "from": "2026-03-26",
    "to": "2026-03-26",
    "investor": "all"
}
headers = {"Authorization": "Bearer YOUR_API_KEY"}

response = requests.get(url, params=params, headers=headers)
print(response.json())
```

## Installation

```bash
# Get your API key at https://indexalpha.id/pricing
export INDEXALPHA_API_KEY=your_key_here

# Test with curl
curl -X GET 'https://api.indexalpha.id/stocks/broker-summary?ticker=BBCA&from=2026-03-26&to=2026-03-26&investor=all' \
  -H 'accept: application/json' \
  -H 'Authorization: Bearer $INDEXALPHA_API_KEY'
```

## Data

The API returns broker-level buy/sell frequency, volume, value, and average price for any ticker and date range.

**Sample response:**
```json
{
  "success": true,
  "data": [
    {
      "code": "SQ",
      "buy_freq": 4044,
      "buy_volume": 26837300,
      "buy_value": 185357180000,
      "sell_freq": 586,
      "sell_volume": 1499300,
      "sell_value": 10374017500,
      "buy_avg": 6906.70,
      "sell_avg": 6919.24
    }
  ]
}
```

## Pricing

| Plan | Price | Requests |
|------|-------|----------|
| Free | Rp 0/mo | 5/day |
| Starter | Rp 200,000/mo | 25,000/mo |
| Professional | Rp 350,000/mo | 75,000/mo |
| Enterprise | Custom | Unlimited |

[Get your API key →](https://indexalpha.id/pricing)

## Documentation

Full docs at [indexalpha.id/docs](https://indexalpha.id/docs)
