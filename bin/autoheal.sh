#!/usr/bin/env bash
set -Eeuo pipefail
SERVICES=( "dealora-admin-proxy.service" )
for s in "${SERVICES[@]}"; do
  if systemctl is-active --quiet "$s"; then
    echo "OK: $s active"
  else
    echo "HEAL: restarting $s"
    systemctl restart "$s" || true
  fi
done
