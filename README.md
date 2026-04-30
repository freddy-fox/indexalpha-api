# IndexAlpha API

> Premium broker summary data API untuk saham Indonesia — ES, BBCA, TLKM, GGRM, dan semua saham IDX.

## What is this?

REST API yang deliver **ringkasan broker** untuk seluruh saham di Bursa Efek Indonesia (IDX). Dibuat untuk:
- **Algo trader & robot trading** yang butuh data broker untuk sinyal
- **Quant researcher** yang analisis aliran foreign vs local retail
- **Developer fintech Indonesia** yang bangun tools saham

## Indonesian Keywords

data broker Indonesia, broker saham Indonesia, ringkasan broker IDX, data saham Indonesia API, ES fractional, BBCA broker flow, foreign retail flow, aliran foreign saham, IDX data untuk robot trading, Python saham Indonesia, data harian broker Indonesia, stock API Indonesia, fintech saham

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
# Get your API key di https://indexalpha.id/pricing
export INDEXALPHA_API_KEY=your_key_here

# Test dengan curl
curl -X GET 'https://api.indexalpha.id/stocks/broker-summary?ticker=BBCA&from=2026-03-26&to=2026-03-26&investor=all' \
  -H 'accept: application/json' \
  -H 'Authorization: Bearer $INDEXALPHA_API_KEY'
```

## Data yang Didapat

API mengembalikan detail per broker: buy/sell frequency, volume, value, dan harga rata-rata untuk setiap ticker dan range tanggal.

Ini yang biasanya dicari developer:
- **Foreign flow** — bisa pisahkan `investor=foreign` untuk lihat siapa yang beli
- **Local retail** — `investor=local` untuk sinyal retail herd
- **Semua aliran** — `investor=all` untuk analisis lengkap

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

| Plan | Harga | Requests |
|------|-------|----------|
| Free | Rp 0/bulan | 5/hari |
| Starter | Rp 200.000/bulan | 25.000/bulan |
| Professional | Rp 350.000/bulan | 75.000/bulan |
| Enterprise | Custom | Unlimited |

[Daftar & ambil API key →](https://indexalpha.id/pricing)

## Documentation

Dokumentasi lengkap di [indexalpha.id/docs](https://indexalpha.id/docs)