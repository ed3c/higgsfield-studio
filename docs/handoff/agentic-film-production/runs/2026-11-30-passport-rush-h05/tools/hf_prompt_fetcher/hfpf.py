#!/usr/bin/env python3
"""hfpf — Higgsfield project prompt fetcher (read-only, resumable, self-verifying).

Bulk work is done by this script; an agent only reads `status` / `verify` output.

Read-only by construction: the only MCP tools this script will ever call are in
READ_ONLY_TOOLS. Anything else raises before a request is sent.

Transports
  files     : ingest result files produced elsewhere (e.g. an agent's MCP calls with
              write_to_file=true). Needs no credential. This is how today's Phase B works.
  mcp-http  : this script is its own MCP client of https://mcp.higgsfield.ai/mcp
              (the documented public endpoint), authorised by the owner through the
              server's own OAuth (device-code grant). Token lives in a 0600 file outside
              the store and is never printed or logged.

Store layout (compatible with passport_rush/inventory_mcp_20261130/v2/raw):
  <store>/config.json            project_id, workspace_id, exclude_ids (no secrets)
  <store>/placements.jsonl       inventory rows (placement_id, item_id, folder_id, path, ...)
  <store>/folders.json           folder_id -> {name, parent_folder_id, path}
  <store>/prompts/<placement>.json   raw get_project_asset_prompt response (same as v2/raw/prompts)
  <store>/prompts_history/<placement>.<sha12>.json  previous versions; never overwritten
  <store>/index.jsonl            append-only; v2 prompt_index fields + file_sha256, fetched_at
  <store>/calls.jsonl            append-only call log (no prompt text, no tokens)
  <store>/plan.json              current batch plan
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import fcntl
import hashlib
import json
import os
import random
import sys
import threading
import time
from pathlib import Path

VERSION = "0.1.7"
MCP_URL = "https://mcp.higgsfield.ai/mcp"
AUTH_ISSUER = "https://higgsfield.ai/_clerk"
PROMPT_CAP = 16384  # server-side cap observed on both Codex (Mac) and Cursor connectors
READ_ONLY_TOOLS = {"list_folders", "list_project_assets", "get_project_asset_prompt", "get_project", "list_workspaces"}
DEFAULT_EXCLUDE = ["01M8NE7DND81MZBJZ9J2SAN6T5"]
TOKEN_PATH = Path(os.environ.get("HFPF_TOKEN_FILE", str(Path.home() / ".config/hfpf/token.json")))
TZ = dt.timezone(dt.timedelta(hours=8))
HTTP_TIMEOUT = (15, 60)  # (connect, per-read) seconds; v0.1.3/0.1.4
CALL_DEADLINE = 75.0     # v0.1.4: soft wall-clock cap checked between SSE chunks
ITEM_BUDGET = 1200  # v0.1.6 (was 770 in v0.1.5): 6 x 90 s + backoff + cool-downs: max wall time per item incl. retries/backoff (outer guard)
HARD_DEADLINE = float(os.environ.get("HFPF_HARD_DEADLINE", "90"))  # v0.1.5: hard cap per HTTP call (watchdog)


RESUME_SKEW = 5.0  # v0.1.6: wall-vs-monotonic jump (s) that means the VM/box was frozen and resumed


class HardDeadline(Exception):
    """v0.1.5: a call exceeded HARD_DEADLINE; its sockets were shut down and the call abandoned.
    v0.1.6: also raised immediately when a VM freeze/resume is detected (`.resumed` is True)."""
    resumed = False


def wall_skew() -> float:
    """v0.1.6: time.time() - time.monotonic(). Constant while the machine runs; jumps by the frozen
    duration when the box VM is snapshotted/paused and resumed (CLOCK_MONOTONIC does not advance while
    frozen, so every socket/Event timeout silently stretches by the whole freeze)."""
    return time.time() - time.monotonic()


_CALL_CTX = threading.local()  # .conns: list of urllib3 connections used by the current call (watchdog targets)


def _tracked_adapter():
    """v0.1.5: requests adapter whose pools register every checked-out connection with the calling
    thread's call context, so a watchdog in another thread can shutdown() the socket. shutdown() wakes
    any thread blocked in recv/poll on it (status line, headers, SSE body), which a per-read timeout
    cannot guarantee (observed 19:02-19:28: 3 workers stuck in HTTPResponse._read_status for 26 min)."""
    from requests.adapters import HTTPAdapter
    from urllib3.connectionpool import HTTPConnectionPool, HTTPSConnectionPool

    def mk(base):
        class Tracked(base):
            def _get_conn(self, timeout=None):
                conn = super()._get_conn(timeout)
                lst = getattr(_CALL_CTX, "conns", None)
                if lst is not None:
                    lst.append(conn)
                return conn
        return Tracked

    pools = {"http": mk(HTTPConnectionPool), "https": mk(HTTPSConnectionPool)}

    class TrackedAdapter(HTTPAdapter):
        def init_poolmanager(self, *a, **kw):
            super().init_poolmanager(*a, **kw)
            self.poolmanager.pool_classes_by_scheme = dict(pools)
    return TrackedAdapter()


def _kill_conns(conns) -> int:
    import socket
    n = 0
    for c in list(conns):
        sk = getattr(c, "sock", None)
        if sk is None:
            continue
        try:
            sk.shutdown(socket.SHUT_RDWR)
            n += 1
        except OSError:
            pass
        try:
            sk.close()
        except OSError:
            pass
    return n


def run_with_hard_deadline(fn, deadline: float):
    """v0.1.5: run fn() in a daemon thread; wait at most `deadline` seconds. On expiry, shut down every
    socket the call touched (unblocks the thread), then raise HardDeadline. The caller never blocks
    longer than deadline (+ <=2s grace), whatever the server does (silence, keep-alive bytes, trickle)."""
    box: dict = {}
    conns: list = []
    done = threading.Event()

    def runner():
        _CALL_CTX.conns = conns
        try:
            box["v"] = fn()
        except BaseException as e:  # noqa: BLE001 - re-raised in caller thread
            box["e"] = e
        finally:
            _CALL_CTX.conns = None
            done.set()

    th = threading.Thread(target=runner, name="hfpf-call", daemon=True)
    m0, w0, k0 = time.monotonic(), time.time(), wall_skew()
    # v0.1.6: wait in 1 s slices. Fire when EITHER monotonic OR wall time exceeds the deadline, or when a
    # freeze/resume jump is seen (v0.1.5 used a single monotonic wait, which a VM freeze stretched to 10+ min).
    th.start()
    reason = None
    while not done.wait(min(1.0, deadline)):
        if abs(wall_skew() - k0) > RESUME_SKEW:
            reason = f"VM freeze/resume detected (clock jump {wall_skew() - k0:+.0f}s)"
        elif time.monotonic() - m0 > deadline or time.time() - w0 > deadline:
            reason = f"hard deadline {deadline:.0f}s exceeded"
        if reason:
            break
    if reason:
        killed = _kill_conns(conns)
        done.wait(2.0)  # let the thread unwind; it is a daemon either way and its result is discarded
        err = HardDeadline(f"{reason}; abandoned call, shut down {killed} socket(s)")
        err.resumed = reason.startswith("VM")
        raise err
    if "e" in box:
        raise box["e"]
    return box["v"]


def net_exceptions() -> tuple:
    """Transport-level failures that are retryable per item (v0.1.3)."""
    import requests
    return (requests.exceptions.Timeout, requests.exceptions.ConnectionError,
            requests.exceptions.ChunkedEncodingError, requests.exceptions.ContentDecodingError,
            HardDeadline, OSError)


def now() -> str:
    return dt.datetime.now(TZ).isoformat()


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_text(s: str) -> str:
    return sha256_bytes(s.encode("utf-8"))


# ---------------------------------------------------------------- atomic io
def atomic_write(path: Path, data: bytes, *, overwrite: bool = False, mode: int = 0o644) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not overwrite:
        raise FileExistsError(f"refusing to overwrite {path}")
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}.{threading.get_ident()}")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, path)
    dfd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(dfd)
    finally:
        os.close(dfd)


def append_jsonl(path: Path, rec: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    line = (json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    try:
        os.write(fd, line)
        os.fsync(fd)
    finally:
        os.close(fd)


def read_jsonl(path: Path) -> list[dict]:
    out = []
    if not path.exists():
        return out
    with path.open(encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                out.append(json.loads(ln))
            except json.JSONDecodeError:
                # a concurrently-appended partial last line in a foreign store; skip
                continue
    return out


class StoreLock:
    def __init__(self, store: Path):
        self.p = store / ".hfpf.lock"

    def __enter__(self):
        self.p.parent.mkdir(parents=True, exist_ok=True)
        self.fp = open(self.p, "a+")
        try:
            fcntl.flock(self.fp, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit("store is locked by another hfpf process (single writer)")
        return self

    def __exit__(self, *a):
        fcntl.flock(self.fp, fcntl.LOCK_UN)
        self.fp.close()


# ---------------------------------------------------------------- store
class Store:
    def __init__(self, root: Path):
        self.root = root
        self.cfg_p = root / "config.json"
        self.placements_p = root / "placements.jsonl"
        self.folders_p = root / "folders.json"
        self.prompts = root / "prompts"
        self.history = root / "prompts_history"
        self.index_p = root / "index.jsonl"
        self.calls_p = root / "calls.jsonl"
        self.plan_p = root / "plan.json"
        self._idx: dict[str, dict] | None = None

    def cfg(self) -> dict:
        if not self.cfg_p.exists():
            sys.exit(f"no store at {self.root}; run init first")
        return json.loads(self.cfg_p.read_text())

    def excluded(self, *ids) -> bool:
        ex = set(self.cfg().get("exclude_ids") or [])
        return any(i and any(e in str(i) for e in ex) for i in ids)

    def placements(self) -> dict[str, dict]:
        return {r["placement_id"]: r for r in read_jsonl(self.placements_p) if r.get("placement_id")}

    def index_latest(self) -> dict[str, dict]:
        if self._idx is None:
            self._idx = {}
            for r in read_jsonl(self.index_p):
                if r.get("tombstone"):
                    self._idx.pop(r["placement_id"], None)
                else:
                    self._idx[r["placement_id"]] = r
        return self._idx

    # -- the single entry point that writes a prompt record
    def put_prompt(self, raw_text: str, origin: str, placements: dict[str, dict]) -> str:
        data = extract_json(raw_text)
        if not data or data.get("error") or not data.get("details"):
            return "error"
        det = data["details"][0] or {}
        pid, src = det.get("id"), det.get("item_id")
        if not pid or self.excluded(pid, src):
            return "skipped"
        prompt = det.get("prompt") or ""
        trunc = bool(det.get("prompt_truncated"))
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        fp = self.prompts / f"{pid}.json"
        prev = self.index_latest().get(pid)
        if fp.exists():
            old = json.loads(fp.read_text(encoding="utf-8"))
            old_det = (old.get("details") or [{}])[0] or {}
            old_prompt = old_det.get("prompt") or ""
            if sha256_text(old_prompt) == sha256_text(prompt):
                return "same"
            if len(prompt) <= len(old_prompt) and not (old_det.get("prompt_truncated") and not trunc):
                # keep the longer/complete one; still preserve the new variant
                atomic_write(self.history / f"{pid}.{sha256_text(prompt)[:12]}.json", body, overwrite=True)
                return "kept"
            old_bytes = fp.read_bytes()
            atomic_write(self.history / f"{pid}.{sha256_text(old_prompt)[:12]}.json", old_bytes, overwrite=True)
            atomic_write(fp, body, overwrite=True)
            status = "replaced"
        else:
            atomic_write(fp, body)
            status = "new"
        pl = placements.get(pid) or {}
        rec = {
            "placement_id": pid,
            "item_id": src,
            "folder_id": det.get("folder_id") or pl.get("folder_id"),
            "path": pl.get("path"),
            "prompt_len": len(prompt),
            "prompt_truncated": trunc,
            "prompt_sha256": sha256_text(prompt),
            "file_sha256": sha256_bytes(body),
            "from": origin,
            "fetched_at": now(),
            **({"replaced": True, "old_len": prev.get("prompt_len")} if status == "replaced" and prev else {}),
        }
        append_jsonl(self.index_p, rec)
        self.index_latest()[pid] = rec
        return status


def extract_json(text: str):
    text = text.strip()
    try:
        return json.loads(text)
    except Exception:
        pass
    i = text.find("{")
    j = text.rfind("}")
    if i >= 0 and j > i:
        try:
            return json.loads(text[i:j + 1])
        except Exception:
            return None
    return None


# ---------------------------------------------------------------- MCP http client (own OAuth)
class Token:
    @staticmethod
    def load() -> dict:
        if not TOKEN_PATH.exists():
            sys.exit(f"no token; owner must run: hfpf auth login  (token file {TOKEN_PATH})")
        return json.loads(TOKEN_PATH.read_text())

    @staticmethod
    def save(tok: dict) -> None:
        TOKEN_PATH.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        atomic_write(TOKEN_PATH, json.dumps(tok).encode(), overwrite=True, mode=0o600)


def oauth_meta() -> dict:
    import requests
    return requests.get(f"{AUTH_ISSUER}/.well-known/oauth-authorization-server", timeout=20).json()


def cmd_auth(args) -> None:
    import requests
    if args.action == "status":
        if not TOKEN_PATH.exists():
            print("token: NONE")
            return
        t = json.loads(TOKEN_PATH.read_text())
        print(f"token: present  obtained_at={t.get('obtained_at')}  expires_at={t.get('expires_at')}  "
              f"refresh={'yes' if t.get('refresh_token') else 'no'}  client_id_kind={t.get('client_kind')}")
        return
    if args.action == "logout":
        if TOKEN_PATH.exists():
            TOKEN_PATH.unlink()
        print("token removed (server-side revoke: use the Higgsfield account's connected-apps page)")
        return
    # login. Evidence 2026-11-30: DCR requires >=1 redirect_uri and silently drops the device_code
    # grant (returned grant_types = authorization_code, refresh_token); device_authorization then
    # fails with "client does not have the device_code grant". MCP resource metadata only advertises
    # authorization_code_pkce. So: authorization code + PKCE (S256) with a loopback redirect on the box.
    import base64, secrets, urllib.parse, http.server
    meta = oauth_meta()
    port = int(args.port)
    redirect = f"http://127.0.0.1:{port}/callback"
    client_id = args.client_id
    kind = "cimd" if client_id else "dcr"
    if not client_id:
        reg = requests.post(meta["registration_endpoint"], json={
            "client_name": "hfpf read-only prompt fetcher",
            "grant_types": ["authorization_code", "refresh_token"], "response_types": ["code"],
            "token_endpoint_auth_method": "none", "application_type": "native",
            "redirect_uris": [redirect], "scope": "openid email offline_access"}, timeout=20)
        if reg.status_code >= 400:
            sys.exit(f"DCR failed {reg.status_code}: {reg.text[:300]}")
        client_id = reg.json()["client_id"]
    verifier = base64.urlsafe_b64encode(secrets.token_bytes(48)).rstrip(b"=").decode()
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    state = secrets.token_urlsafe(24)
    url = meta["authorization_endpoint"] + "?" + urllib.parse.urlencode({
        "response_type": "code", "client_id": client_id, "redirect_uri": redirect,
        "scope": "openid email offline_access", "code_challenge": challenge,
        "code_challenge_method": "S256", "state": state, "resource": MCP_URL})
    got: dict = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if q.get("state", [""])[0] == state and q.get("code"):
                got["code"] = q["code"][0]
                msg = "hfpf: login received, you can close this tab."
            else:
                got["error"] = q.get("error", ["bad_state"])[0]
                msg = "hfpf: login failed (" + got["error"] + ")"
            self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers()
            self.wfile.write(msg.encode())

        def log_message(self, *a):  # never log the query string (contains the code)
            pass

    srv = http.server.HTTPServer(("127.0.0.1", port), H)
    srv.timeout = 5
    # the authorize URL holds no secret (PKCE verifier stays in this process)
    print(f"Open this URL in the box browser and sign in (valid ~{args.timeout}s):\n{url}", flush=True)
    deadline = time.time() + int(args.timeout)
    while not got and time.time() < deadline:
        srv.handle_request()
    srv.server_close()
    if "code" not in got:
        sys.exit(f"login not completed: {got.get('error', 'timeout')}")
    t = requests.post(meta["token_endpoint"], data={
        "grant_type": "authorization_code", "code": got["code"], "redirect_uri": redirect,
        "client_id": client_id, "code_verifier": verifier, "resource": MCP_URL}, timeout=20)
    j = t.json()
    if t.status_code != 200 or not j.get("access_token"):
        sys.exit(f"token exchange failed {t.status_code}: {j.get('error')} {str(j.get('error_description'))[:200]}")
    j["client_id"], j["client_kind"], j["obtained_at"] = client_id, kind, now()
    if j.get("expires_in"):
        j["expires_at"] = (dt.datetime.now(TZ) + dt.timedelta(seconds=int(j["expires_in"]))).isoformat()
    Token.save(j)
    print(f"login OK; token saved to {TOKEN_PATH} (0600, not printed)", flush=True)


class McpHttp:
    def __init__(self, max_rps: float, *, url: str = MCP_URL, token: dict | None = None, init: bool = True,
                 jitter: float = 0.0, cooldown: float = 60.0, cooldown_after: int = 2):
        self.url = url
        self.s = self._new_session()
        self.jitter = max(0.0, jitter)            # v0.1.6: small random pause between calls (load smoothing)
        self.cooldown = cooldown                  # v0.1.6: pause after `cooldown_after` consecutive deadline hits
        self.cooldown_after = cooldown_after
        self.consec_deadline = 0
        self.cool_until = 0.0
        self.deadline_hits = 0
        self.session_resets = 0
        self.tok = token if token is not None else Token.load()
        self.sid = None
        self.lock = threading.Lock()
        self.min_gap = 1.0 / max_rps if max_rps > 0 else 0
        self.last = 0.0
        self.rid = 0
        self.last_meta = {}
        self.meta_local = threading.local()
        if init:
            self._init()

    @staticmethod
    def _new_session():
        import requests
        s = requests.Session()
        s.mount("https://", _tracked_adapter())
        s.mount("http://", _tracked_adapter())
        return s

    def _reset_session(self):
        """v0.1.6: drop every pooled connection (they may be dead after a freeze) and start a fresh Session."""
        old, self.s = self.s, self._new_session()
        self.session_resets += 1
        try:
            old.close()
        except Exception:  # noqa: BLE001
            pass

    def tool_names(self) -> list[str]:
        msg, _ = self._rpc("tools/list", {})
        return sorted(t["name"] for t in (msg.get("result") or {}).get("tools") or [])

    def _headers(self):
        h = {"Authorization": f"Bearer {self.tok['access_token']}", "Content-Type": "application/json",
             "Accept": "application/json, text/event-stream", "User-Agent": f"hfpf/{VERSION}"}
        if self.sid:
            h["Mcp-Session-Id"] = self.sid
        return h

    def _refresh(self) -> bool:
        if not self.tok.get("refresh_token"):
            return False
        import requests
        meta = oauth_meta()
        r = requests.post(meta["token_endpoint"], data={"grant_type": "refresh_token",
                                                        "refresh_token": self.tok["refresh_token"],
                                                        "client_id": self.tok["client_id"], "resource": MCP_URL}, timeout=20)
        if r.status_code != 200:
            return False
        j = r.json()
        j.setdefault("refresh_token", self.tok["refresh_token"])
        j["client_id"], j["client_kind"], j["obtained_at"] = self.tok["client_id"], self.tok.get("client_kind"), now()
        Token.save(j)
        self.tok = j
        return True

    def _rpc(self, method, params=None, notify=False):
        with self.lock:
            self.rid += 1
            rid = self.rid
            # v0.1.6: monotonic rate limiter + cool-down + jitter (sleep is bounded; never under a socket)
            wait = max(self.last + self.min_gap, self.cool_until) - time.monotonic()
            if wait > 0:
                time.sleep(min(wait, 600))
            if self.jitter:
                time.sleep(random.uniform(0, self.jitter))
            self.last = time.monotonic()
        body = {"jsonrpc": "2.0", "method": method, **({"params": params} if params is not None else {})}
        if not notify:
            body["id"] = rid
        try:
            out = run_with_hard_deadline(lambda: self._rpc_once(body, rid, notify), HARD_DEADLINE)
        except HardDeadline:
            with self.lock:
                self.deadline_hits += 1
                self.consec_deadline += 1
                self._reset_session()  # fresh connections after any deadline hit
                if self.consec_deadline >= self.cooldown_after:
                    self.cool_until = time.monotonic() + self.cooldown
                    self.consec_deadline = 0
            raise
        with self.lock:
            self.consec_deadline = 0
        return out

    def _rpc_once(self, body, rid, notify):
        t0 = time.time()
        r = self.s.post(self.url, headers=self._headers(), data=json.dumps(body), timeout=HTTP_TIMEOUT, stream=True)
        meta = {"http": r.status_code, "ms": int((time.time() - t0) * 1000),
                          "rl_headers": {k: v for k, v in r.headers.items()
                                         if any(x in k.lower() for x in ("ratelimit", "rate-limit", "retry-after", "x-rate"))}}
        self.last_meta = meta
        self.meta_local.m = meta  # v0.1.5: per-thread meta (runner thread); copied back in call()
        if r.status_code == 401 and self._refresh():
            r.close()
            r = self.s.post(self.url, headers=self._headers(), data=json.dumps(body), timeout=HTTP_TIMEOUT, stream=True)
        if r.status_code == 404 and self.sid and body.get("method") != "initialize":
            # v0.1.6: MCP spec - 404 on a session id means the session expired (e.g. after a long freeze): re-init once.
            r.close()
            self.sid = None
            self._init()
            r = self.s.post(self.url, headers=self._headers(), data=json.dumps(body), timeout=HTTP_TIMEOUT, stream=True)
        try:
            msg = self._finish(r, rid, notify, t0)
            return msg if notify else (msg, meta)
        finally:
            r.close()

    def _finish(self, r, rid, notify, t0):
        import requests
        if r.status_code in (401, 403):
            raise AuthFailure(r.status_code)
        if "Mcp-Session-Id" in r.headers:
            self.sid = r.headers["Mcp-Session-Id"]
        if notify:
            return None
        if r.status_code in (429, 500, 502, 503, 504):
            raise Retryable(r.status_code, r.headers.get("Retry-After"))
        r.raise_for_status()
        ct = r.headers.get("Content-Type", "")
        deadline = t0 + CALL_DEADLINE
        if "text/event-stream" in ct:
            # v0.1.4: incremental SSE parse; return as soon as our response event is complete,
            # enforce a wall-clock deadline (server keep-alive bytes defeat the per-read timeout).
            pending = b""
            buf: list[str] = []
            chunks = r.iter_content(chunk_size=None)
            while True:
                if time.time() > deadline:
                    raise requests.exceptions.ReadTimeout(f"SSE wall deadline {CALL_DEADLINE}s exceeded")
                try:
                    chunk = next(chunks)
                except StopIteration:
                    chunk = None
                if chunk:
                    pending += chunk
                lines = pending.split(b"\n")
                pending = lines.pop() if chunk is not None else b""
                if chunk is None:
                    lines.append(b"")
                for raw in lines:
                    ln = raw.decode("utf-8").rstrip("\r")
                    if ln.startswith("data:"):
                        buf.append(ln[5:][1:] if ln[5:].startswith(" ") else ln[5:])
                    elif ln == "" and buf:
                        msg = json.loads("\n".join(buf))
                        buf = []
                        if msg.get("id") == rid:
                            return msg
                if chunk is None:
                    raise RuntimeError("no matching SSE response")
        data = b""
        for chunk in r.iter_content(chunk_size=None):
            data += chunk
            if time.time() > deadline:
                raise requests.exceptions.ReadTimeout(f"body wall deadline {CALL_DEADLINE}s exceeded")
        return json.loads(data.decode("utf-8"))

    def _init(self):
        self._rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                 "clientInfo": {"name": "hfpf", "version": VERSION}})
        self._rpc("notifications/initialized", notify=True)

    def call(self, tool: str, arguments: dict) -> str:
        if tool not in READ_ONLY_TOOLS:
            raise PermissionError(f"tool {tool} is not on the read-only allowlist")
        msg, meta = self._rpc("tools/call", {"name": tool, "arguments": arguments})
        self.meta_local.m = dict(meta)
        if "error" in msg:
            return json.dumps({"error": msg["error"]})
        res = msg.get("result") or {}
        if res.get("structuredContent"):
            return json.dumps(res["structuredContent"], ensure_ascii=False)
        texts = [c.get("text", "") for c in res.get("content") or [] if c.get("type") == "text"]
        out = "\n".join(texts)
        if res.get("isError"):
            return json.dumps({"error": out[:500]})
        return out


class AuthFailure(Exception):
    """401/403 after a refresh attempt: fatal, the run must stop (never retried, never counted as item error)."""


class Retryable(Exception):
    def __init__(self, code, retry_after):
        super().__init__(code)
        self.code, self.retry_after = code, retry_after


# ---------------------------------------------------------------- commands
def cmd_init(args) -> None:
    st = Store(Path(args.store))
    cfg = {"schema": 1, "tool": f"hfpf/{VERSION}", "project_id": args.project_id, "workspace_id": args.workspace_id,
           "exclude_ids": sorted(set(DEFAULT_EXCLUDE + (args.exclude or []))), "created_at": now()}
    atomic_write(st.cfg_p, json.dumps(cfg, indent=2).encode())  # refuses to overwrite
    print(f"initialised {st.root}")


def cmd_seed(args) -> None:
    """Import (read-only, copy) inventory + prompts from an existing Phase A/B store."""
    st = Store(Path(args.store))
    src = Path(args.from_dir)
    cfg = st.cfg()
    with StoreLock(st.root):
        # folders
        ft = Path(args.folder_tree) if args.folder_tree else None
        if ft and ft.exists() and not st.folders_p.exists():
            tree = json.loads(ft.read_text())
            folders = {k: {"name": v.get("name"), "parent_folder_id": v.get("parent_folder_id"), "path": v.get("path")}
                       for k, v in tree["folders"].items()}
            atomic_write(st.folders_p, json.dumps(folders, ensure_ascii=False).encode())
        folders = json.loads(st.folders_p.read_text()) if st.folders_p.exists() else {}
        have = st.placements()
        n_pl = 0
        for r in read_jsonl(src / "assets_items.jsonl"):
            pid = r.get("placement_id")
            if not pid or pid in have or st.excluded(pid, r.get("item_id")):
                continue
            r = dict(r)
            r["path"] = (folders.get(r.get("folder_id")) or {}).get("path")
            append_jsonl(st.placements_p, r)
            have[pid] = r
            n_pl += 1
            if args.limit and n_pl >= args.limit:
                break
        n = {"new": 0, "same": 0, "kept": 0, "replaced": 0, "error": 0, "skipped": 0}
        pdir = src / "raw" / "prompts"
        for pid in list(have):
            fp = pdir / f"{pid}.json"
            if fp.exists():
                n[st.put_prompt(fp.read_text(encoding="utf-8"), f"seed:{src.name}", have)] += 1
        print(json.dumps({"placements_added": n_pl, "prompts": n, "project_id": cfg["project_id"]}))


def foreign_done(v2: Path | None) -> tuple[set, set]:
    """Read-only snapshot of another (Phase B v2) store: placement ids with a stored
    prompt file, and source ids already in its index. Tolerates concurrent writes.

    v0.1.7: a stale next_batch.json plan is NOT treated as done. Planned-but-unfetched
    ids must remain fetchable after the other fetcher stops; only actually stored
    prompts are skipped. (Concurrent double-fetch of the same id is idempotent.)
    """
    if not v2:
        return set(), set()
    pids = {p.stem for p in (v2 / "raw" / "prompts").glob("*.json")}
    srcs = {r.get("item_id") for r in read_jsonl(v2 / "raw" / "prompt_index.jsonl")}
    return pids, srcs


def plan_batch(st: Store, limit: int, retry_truncated: bool, skip_v2: Path | None = None) -> list[dict]:
    pl = st.placements()
    idx = st.index_latest()
    by_src_done = {r.get("item_id") for r in idx.values() if not r.get("prompt_truncated")}
    f_pids, f_srcs = foreign_done(skip_v2)
    missing, trunc = {}, {}
    for pid, r in pl.items():
        if st.excluded(pid, r.get("item_id")):
            continue
        rec = idx.get(pid)
        if rec is None:
            if pid in f_pids or r.get("item_id") in f_srcs:
                continue  # already stored/planned in the other store
            if r.get("item_id") in by_src_done:
                continue  # same source already complete under another placement
            missing.setdefault(r.get("folder_id"), []).append(pid)
        elif rec.get("prompt_truncated") and retry_truncated:
            trunc.setdefault(r.get("folder_id"), []).append(pid)
    out = []
    for bucket, origin in ((missing, "missing"), (trunc, "retry_truncated")):
        queues = [list(v) for _, v in sorted(bucket.items(), key=lambda kv: len(kv[1]))]
        while queues and len(out) < limit:
            for q in list(queues):
                if not q:
                    queues.remove(q)
                    continue
                out.append({"placement_id": q.pop(0), "origin": origin})
                if len(out) >= limit:
                    break
    return out


def cmd_plan(args) -> None:
    st = Store(Path(args.store))
    cfg = st.cfg()
    with StoreLock(st.root):
        b = plan_batch(st, args.limit, args.retry_truncated)
        calls = [{"id": f"get_project_asset_prompt:{x['placement_id']}", "tool": "get_project_asset_prompt",
                  "arguments": {"workspace_id": cfg["workspace_id"], "project_id": cfg["project_id"],
                                "placement_id": x["placement_id"]}, "origin": x["origin"], "write_to_file": True}
                 for x in b]
        atomic_write(st.plan_p, json.dumps({"ts": now(), "n": len(calls), "calls": calls}, indent=1).encode(),
                     overwrite=True)
        print(f"planned {len(calls)} -> {st.plan_p}")


def cmd_ingest(args) -> None:
    """files transport: ingest result files (raw MCP JSON or text wrapping it)."""
    st = Store(Path(args.store))
    with StoreLock(st.root):
        pl = st.placements()
        n = {"new": 0, "same": 0, "kept": 0, "replaced": 0, "error": 0, "skipped": 0}
        for p in args.paths:
            p = Path(p)
            files = sorted(p.glob("*.json")) + sorted(p.glob("*.txt")) if p.is_dir() else [p]
            for fp in files:
                if st.excluded(fp.name):
                    n["skipped"] += 1
                    continue
                s = st.put_prompt(fp.read_text(encoding="utf-8", errors="replace"), "files", pl)
                n[s] += 1
                append_jsonl(st.calls_p, {"ts": now(), "transport": "files", "file": fp.name, "result": s})
        print(json.dumps(n))


def cmd_fetch(args) -> None:
    """mcp-http transport: plan + fetch + ingest + verify in a loop until done or --max-items."""
    st = Store(Path(args.store))
    cfg = st.cfg()
    if args.dry_run:
        b = plan_batch(st, args.batch, args.retry_truncated, Path(args.skip_v2) if args.skip_v2 else None)
        print(json.dumps({"dry_run": True, "would_fetch": len(b), "first": b[:3]}, ensure_ascii=False))
        return
    with StoreLock(st.root):
        cli = McpHttp(args.max_rps, jitter=args.jitter, cooldown=args.cooldown)
        pl = st.placements()
        total = 0
        stats = {"new": 0, "same": 0, "kept": 0, "replaced": 0, "error": 0, "skipped": 0, "retries": 0,
                 "http_429": 0, "http_5xx": 0, "net_exc": 0}
        lock = threading.Lock()
        neterr = net_exceptions()
        fatal: list[str] = []

        started: dict[str, float] = {}

        def one(pid: str):
            started[pid] = time.time()
            # v0.1.3: one item can never kill the run. Network exceptions / 429 / 5xx -> retry with
            # backoff, then a counted per-item error. Auth failure -> fatal flag (run stops cleanly).
            delay = 2.0
            last = "unknown"
            for attempt in range(6):
                if fatal:
                    return pid, json.dumps({"error": "aborted: fatal condition"}), attempt, {"err": "aborted"}
                try:
                    txt = cli.call("get_project_asset_prompt", {"workspace_id": cfg["workspace_id"],
                                                                "project_id": cfg["project_id"], "placement_id": pid})
                    return pid, txt, attempt, getattr(cli.meta_local, "m", {})
                except AuthFailure as e:
                    fatal.append(f"auth_failure http {e}")
                    return pid, json.dumps({"error": f"auth failure {e}"}), attempt, {"err": "auth"}
                except Retryable as e:
                    with lock:
                        stats["retries"] += 1
                        stats["http_429" if e.code == 429 else "http_5xx"] += 1
                    last = f"http {e.code}"
                    ra = e.retry_after
                    try:
                        wait = float(ra) if ra else delay
                    except ValueError:
                        wait = delay
                    time.sleep(min(wait, 120) + random.random())
                    delay = min(delay * 2, 60)
                except neterr as e:
                    with lock:
                        stats["retries"] += 1
                        stats["net_exc"] += 1
                    last = type(e).__name__
                    time.sleep(delay + random.random())
                    delay = min(delay * 2, 60)
                except Exception as e:  # malformed SSE/JSON etc.: per-item error, not a crash
                    last = f"{type(e).__name__}: {str(e)[:120]}"
                    return pid, json.dumps({"error": last}), attempt, {"err": last}
            return pid, json.dumps({"error": f"gave up after retries ({last})"}), 5, {"err": last}

        while True:
            if args.max_items and total >= args.max_items:
                break
            lim = min(args.batch, args.max_items - total) if args.max_items else args.batch
            batch = plan_batch(st, 10**9 if args.only_ids else lim, args.retry_truncated,
                               Path(args.skip_v2) if args.skip_v2 else None)
            if args.only_ids:
                allow = {ln.strip() for ln in Path(args.only_ids).read_text().split() if ln.strip()}
                batch = [x for x in batch if x["placement_id"] in allow][:lim]
            if not batch:
                break
            t_batch = time.time()
            ex = cf.ThreadPoolExecutor(max_workers=args.concurrency)
            futs = [(x["placement_id"], ex.submit(one, x["placement_id"])) for x in batch]
            results = []
            for pid0, fu in futs:
                # v0.1.5 belt-and-braces: an item running longer than ITEM_BUDGET (from its own start)
                # is abandoned and counted as an error; it can never block the batch.
                while True:
                    try:
                        results.append(fu.result(timeout=5))
                        break
                    except cf.TimeoutError:
                        t_s = started.get(pid0)
                        if t_s is not None and time.time() - t_s > ITEM_BUDGET:
                            fu.cancel()
                            results.append((pid0, json.dumps({"error": "item budget exceeded (abandoned)"}), 5,
                                            {"err": "item_budget"}))
                            break
            ex.shutdown(wait=False, cancel_futures=True)
            for pid, txt, attempts, meta in results:
                s = st.put_prompt(txt, "mcp-http", pl)  # single writer: main thread only
                stats[s] += 1
                append_jsonl(st.calls_p, {"ts": now(), "transport": "mcp-http", "tool": "get_project_asset_prompt",
                                          "placement_id": pid, "attempts": attempts + 1, "result": s, **meta})
            total += len(batch)
            ok, report = verify(st)
            print(json.dumps({"ts": now(), "batch": len(batch), "total": total, "batch_sec": round(time.time() - t_batch, 2), **stats,
                              "deadline_hits": cli.deadline_hits, "session_resets": cli.session_resets,
                              "verify": "PASS" if ok else "FAIL"}), flush=True)
            if not ok:
                print(report)
                sys.exit(2)
            if fatal:
                sys.exit(f"stopping: {fatal[0]}")
            if stats["error"] > args.max_errors:
                sys.exit(f"stopping: {stats['error']} errors > --max-errors")
            if stats["http_429"] > args.max_429:
                sys.exit(f"stopping: {stats['http_429']} HTTP 429 > --max-429 (rate-limit storm)")


def verify(st: Store) -> tuple[bool, str]:
    issues = []
    pl = st.placements()
    rows = read_jsonl(st.index_p)
    latest = {}
    for r in rows:
        if r.get("tombstone"):
            latest.pop(r["placement_id"], None)
        else:
            latest[r["placement_id"]] = r
    files = {p.stem for p in st.prompts.glob("*.json")} if st.prompts.exists() else set()
    for pid in files - set(latest):
        issues.append(f"file_without_index {pid}")
    for pid in set(latest) - files:
        issues.append(f"index_without_file {pid}")
    for pid, r in latest.items():
        if pid not in pl:
            issues.append(f"not_in_inventory {pid}")
        if st.excluded(pid, r.get("item_id")):
            issues.append(f"excluded_present {pid}")
        fp = st.prompts / f"{pid}.json"
        if fp.exists():
            b = fp.read_bytes()
            if r.get("file_sha256") and sha256_bytes(b) != r["file_sha256"]:
                issues.append(f"file_sha_mismatch {pid}")
            det = (json.loads(b).get("details") or [{}])[0]
            if sha256_text(det.get("prompt") or "") != r.get("prompt_sha256"):
                issues.append(f"prompt_sha_mismatch {pid}")
            if any(m in (det.get("prompt") or "") for m in ("\u00e2\u0080", "\u00d0\u00be")):
                issues.append(f"mojibake_suspect {pid}")
            if bool(det.get("prompt_truncated")) != bool(r.get("prompt_truncated")):
                issues.append(f"trunc_flag_mismatch {pid}")
            if r.get("prompt_truncated") and r.get("prompt_len") != PROMPT_CAP:
                issues.append(f"truncated_len_not_cap {pid} len={r.get('prompt_len')}")
    for p in st.root.rglob(".*.tmp.*"):
        issues.append(f"stale_tmp {p.name}")
    return (not issues), "\n".join(issues[:200]) + (f"\n... {len(issues)} issues" if len(issues) > 200 else "")


def counts(st: Store) -> dict:
    pl = st.placements()
    latest = st.index_latest()
    done_src = {r.get("item_id") for r in latest.values()}
    srcs = {r.get("item_id") for pid, r in pl.items() if not st.excluded(pid, r.get("item_id"))}
    by_top: dict[str, dict] = {}
    for pid, r in pl.items():
        top = (r.get("path") or "(root)").split("/")[0]
        d = by_top.setdefault(top, {"placements": 0, "complete": 0, "truncated": 0, "pending": 0})
        d["placements"] += 1
        x = latest.get(pid)
        if x is None:
            d["pending"] += 1
        elif x.get("prompt_truncated"):
            d["truncated"] += 1
        else:
            d["complete"] += 1
    return {"placements": len(pl), "sources": len(srcs), "stored_placements": len(latest),
            "stored_sources": len(done_src & srcs),
            "complete": sum(1 for r in latest.values() if not r.get("prompt_truncated")),
            "truncated": sum(1 for r in latest.values() if r.get("prompt_truncated")),
            "pending_sources": len(srcs - done_src), "by_top_folder": by_top}


def cmd_verify(args) -> None:
    st = Store(Path(args.store))
    ok, report = verify(st)
    c = counts(st)
    if args.expect_placements and c["placements"] != args.expect_placements:
        ok = False
        report += f"\nplacement_count {c['placements']} != expected {args.expect_placements}"
    print(json.dumps({"verify": "PASS" if ok else "FAIL", **{k: v for k, v in c.items() if k != 'by_top_folder'}}))
    if not ok:
        print(report)
        sys.exit(2)


def cmd_status(args) -> None:
    st = Store(Path(args.store))
    print(json.dumps({"store": str(st.root), "config": st.cfg(), **counts(st)}, ensure_ascii=False, indent=1))


def cmd_export_phase_b(args) -> None:
    """Copy stored raw responses not yet in a Phase B v2 store into an outbox dir for `phase_b.py ingest`."""
    st = Store(Path(args.store))
    target = Path(args.phase_b_v2) / "raw" / "prompts"
    out = Path(args.out)
    if out.exists() and any(out.iterdir()):
        sys.exit(f"{out} not empty; refusing to overwrite")
    n = 0
    for fp in sorted(st.prompts.glob("*.json")):
        if st.excluded(fp.name):
            continue
        tgt = target / fp.name
        if tgt.exists():
            mine = (json.loads(fp.read_text(encoding="utf-8")).get("details") or [{}])[0]
            theirs = (json.loads(tgt.read_text(encoding="utf-8")).get("details") or [{}])[0]
            better = len(mine.get("prompt") or "") > len(theirs.get("prompt") or "") or (
                theirs.get("prompt_truncated") and not mine.get("prompt_truncated"))
            if not better:
                continue
        atomic_write(out / fp.name, fp.read_bytes())
        n += 1
    print(f"exported {n} raw responses to {out}; merge with: python3 phase_b.py ingest {out}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="hfpf", description=__doc__.split("\n")[0])
    ap.add_argument("--store", required=False, default=os.environ.get("HFPF_STORE"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init"); p.add_argument("--project-id", required=True); p.add_argument("--workspace-id", required=True)
    p.add_argument("--exclude", action="append")
    p = sub.add_parser("auth"); p.add_argument("action", choices=["login", "status", "logout"])
    p.add_argument("--client-id", help="CIMD client metadata URL (required from 2027-01-01)")
    p.add_argument("--port", default="8765"); p.add_argument("--timeout", default="900")
    p = sub.add_parser("seed"); p.add_argument("--from-dir", required=True); p.add_argument("--folder-tree")
    p.add_argument("--limit", type=int, default=0)
    p = sub.add_parser("plan"); p.add_argument("--limit", type=int, default=50); p.add_argument("--retry-truncated", action="store_true")
    p = sub.add_parser("ingest"); p.add_argument("paths", nargs="+")
    p = sub.add_parser("fetch"); p.add_argument("--transport", choices=["mcp-http"], default="mcp-http")
    # v0.1.6: slow, stable defaults (concurrency 1, 1 call/s, up to 0.5 s jitter, 60 s cool-down)
    p.add_argument("--batch", type=int, default=50); p.add_argument("--concurrency", type=int, default=1)
    p.add_argument("--max-rps", type=float, default=1.0); p.add_argument("--jitter", type=float, default=0.5)
    p.add_argument("--cooldown", type=float, default=60.0)
    p.add_argument("--max-items", type=int, default=0)
    p.add_argument("--max-errors", type=int, default=20); p.add_argument("--max-429", type=int, default=50); p.add_argument("--retry-truncated", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--only-ids", help="file with placement ids; fetch only these (still subject to plan rules)")
    p.add_argument("--skip-v2", help="read-only: skip placements already stored in this Phase B v2 dir (files/index only, not a stale next_batch plan)")
    p = sub.add_parser("verify"); p.add_argument("--expect-placements", type=int, default=0)
    sub.add_parser("status")
    sub.add_parser("tools")
    p = sub.add_parser("export-phase-b"); p.add_argument("--phase-b-v2", required=True); p.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd != "auth" and not a.store:
        ap.error("--store (or HFPF_STORE) is required")
    {"init": cmd_init, "auth": cmd_auth, "seed": cmd_seed, "plan": cmd_plan, "ingest": cmd_ingest, "fetch": cmd_fetch,
     "verify": cmd_verify, "status": cmd_status, "tools": lambda a: print(json.dumps(McpHttp(1).tool_names())), "export-phase-b": cmd_export_phase_b}[a.cmd](a)


if __name__ == "__main__":
    main()
