"""AMO Monitor Python SDK.

Talks to the amo-monitor daemon over its Unix socket (default) or the
optional HTTP API. No third-party dependencies.

    from amo_monitor import AmoMonitor

    monitor = AmoMonitor()                 # unix socket
    # monitor = AmoMonitor(http="http://127.0.0.1:8765", api_key="...")

    print(monitor.cpu.usage)
    print(monitor.cpu.temperature)         # None when unavailable
    print(monitor.gpu.usage)
    print(monitor.ram.used)
    print(monitor.network.download)
    print(monitor.all())
    print(monitor.get(["cpu.usage", "ram.usage"]))
    for sample in monitor.stream(["cpu.usage"], interval_ms=1000):
        print(sample)
"""

import json
import socket
import urllib.request

DEFAULT_SOCKET = "/run/amo-monitor/monitor.sock"


class AmoError(Exception):
    pass


class _Section:
    """Attribute access to metrics of one section, e.g. monitor.cpu.usage."""

    def __init__(self, client, prefix, aliases=None):
        self._client = client
        self._prefix = prefix
        self._aliases = aliases or {}

    def __getattr__(self, name):
        metric = self._aliases.get(name, f"{self._prefix}.{name}")
        return self._client.get([metric])["sensors"].get(metric)


class AmoMonitor:
    def __init__(self, socket_path=DEFAULT_SOCKET, http=None,
                 api_key=None, timeout=5.0):
        self.socket_path = socket_path
        self.http = http.rstrip("/") if http else None
        self.api_key = api_key
        self.timeout = timeout
        self.cpu = _Section(self, "cpu", {"temperature": "cpu.temperature"})
        self.gpu = _Section(self, "gpu", {
            "temperature": "gpu.temperature",
            "vram": "gpu.vram.used",
            "vram_used": "gpu.vram.used",
            "vram_total": "gpu.vram.total",
        })
        self.ram = _Section(self, "ram")
        self.disk = _Section(self, "disk")
        self.network = _Section(self, "network")
        self.battery = _Section(self, "battery", {"level": "battery.level"})
        self.fan = _Section(self, "fan")

    # ---- transport ----
    def _request(self, payload):
        if self.http:
            return self._http_request(payload)
        try:
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                sock.connect(self.socket_path)
                sock.sendall((json.dumps(payload) + "\n").encode())
                buf = b""
                while not buf.endswith(b"\n"):
                    chunk = sock.recv(65536)
                    if not chunk:
                        break
                    buf += chunk
        except OSError as e:
            raise AmoError(
                f"cannot reach amo-monitor daemon at {self.socket_path}: {e}. "
                "Start it with: amo-monitor --daemon") from e
        return json.loads(buf.decode())

    def _http_request(self, payload):
        action = payload.get("action", "get")
        path = {
            "get": "/api/v1/snapshot",
            "snapshot": "/api/v1/all",
            "list": "/api/v1/sensors",
            "processes": "/api/v1/processes",
            "system": "/api/v1/system",
            "hardware": "/api/v1/hardware",
        }.get(action, "/api/v1/all")
        headers = {"X-API-Key": self.api_key} if self.api_key else {}
        req = urllib.request.Request(self.http + path, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read())
        except OSError as e:
            raise AmoError(f"HTTP request to {self.http} failed: {e}") from e
        if action == "get":
            # HTTP returns a snapshot; extract requested metrics client-side
            metrics = payload.get("metrics")
            if not metrics:
                return data
            flat = _flatten_snapshot(data)
            return {"sensors": {m: flat.get(m) for m in metrics}}
        return data

    # ---- public API ----
    def get(self, metrics):
        """Bulk metric read: monitor.get(['cpu.usage', 'ram.usage'])"""
        return self._request({"action": "get", "metrics": list(metrics)})

    def all(self):
        """Full live snapshot document."""
        return self._request({"action": "snapshot"})

    def sensors(self):
        """Discover every sensor in the registry."""
        return self._request({"action": "list"})["sensors"]

    def hardware(self):
        return self._request({"action": "hardware"})

    def processes(self):
        return self._request({"action": "processes"})

    def system(self):
        return self._request({"action": "system"})

    def stream(self, metrics=None, interval_ms=1000):
        """Yield {'timestamp':..., 'sensors': {...}} dicts forever (IPC)."""
        if self.http:
            raise AmoError("stream() needs the Unix socket transport")
        payload = {"action": "stream", "interval_ms": interval_ms}
        if metrics:
            payload["metrics"] = list(metrics)
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
            sock.connect(self.socket_path)
            sock.sendall((json.dumps(payload) + "\n").encode())
            buf = b""
            while True:
                chunk = sock.recv(65536)
                if not chunk:
                    break
                buf += chunk
                while b"\n" in buf:
                    line, buf = buf.split(b"\n", 1)
                    if line.strip():
                        yield json.loads(line.decode())


def _flatten_snapshot(snap):
    """Best-effort metric-id extraction from a snapshot (HTTP mode)."""
    cpu = snap.get("cpu", {})
    mem = snap.get("memory", {})
    gpu = (snap.get("gpu") or [{}])[0]
    net = snap.get("network", {})
    disk = snap.get("disk", {})
    total = mem.get("total") or 0
    return {
        "cpu.usage": cpu.get("usage"),
        "cpu.temperature": cpu.get("temp"),
        "cpu.power": cpu.get("power_w"),
        "cpu.frequency": cpu.get("freq_mhz"),
        "gpu.usage": gpu.get("usage"),
        "gpu.temperature": gpu.get("temp"),
        "gpu.power": gpu.get("power_w"),
        "gpu.vram.used": gpu.get("vram_used"),
        "ram.usage": (mem.get("used", 0) / total * 100) if total else None,
        "ram.used": mem.get("used"),
        "ram.free": mem.get("free"),
        "ram.available": mem.get("available"),
        "disk.read": disk.get("read_bps"),
        "disk.write": disk.get("write_bps"),
        "network.download": net.get("down_bps"),
        "network.upload": net.get("up_bps"),
    }


__all__ = ["AmoMonitor", "AmoError"]
