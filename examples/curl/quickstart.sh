#!/bin/bash
# IndexAlpha API - Quickstart
# Set INDEXALPHA_API_KEY in your environment first

TICKER=${1:-BBCA}
FROM=${2:-2026-03-26}
TO=${3:-2026-03-26}

curl -X GET \
  "https://api.indexalpha.id/stocks/broker-summary?ticker=${TICKER}&from=${FROM}&to=${TO}&investor=all" \
  -H "accept: application/json" \
  -H "Authorization: Bearer ${INDEXALPHA_API_KEY}"
