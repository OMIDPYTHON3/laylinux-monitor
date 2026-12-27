#!/bin/sh
# AMO Monitor installer: /opt/amo/bin/amo-monitor, /etc/amo-monitor/, systemd.
# Usage: sudo sh packaging/install.sh [path-to-binary]
set -eu
BIN="${1:-./target/release/amo-monitor}"
[ -f "$BIN" ] || { echo "binary not found: $BIN (cargo build --release first)" >&2; exit 1; }
install -d /opt/amo/bin /etc/amo-monitor
install -m 755 "$BIN" /opt/amo/bin/amo-monitor
if [ ! -f /etc/amo-monitor/config.toml ]; then
  install -m 644 config.toml /etc/amo-monitor/config.toml 2>/dev/null || true
fi
if [ -d /etc/systemd/system ]; then
  install -m 644 packaging/amo-monitor.service /etc/systemd/system/amo-monitor.service
  systemctl daemon-reload || true
  echo "Enable the daemon:  systemctl enable --now amo-monitor"
fi
echo "Installed: /opt/amo/bin/amo-monitor"
echo "Try:       /opt/amo/bin/amo-monitor --all --json"
