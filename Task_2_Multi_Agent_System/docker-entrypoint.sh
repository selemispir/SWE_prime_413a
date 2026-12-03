#!/bin/sh
set -eu

# Persistent memory
ln -sfn /data/memory.json /app/memory.json

# Persistent monitoring logs
ln -sfn /data/monitoring.jsonl /app/monitoring.jsonl

# Persistent alerts
ln -sfn /data/monitoring_alerts.jsonl /app/monitoring_alerts.jsonl

# Start application
exec "$@"