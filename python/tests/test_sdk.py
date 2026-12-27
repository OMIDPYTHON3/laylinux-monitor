"""SDK tests against a fake IPC server (no daemon needed).

Run: python3 -m pytest python/tests  (or plain python3 this file)
"""
import json
import os
import socket
import sys
import tempfile
import threading

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from amo_monitor import AmoMonitor  # noqa: E402


def fake_daemon(path):
    if os.path.exists(path):
        os.remove(path)
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(path)
    srv.listen(5)
    while True:
        conn, _ = srv.accept()
        data = conn.recv(65536)
        req = json.loads(data.decode().strip())
        if req["action"] == "get":
            resp = {"timestamp": 1,
                    "sensors": {m: 42.5 for m in req["metrics"]}}
        elif req["action"] == "snapshot":
            resp = {"cpu": {"usage": 42.5}}
        else:
            resp = {"sensors": []}
        conn.sendall((json.dumps(resp) + "\n").encode())
        conn.close()


def test_sdk():
    path = os.path.join(tempfile.mkdtemp(), "monitor.sock")
    threading.Thread(target=fake_daemon, args=(path,), daemon=True).start()
    import time
    time.sleep(0.2)
    m = AmoMonitor(socket_path=path)
    assert m.cpu.usage == 42.5
    assert m.get(["cpu.usage", "ram.usage"])["sensors"]["ram.usage"] == 42.5
    assert m.all()["cpu"]["usage"] == 42.5
    print("sdk tests ok")


if __name__ == "__main__":
    test_sdk()
