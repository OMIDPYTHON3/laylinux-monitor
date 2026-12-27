#!/bin/sh
set -eu
systemctl disable --now amo-monitor 2>/dev/null || true
rm -f /etc/systemd/system/amo-monitor.service /opt/amo/bin/amo-monitor
systemctl daemon-reload 2>/dev/null || true
echo "AMO Monitor removed. Config kept in /etc/amo-monitor (delete manually if wanted)."
