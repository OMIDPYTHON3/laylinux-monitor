# AMO Monitor — Hardware Monitoring Engine

Professional Linux hardware monitoring **backend** in Rust. No GUI, no
web frontend, no browser. One engine + central sensor registry + shared
cache, consumed through CLI, Unix socket IPC, optional HTTP/WebSocket,
a Python SDK, and a Rust library.

```
amo-monitor --all --json
amo-monitor --cpu-temp
amo-monitor --all --watch --json --interval 1000
amo-monitor --daemon                      # Unix IPC, no HTTP
amo-monitor --daemon --web-on             # + optional HTTP/WebSocket
```

## Quick start

```sh
cargo build --release
./target/release/amo-monitor --all --pretty
./target/release/amo-monitor --daemon --socket /tmp/amo.sock &
python3 -c "
import sys; sys.path.insert(0,'python')
from amo_monitor import AmoMonitor
m = AmoMonitor(socket_path='/tmp/amo.sock')
print(m.cpu.usage, m.ram.used)
"
```

Install: `sudo sh packaging/install.sh` →
`/opt/amo/bin/amo-monitor`, config `/etc/amo-monitor/config.toml`,
socket `/run/amo-monitor/monitor.sock`, systemd unit included.

## Interfaces

- **CLI** — every section and individual metric, `--json` / `--pretty` /
  `--watch` JSONL. See [docs/CLI.md](docs/CLI.md).
- **Unix IPC** — newline-delimited JSON, concurrent clients, streaming.
  See [docs/IPC_PROTOCOL.md](docs/IPC_PROTOCOL.md).
- **HTTP/WebSocket (optional)** — off by default, `--web-on`,
  localhost by default, `AMO_API_TOKEN` auth. See [docs/API.md](docs/API.md).
- **Python SDK** — `python/amo_monitor/`, zero dependencies.
  See [docs/PYTHON_SDK.md](docs/PYTHON_SDK.md).
- **Rust library** — `amo_backend::Engine`, `amo_backend::registry`.
- **Examples** — Python, C, Go, Rust clients in `examples/`.

Sensor IDs are stable (`cpu.temperature`, `gpu.usage`, …); discover
them with `amo-monitor --sensors --json`. Unavailable sensors report
`value: null, available: false` — never fake values.

Docs: [ARCHITECTURE](docs/ARCHITECTURE.md) · [API](docs/API.md) ·
[CLI](docs/CLI.md) · [SENSOR_REGISTRY](docs/SENSOR_REGISTRY.md) ·
[IPC_PROTOCOL](docs/IPC_PROTOCOL.md) · [INSTALL](docs/INSTALL.md) ·
[BUILD](docs/BUILD.md) · [PYTHON_SDK](docs/PYTHON_SDK.md) ·
[HARDWARE_SUPPORT](docs/HARDWARE_SUPPORT.md)

Targets: Linux amd64 + arm64, CI builds/tests both, Debian packages in
releases. License: MIT.
Repository: https://github.com/OMIDPYTHON3/laylinux-monitor
