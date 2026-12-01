# hfpf — Higgsfield project prompt fetcher (v0.1.7, 2026-11-30; prototype since v0.1.0)

Read-only, resumable, self-verifying. Script does bulk fetch; agent only reads `status` / `verify`.

## Routes (all sanctioned)
- `ingest` (files transport): agent makes MCP calls with write_to_file=true, script ingests. No new credential. Same speed as today.
- `fetch` (mcp-http transport): script is its own MCP client of https://mcp.higgsfield.ai/mcp (public, documented),
  authorised by the owner via the server's own OAuth device-code grant (`hfpf auth login`). Token in
  ~/.config/hfpf/token.json (0600), never printed/logged. NOT YET RUN: needs Neon's sign-in.
- Server caps prompts at 16,384 chars and returns `prompt_truncated: true`; no client can bypass this.

## Typical use
    S=/path/to/store
    hfpf.py --store $S init --project-id <PID> --workspace-id <WS>
    hfpf.py --store $S seed --from-dir <phase_b v2 dir> --folder-tree <folder_tree.json>   # copy, read-only on source
    hfpf.py auth login                    # owner confirms code in browser (one time)
    hfpf.py --store $S fetch --concurrency 4 --max-rps 3 --max-items 200   # loop: plan->fetch->ingest->verify
    hfpf.py --store $S verify --expect-placements 14361
    hfpf.py --store $S export-phase-b --phase-b-v2 <v2 dir> --out <empty dir>   # then: phase_b.py ingest <dir>

Safety: tool allowlist (list_folders, list_project_assets, get_project_asset_prompt, get_project, list_workspaces);
exclude list always contains 01M8NE7DND81MZBJZ9J2SAN6T5; single-writer flock; atomic write (tmp+fsync+rename+dir fsync);
old versions kept in prompts_history/ (never overwritten); verify exits 2 on any mismatch.

TODO before live use: `inventory` command (list_folders/list_project_assets crawl) for new projects; CIMD client-id
document (DCR is switched off 2027-01-01); confirm server rate limits on a 20-item canary.

## Changelog
- 0.1.1 (16:2x): device flow unsupported for DCR clients -> auth login = auth code + PKCE, loopback 127.0.0.1:8765.
- 0.1.2 (16:40): --skip-v2 (read-only skip of Phase B v2 stored/planned ids), --only-ids, max-items cap, latency/rate-limit header logging, `tools` probe.
  Bug found in trial: SSE body decoded as ISO-8859-1 -> mojibake. Fixed (utf-8 + multi-line SSE data). 12 affected records
  moved to stores/passport_rush_20261130/quarantine_sse_latin1_20261130/ with tombstone rows in index.jsonl, then refetched;
  verify now flags mojibake_suspect.
- 0.1.3 (17:33): per-item retry/backoff for network exceptions, 429, 5xx; one item can never kill the run (`--max-errors`, `--max-429`).
- 0.1.4 (17:44): incremental SSE parse + soft wall-clock deadline (75 s) checked between chunks.
  Failure seen 19:02-19:28: all 3 workers blocked in `HTTPResponse._read_status` (waiting for the status line,
  before any SSE code runs) for ~26 min despite the (15, 60) s per-read timeout; one earlier batch took 2,127 s.
  The soft deadline never got control. Run killed 19:29; store verify PASS (9,638 stored).
- 0.1.5 (19:4x): real hard per-call deadline (`HARD_DEADLINE`, default 90 s, env `HFPF_HARD_DEADLINE`).
  Each HTTP call runs in a daemon thread; the caller waits at most the deadline. On expiry a watchdog
  `shutdown()`s every socket the call checked out (tracked via a requests adapter whose urllib3 pools register
  connections per call), which wakes any blocked recv/poll; the call is abandoned and raises `HardDeadline`
  (retryable: backoff, up to 6 attempts, then a counted per-item error). Outer guard in `fetch`: an item running
  longer than `ITEM_BUDGET` (770 s incl. retries) is abandoned as an error, so nothing can block a batch.
  `McpHttp(url=, token=, init=)` for tests. Test: `python3 tests/test_hard_deadline.py` (local servers: silent,
  keep-alive forever, 1-byte trickle, normal) -> ALL PASS, each hang abandoned at 3.0 s with the worker unblocked.
  Old versions kept: hfpf.py.v0.1.0.bak, hfpf.py.v0.1.1.bak, hfpf_v0.1.2.py, hfpf_v0.1.3.py, hfpf_v0.1.4.py.
- 0.1.6 (19:5x): ROOT CAUSE of both stalls (19:02-19:28 and 19:39-19:50): the box VM is snapshotted/frozen
  when no agent is active (dmesg: "crng reseeded due to virtual machine fork" at 19:48:41 etc.). While frozen
  nothing runs and CLOCK_MONOTONIC stops; on resume the wall clock jumps, open TLS connections are dead, and every
  monotonic timeout (socket read, v0.1.5 `Event.wait(90)`) still has its full time left. v0.1.5 actually recovered
  by itself 90 s after the 19:48:41 resume (batch_sec 642, verify PASS) - the deadline worked, the box was asleep.
  Fixes: watchdog waits in 1 s slices and fires on monotonic OR wall deadline, and immediately on a freeze/resume
  clock jump (> 5 s; `HardDeadline.resumed`); fresh requests Session after every deadline hit; 60 s cool-down
  after 2 consecutive hits; MCP 404 on session id -> re-initialize once; monotonic rate limiter.
  Slow/stable defaults: --concurrency 1 --max-rps 1 --jitter 0.5 --cooldown 60. ITEM_BUDGET 1200 s.
  Batch log lines add deadline_hits / session_resets. No anti-detection: honest User-Agent hfpf/<version>,
  owner's own OAuth token, no fingerprint changes.
  New: supervise.py - restarts fetch when calls.jsonl has not grown for --stall-sec (default 300) of monotonic
  time (a freeze never triggers a false restart), runs verify after each child, stops after --max-noprogress
  (default 3) runs without new index lines, or on finish / verify FAIL / auth failure.
      nohup python3 supervise.py --store $S --log run.log -- --concurrency 2 --max-rps 1 --skip-v2 <v2> &
  Tests: tests/test_hard_deadline.py (adds freeze_resume, v0.1.5 control, reset_cooldown) and
  tests/test_supervisor.py (fake tool; stall -> restart -> stop after N no-progress runs). All PASS.
  Note: the supervisor cannot make progress while the box itself is frozen; the fetch only advances while the box
  is awake, and recovers within ~1-2 s after each resume.
- 0.1.7 (22:0x): `foreign_done` / `--skip-v2` no longer treats `next_batch.json` planned ids as done.
  A stale plan left after the agent fetcher stopped was hiding 50 still-fetchable missing sources
  (the other 889 of 939 hfpf-pending sources were already stored in Phase B v2 after the 16:40 seed,
  and are correctly skipped). Only prompt files and prompt_index.jsonl count as stored. Concurrent
  double-fetch of the same id stays safe (ingest is idempotent). Test: tests/test_skip_v2_stale_plan.py.
  Old 0.1.6 kept as hfpf_v0.1.6.py.
