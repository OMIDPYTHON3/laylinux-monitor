#!/usr/bin/env python3
"""AMO Backend client example — no dependencies.

Start the daemon first:  amo-backend
Then:                    python3 examples/python_client.py
"""
import json
import urllib.request

BASE = "http://127.0.0.1:9777"
# If the daemon runs with AMO_API_TOKEN, add: HEADERS = {"X-API-Key": "..."}
HEADERS = {}


def get(path):
    req = urllib.request.Request(BASE + path, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=5) as r:
        return json.loads(r.read())


hw = get("/api/v1/hardware")
print("CPU:", hw["cpu"]["model"], "| cores:", hw["cpu"]["cores"])
print("RAM total GB:", round(hw["memory_total"] / 1e9, 1))
print("GPUs:", [g["name"] for g in hw["gpu"]] or "none readable")

snap = get("/api/v1/snapshot")
print(f"CPU {snap['cpu']['usage']:.0f}%  RAM used "
      f"{snap['memory']['used'] / 1e9:.1f} GB  "
      f"down {snap['network']['down_bps'] / 1e6:.2f} MB/s")

# Live stream (SSE): uncomment to watch snapshots arrive every second
# req = urllib.request.Request(BASE + "/api/v1/stream", headers=HEADERS)
# with urllib.request.urlopen(req) as r:
#     for line in r:
#         if line.startswith(b"data: "):
#             print(json.loads(line[6:])["cpu"]["usage"])
