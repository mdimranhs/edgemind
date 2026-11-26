#!/bin/sh
set -e
exec uvicorn app.main:app \
  --host 0.0.0.0 \
  --port "${PORT:-8000}" \
  --workers 1 \
  --limit-concurrency "${MAX_CONCURRENT_REQUESTS:-4}" \
  --forwarded-allow-ips "${FORWARDED_ALLOW_IPS:-127.0.0.1}" \
  --timeout-keep-alive 75 \
  --timeout-graceful-shutdown 5
