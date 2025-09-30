#!/usr/bin/env bash
set -Eeuo pipefail
ALERTS="/srv/dealora/state/notifications/alerts.json"
: "${TELEGRAM_TOKEN:?TELEGRAM_TOKEN missing}"
: "${TELEGRAM_CHAT_ID:?TELEGRAM_CHAT_ID missing}"

[ -s "$ALERTS" ] || exit 0

TITLE=$(jq -r '.title // "Dealora Alerts"' "$ALERTS")
SEV=$(jq -r '.severity // "info"' "$ALERTS")
COUNT=$(jq -r '(.issues|length) // 0' "$ALERTS")
TS=$(date -u +"%Y-%m-%d %H:%M:%SZ")
LIST=$(jq -r '.issues // [] | .[] | "- " + (.name // "unknown") + ": " + (.status // "unknown") + (if .hint then " ("+.hint+")" else "" end)' "$ALERTS" | head -n 6)

MSG="*${TITLE}* (${SEV})
Issues: ${COUNT}
Time: ${TS}"
[ -n "$LIST" ] && MSG="${MSG}
${LIST}"

curl -sS "https://api.telegram.org/bot${TELEGRAM_TOKEN}/sendMessage" \
  -d chat_id="${TELEGRAM_CHAT_ID}" -d parse_mode=Markdown \
  --data-urlencode text="${MSG}" >/dev/null && echo "Telegram alert sent."
