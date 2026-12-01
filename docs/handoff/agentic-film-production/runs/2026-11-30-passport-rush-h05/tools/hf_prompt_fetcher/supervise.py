#!/usr/bin/env python3
"""hfpf supervisor (v0.1.6) — restarts `hfpf.py fetch` if it stops making progress.

  python3 supervise.py --store <store> [--stall-sec 300] [--max-noprogress 3] -- <fetch args...>

* Progress = calls.jsonl grows. If it does not grow for --stall-sec seconds of *monotonic* time, the fetch
  child is stopped (SIGTERM, then SIGKILL), `hfpf.py verify` is run (stop on FAIL), and fetch restarts.
  Monotonic time does not advance while the box VM is frozen, so a freeze/resume never causes a false restart.
* Stops after --max-noprogress consecutive child runs that added no new index.jsonl lines.
* Stops on: child exit 0 (nothing left to plan), exit 2 (verify FAIL), auth failure.
* Read-only tool by construction: it only runs hfpf.py (which has its own read-only allowlist and the
  01M8NE7DND81MZBJZ9J2SAN6T5 exclusion). Logs contain no prompt text and no tokens.
"""
import argparse, json, os, signal, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def log(fp, **kw):
    kw = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "sup": True, **kw}
    fp.write(json.dumps(kw, ensure_ascii=False) + "\n"); fp.flush()


def lines(p: Path) -> int:
    try:
        with open(p, "rb") as f:
            return sum(1 for _ in f)
    except FileNotFoundError:
        return 0


def size(p: Path) -> int:
    try:
        return p.stat().st_size
    except FileNotFoundError:
        return 0


def stop(child, grace=15):
    if child.poll() is None:
        child.send_signal(signal.SIGTERM)
        try:
            child.wait(grace)
        except subprocess.TimeoutExpired:
            child.kill(); child.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--store", required=True)
    ap.add_argument("--log", required=True, help="supervisor + fetch output (appended)")
    ap.add_argument("--stall-sec", type=float, default=300)
    ap.add_argument("--max-noprogress", type=int, default=3)
    ap.add_argument("--restart-wait", type=float, default=30)
    ap.add_argument("--poll", type=float, default=10)
    ap.add_argument("--hfpf", default=str(HERE / "hfpf.py"), help="tool path (tests use a fake)")
    ap.add_argument("fetch_args", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    fargs = a.fetch_args[1:] if a.fetch_args[:1] == ["--"] else a.fetch_args
    store = Path(a.store)
    calls, index = store / "calls.jsonl", store / "index.jsonl"
    fp = open(a.log, "a", buffering=1)
    child = None

    def on_term(*_):
        if child is not None:
            stop(child)
        log(fp, event="supervisor_terminated"); sys.exit(143)
    signal.signal(signal.SIGTERM, on_term)

    noprog, run = 0, 0
    log(fp, event="supervisor_start", pid=os.getpid(), stall_sec=a.stall_sec, max_noprogress=a.max_noprogress, fetch_args=fargs)
    while True:
        run += 1
        idx0 = lines(index)
        child = subprocess.Popen([sys.executable, "-u", a.hfpf, "--store", str(store), "fetch", *fargs],
                                 cwd=str(HERE), stdout=fp, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        log(fp, event="child_start", run=run, child_pid=child.pid, index_lines=idx0)
        last_size, last_change = size(calls), time.monotonic()
        stalled = False
        while child.poll() is None:
            time.sleep(a.poll)
            sz = size(calls)
            if sz != last_size:
                last_size, last_change = sz, time.monotonic()
            elif time.monotonic() - last_change > a.stall_sec:
                stalled = True
                log(fp, event="stall_detected", run=run, child_pid=child.pid, idle_sec=round(time.monotonic() - last_change))
                stop(child)
                break
        rc = child.returncode
        idx1 = lines(index)
        gained = idx1 - idx0
        noprog = 0 if gained > 0 else noprog + 1
        log(fp, event="child_exit", run=run, rc=rc, stalled=stalled, index_lines=idx1, gained=gained, noprogress_runs=noprog)
        v = subprocess.run([sys.executable, a.hfpf, "--store", str(store), "verify"],
                           cwd=str(HERE), capture_output=True, text=True)
        log(fp, event="verify", rc=v.returncode, out=v.stdout.strip()[-400:])
        if v.returncode != 0:
            log(fp, event="supervisor_stop", reason="verify FAIL"); sys.exit(2)
        if not stalled and rc == 0:
            log(fp, event="supervisor_stop", reason="fetch finished (nothing left to plan)"); sys.exit(0)
        if not stalled and rc == 2:
            log(fp, event="supervisor_stop", reason="fetch verify FAIL"); sys.exit(2)
        tail = Path(a.log).read_text(errors="replace")[-2000:]
        if not stalled and "auth" in tail.lower() and "stopping" in tail.lower():
            log(fp, event="supervisor_stop", reason="auth failure; owner must re-login"); sys.exit(3)
        if noprog >= a.max_noprogress:
            log(fp, event="supervisor_stop", reason=f"{noprog} consecutive runs without progress"); sys.exit(4)
        time.sleep(a.restart_wait)


if __name__ == "__main__":
    main()
