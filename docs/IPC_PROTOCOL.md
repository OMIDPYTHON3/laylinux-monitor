# Unix Socket IPC Protocol

Default socket: `/run/amo-monitor/monitor.sock` (mode 0660).
Framing: newline-delimited JSON, one request per line, one response per
line. Multiple concurrent clients; requests capped at 64 KiB.

Requests:
```json
{"action":"get","metrics":["cpu.usage","cpu.temperature","gpu.usage","ram.usage"]}
{"action":"get"}                                  // all sensor values
{"action":"list"}                                 // full sensor registry
{"action":"snapshot"}                             // full snapshot document
{"action":"processes"} {"action":"system"} {"action":"hardware"} {"action":"services"}
{"action":"ping"}                                 // latency + packet loss
{"action":"stream","metrics":["cpu.usage"],"interval_ms":1000}
```

Response to `get`/`stream`:
```json
{"timestamp":1798410000,"sensors":{"cpu.usage":42.5,"cpu.temperature":54.5}}
```
Unavailable metrics are `null`. Unknown IDs are `null` in `get` and carry
an `error` field in registry form. Any language with Unix sockets + JSON
can implement a client; see examples/ (Python, C, Go, Rust).
