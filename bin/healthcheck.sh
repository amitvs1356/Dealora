#!/usr/bin/env bash
set -Eeuo pipefail
OUT="/srv/dealora/state/notifications/alerts.json"
TMP="$(mktemp)"; trap 'rm -f "$TMP"' EXIT

ok(){ jq -n --arg n "$1" --arg h "${2:-}" '{name:$n,status:"ok",hint:$h}'; }
wr(){ jq -n --arg n "$1" --arg h "${2:-}" '{name:$n,status:"warn",hint:$h}'; }
dn(){ jq -n --arg n "$1" --arg h "${2:-}" '{name:$n,status:"down",hint:$h}'; }

issues=(); CRIT=0

# nginx local health
if curl -fsS --max-time 5 -o /dev/null "http://127.0.0.1/health"; then
  issues+=( "$(ok nginx-health)" )
else
  issues+=( "$(dn nginx-health "Nginx not serving /health")" ); CRIT=1
fi

# public http
if curl -fsS --max-time 8 -o /dev/null "http://$SERVER_IP/health"; then
  issues+=( "$(ok public-ip-http)" )
else
  issues+=( "$(wr public-ip-http "HTTP blocked or app down")" )
fi

# public https (self-signed)
if curl -kfsS --max-time 8 -o /dev/null "https://$SERVER_IP/health"; then
  issues+=( "$(ok public-ip-https "self-signed")" )
else
  issues+=( "$(wr public-ip-https "HTTPS may be blocked")" )
fi

ISS="$(printf '%s\n' "${issues[@]}" | jq -s '.')"
SEV=$([ "$CRIT" -eq 1 ] && echo critical || echo info)
jq -n --arg title "Dealora Health" \
      --arg severity "$SEV" \
      --arg host "$(hostname -f || hostname)" \
      --arg admin_host "$SERVER_IP" \
      --arg now "$(date -u +"%Y-%m-%dT%H:%M:%SZ")" \
      --argjson issues "$ISS" '
{title:$title,severity:$severity,host:$host,admin_host:$admin_host,timestamp:$now,issues:$issues}' > "$TMP"
install -m 644 "$TMP" "$OUT"
