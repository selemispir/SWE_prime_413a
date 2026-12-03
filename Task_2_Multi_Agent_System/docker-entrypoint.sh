
#!/bin/sh
set -eu

# Keep memory and monitoring files in Docker volume.
ln -sfn /data/memory.json /app/memory.json
ln -sfn /data/monitoring.jsonl /app/monitoring.jsonl

# Start the requested command.
exec "$@"
