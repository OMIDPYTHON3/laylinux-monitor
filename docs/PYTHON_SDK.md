# Python SDK

```python
import sys; sys.path.insert(0, "python")
from amo_monitor import AmoMonitor

monitor = AmoMonitor()                      # Unix socket
# monitor = AmoMonitor(http="http://127.0.0.1:8765", api_key="...")

print(monitor.cpu.usage)
print(monitor.cpu.temperature)              # None when unavailable
print(monitor.gpu.usage, monitor.gpu.hotspot)
print(monitor.ram.used, monitor.ram.free)
print(monitor.network.download, monitor.network.upload)
print(monitor.all())
print(monitor.get(["cpu.usage", "ram.usage"]))
print(monitor.sensors())                    # discovery
for sample in monitor.stream(["cpu.usage"], interval_ms=1000):
    print(sample)
```

No third-party dependencies. Errors raise `amo_monitor.AmoError` with a
hint to start the daemon. Timeouts via `AmoMonitor(timeout=5.0)`.
