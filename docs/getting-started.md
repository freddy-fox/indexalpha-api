# Getting Started

## Install

No SDK required — just use your preferred HTTP client.

## Authentication

Pass your API key as a Bearer token:

```
Authorization: Bearer YOUR_API_KEY
```

Get your key at https://indexalpha.id/dashboard

## Your First Request

```bash
curl -X GET 'https://api.indexalpha.id/stocks/broker-summary?ticker=BBCA&from=2026-03-26&to=2026-03-26&investor=all' \
  -H 'accept: application/json' \
  -H 'Authorization: Bearer YOUR_API_KEY'
```

## Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| ticker | string | Stock ticker (e.g. BBCA, BBGA, TLKM) |
| from | string | Start date (YYYY-MM-DD) |
| to | string | End date (YYYY-MM-DD) |
| investor | string | `all`, `local`, or `foreign` |

Data is updated daily at 19:00 Jakarta time.
