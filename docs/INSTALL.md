# Install

```sh
cargo build --release
sudo sh packaging/install.sh        # /opt/amo/bin/amo-monitor
sudo systemctl enable --now amo-monitor
amo-monitor --all --json
```

Paths: binary `/opt/amo/bin/amo-monitor`, config
`/etc/amo-monitor/config.toml`, socket `/run/amo-monitor/monitor.sock`
(created by systemd RuntimeDirectory). Uninstall:
`sudo sh packaging/uninstall.sh`. Debian packages are produced by the
release workflow (amo-monitor_amd64.deb / amo-monitor_arm64.deb).
No root is needed to run the engine itself; the systemd unit uses
DynamicUser + sandboxing.
