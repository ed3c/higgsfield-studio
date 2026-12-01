#!/usr/bin/env python3
"""v0.1.6: supervisor restarts a stalled fetch and stops after N no-progress runs. Uses a fake hfpf (no network)."""
import json, subprocess, sys, tempfile, textwrap
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
d = Path(tempfile.mkdtemp())
(d / "store").mkdir()
fake = d / "fake_hfpf.py"
fake.write_text(textwrap.dedent('''
    import sys, time, pathlib
    st = pathlib.Path(sys.argv[sys.argv.index("--store") + 1])
    if "verify" in sys.argv:
        print('{"verify": "PASS"}'); sys.exit(0)
    cnt = st / "runs"; n = int(cnt.read_text()) if cnt.exists() else 0; cnt.write_text(str(n + 1))
    if n == 0:  # first run: makes progress, then hangs forever (the stall)
        with open(st / "calls.jsonl", "a") as f: f.write("{}\\n")
        with open(st / "index.jsonl", "a") as f: f.write("{}\\n")
    time.sleep(10**6)
'''))
log = d / "sup.log"
r = subprocess.run([sys.executable, str(HERE / "supervise.py"), "--store", str(d / "store"), "--log", str(log),
                    "--hfpf", str(fake), "--stall-sec", "3", "--poll", "0.5", "--restart-wait", "0.5",
                    "--max-noprogress", "2", "--", "--batch", "1"], timeout=60)
ev = [json.loads(l) for l in log.read_text().splitlines() if l.startswith("{")]
kinds = [e["event"] for e in ev]
stalls = kinds.count("stall_detected"); starts = kinds.count("child_start")
ok = r.returncode == 4 and stalls == 3 and starts == 3 and ev[-1]["event"] == "supervisor_stop"
print(json.dumps({"rc": r.returncode, "child_starts": starts, "stalls_detected": stalls,
                  "stop_reason": ev[-1].get("reason"), "PASS": ok}, ensure_ascii=False))
sys.exit(0 if ok else 1)
