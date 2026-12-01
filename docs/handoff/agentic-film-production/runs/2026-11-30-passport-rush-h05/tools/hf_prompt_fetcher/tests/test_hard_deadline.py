#!/usr/bin/env python3
"""v0.1.5 test: a hanging server can never block an hfpf call past HARD_DEADLINE.

Local only (127.0.0.1), no token, no network. Scenarios:
  silent      : accepts TCP, never sends a status line (the 2026-11-30 19:02 hang: _read_status)
  keepalive   : 200 text/event-stream, then SSE comment keep-alive bytes forever (defeats per-read timeout)
  trickle     : 200 text/event-stream, then 1 byte of a data line every 0.2 s forever
  ok          : normal SSE response -> returns the JSON-RPC message (no regression)
v0.1.6 additions (the 19:39-19:50 stall: box VM frozen, CLOCK_MONOTONIC stopped, so every monotonic
timeout - socket, Event.wait(90) - stretched by the whole freeze; wall clock jumped on resume):
  freeze_resume       : silent server, deadline 30 s, wall clock jumps +600 s after 1.5 s -> must abandon
                        within ~3 s with HardDeadline(resumed=True)
  freeze_v015_control : same scenario against hfpf_v0.1.5.py (deadline 6 s) -> waits the full 6 s
                        monotonic (documents the bug; informational)
  reset_cooldown      : 2 consecutive deadline hits -> fresh Session each time, then a cool-down pause
                        before the next call
Run: python3 tests/test_hard_deadline.py
"""
import json, socket, socketserver, sys, threading, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import hfpf  # noqa: E402

DEADLINE = 3.0
hfpf.HARD_DEADLINE = DEADLINE
hfpf.CALL_DEADLINE = 10_000.0      # disable the v0.1.4 soft check so only the hard watchdog is tested
hfpf.HTTP_TIMEOUT = (5, 60)        # per-read timeout far longer than the deadline
STOP = threading.Event()


class H(socketserver.BaseRequestHandler):
    def handle(self):
        mode = self.server.mode
        self.request.settimeout(1)
        try:
            self.request.recv(65536)
        except OSError:
            return
        hdr = b"HTTP/1.1 200 OK\r\nContent-Type: text/event-stream\r\nTransfer-Encoding: chunked\r\n\r\n"
        def chunk(b): return b"%x\r\n" % len(b) + b + b"\r\n"
        try:
            if mode == "silent":
                while not STOP.wait(0.2):
                    pass
            elif mode == "keepalive":
                self.request.sendall(hdr)
                while not STOP.wait(0.2):
                    self.request.sendall(chunk(b": keep-alive\n\n"))
            elif mode == "trickle":
                self.request.sendall(hdr)
                for ch in b'data: {"jsonrpc":"2.0","id":1,"result":{"content":[{"type":"text","text":"' + b"x" * 10**6:
                    if STOP.wait(0.2):
                        break
                    self.request.sendall(chunk(bytes([ch])))
            elif mode == "ok":
                msg = json.dumps({"jsonrpc": "2.0", "id": 1, "result": {"content": [{"type": "text", "text": "hello"}]}})
                self.request.sendall(hdr + chunk(f"data: {msg}\n\n".encode()) + b"0\r\n\r\n")
        except OSError:
            pass


def server(mode):
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), H)
    srv.daemon_threads = True
    srv.mode = mode
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def client(port):
    c = hfpf.McpHttp(0, url=f"http://127.0.0.1:{port}/mcp", token={"access_token": "test"}, init=False)
    c.sid = "test"
    return c


def live_call_threads():
    return [t for t in threading.enumerate() if t.name == "hfpf-call" and t.is_alive()]


class FakeTime:
    """Shim for the `time` module seen by hfpf: wall clock can jump while monotonic keeps running."""
    def __init__(self, real):
        self._real, self.off = real, 0.0
    def time(self):
        return self._real.time() + self.off
    def __getattr__(self, k):
        return getattr(self._real, k)


def freeze_case(mod, deadline):
    import time as real_time
    ft = FakeTime(real_time)
    mod.time = ft
    old = mod.HARD_DEADLINE
    mod.HARD_DEADLINE = deadline
    srv = server("silent")
    try:
        c = mod.McpHttp(0, url=f"http://127.0.0.1:{srv.server_address[1]}/mcp", token={"access_token": "t"}, init=False)
        threading.Timer(1.5, lambda: setattr(ft, "off", 600.0)).start()
        t0 = real_time.monotonic()
        err = None
        try:
            c.call("get_project_asset_prompt", {"placement_id": "p"})
        except Exception as e:  # noqa: BLE001
            err = e
        return err, real_time.monotonic() - t0
    finally:
        mod.time = real_time
        mod.HARD_DEADLINE = old
        srv.shutdown()


def main():
    results, ok_all = [], True
    # --- v0.1.6: freeze/resume ---
    err, el = freeze_case(hfpf, 30.0)
    passed = isinstance(err, hfpf.HardDeadline) and getattr(err, "resumed", False) and el < 4.0
    ok_all &= passed
    results.append({"mode": "freeze_resume", "elapsed_s": round(el, 2), "error": type(err).__name__ if err else None,
                    "msg": str(err)[:100] if err else None, "PASS": passed})
    v015 = Path(__file__).resolve().parents[1] / "hfpf_v0.1.5.py"
    if v015.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location("hfpf_v015", v015)
        old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
        old.HTTP_TIMEOUT, old.CALL_DEADLINE = (5, 60), 10_000.0
        err, el = freeze_case(old, 6.0)
        results.append({"mode": "freeze_v015_control", "elapsed_s": round(el, 2),
                        "note": "v0.1.5 ignores the wall jump and waits the full monotonic deadline (bug reproduced)"
                        if el >= 5.9 else "unexpected", "informational": True})
    # --- v0.1.6: fresh Session after each deadline hit, cool-down after 2 consecutive ---
    hfpf.HARD_DEADLINE = 1.5
    srv = server("silent")
    c = hfpf.McpHttp(0, url=f"http://127.0.0.1:{srv.server_address[1]}/mcp", token={"access_token": "t"}, init=False,
                     cooldown=2.5, cooldown_after=2)
    sessions = [id(c.s)]
    for _ in range(2):
        try:
            c.call("get_project_asset_prompt", {"placement_id": "p"})
        except hfpf.HardDeadline:
            pass
        sessions.append(id(c.s))
    t0 = time.monotonic()
    try:
        c.call("get_project_asset_prompt", {"placement_id": "p"})
    except hfpf.HardDeadline:
        pass
    el3 = time.monotonic() - t0
    passed = (c.session_resets == 3 and len(set(sessions)) == 3 and c.deadline_hits == 3 and el3 >= 2.5 + 1.5 - 0.3)
    ok_all &= passed
    results.append({"mode": "reset_cooldown", "session_resets": c.session_resets, "distinct_sessions": len(set(sessions)),
                    "third_call_s": round(el3, 2), "expect_ge_s": 3.7, "PASS": passed})
    srv.shutdown()
    hfpf.HARD_DEADLINE = DEADLINE
    for mode in ("silent", "keepalive", "trickle"):
        srv = server(mode)
        c = client(srv.server_address[1])
        t0 = time.time()
        err = None
        try:
            c.call("get_project_asset_prompt", {"placement_id": "p"})
        except Exception as e:  # noqa: BLE001
            err = e
        dt_ = time.time() - t0
        time.sleep(0.5)
        passed = (isinstance(err, hfpf.HardDeadline) and DEADLINE <= dt_ < DEADLINE + 2.5
                  and isinstance(err, hfpf.net_exceptions()) and not live_call_threads())
        ok_all &= passed
        results.append({"mode": mode, "elapsed_s": round(dt_, 2), "error": type(err).__name__ if err else None,
                        "msg": str(err)[:90] if err else None, "retryable": isinstance(err, hfpf.net_exceptions()),
                        "worker_thread_unblocked": not live_call_threads(), "PASS": passed})
        srv.shutdown()
    srv = server("ok")
    t0 = time.time()
    out = client(srv.server_address[1]).call("get_project_asset_prompt", {"placement_id": "p"})
    passed = out == "hello" and time.time() - t0 < 2
    ok_all &= passed
    results.append({"mode": "ok", "elapsed_s": round(time.time() - t0, 2), "result": out, "PASS": passed})
    srv.shutdown()
    STOP.set()
    for r in results:
        print(json.dumps(r, ensure_ascii=False))
    print("ALL PASS" if ok_all else "FAIL")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
