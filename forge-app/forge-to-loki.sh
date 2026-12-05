#!/usr/bin/env bash

set -uo pipefail

LOKI_URL="${LOKI_URL:-http://localhost:3100}"
FORGE_ENV="${FORGE_ENV:-development}"
SERVICE_NAME="${SERVICE_NAME:-product-support-investigator}"
INTERVAL="${INTERVAL:-30}"
SINCE="${SINCE:-5m}"

# Always run Forge CLI from the directory containing manifest.yml
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

if [ ! -f "${SCRIPT_DIR}/manifest.yml" ]; then
  echo "ERROR: manifest.yml not found in ${SCRIPT_DIR}" >&2
  exit 1
fi

SEEN_FILE="$(mktemp)"
LOKI_RESPONSE_FILE="$(mktemp)"

cleanup() {
  rm -f "$SEEN_FILE" "$LOKI_RESPONSE_FILE"
}

trap cleanup EXIT INT TERM

echo "Using Forge app directory: ${SCRIPT_DIR}"
echo "Forwarding Forge ${FORGE_ENV} logs to ${LOKI_URL} every ${INTERVAL}s"
echo "Press Ctrl+C to stop"

while true; do
  (
    cd "$SCRIPT_DIR" || exit 1

    forge logs \
      --environment "$FORGE_ENV" \
      --since "$SINCE" \
      --limit 500 \
      2>&1
  ) |
  while IFS= read -r line; do
    [ -z "$line" ] && continue

    # Forward only the JSON event emitted by this adapter, never arbitrary CLI output.
    case "$line" in *\{*) line="{${line#*\{}" ;; *) continue ;; esac
    line="$(printf '%s' "$line" | jq -ce 'select(.service == "product-support-investigator" and (.event | type == "string") and (.investigation_id | type == "string"))' 2>/dev/null)" || continue

    # Prevent sending the same log line repeatedly
    if grep -qxF "$line" "$SEEN_FILE"; then
      continue
    fi

    timestamp_ns="$(date +%s%N)"

    payload="$(
      jq -n \
        --arg ts "$timestamp_ns" \
        --arg log "$line" \
        --arg service "$SERVICE_NAME" \
        --arg forge_environment "$FORGE_ENV" \
        '{
          streams: [
            {
              stream: {
                app: $service,
                environment: "forge",
                forge_environment: $forge_environment
              },
              values: [
                [$ts, $log]
              ]
            }
          ]
        }'
    )"

    response="$(
      curl -sS \
        -o "$LOKI_RESPONSE_FILE" \
        -w "%{http_code}" \
        -X POST \
        -H "Content-Type: application/json" \
        "${LOKI_URL}/loki/api/v1/push" \
        --data-raw "$payload"
    )"

    if [ "$response" != "204" ] && [ "$response" != "200" ]; then
      echo "Failed to push log to Loki. HTTP status: $response" >&2
      cat "$LOKI_RESPONSE_FILE" >&2
    else
      echo "$line" >> "$SEEN_FILE"
      echo "Log pushed to Loki"
    fi
  done

  sleep "$INTERVAL"
done