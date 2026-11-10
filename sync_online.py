#!/usr/bin/env python3
"""Push local skill-nav-hub files to GitHub via the REST API.

Uses the PAT kept in ~/.workbuddy/github-mcp-headers.txt (LOCAL ONLY, never commit it).
Works even when `git push` cannot reach github.com from this environment.

Usage:
  python sync_online.py                       # sync index.html (default)
  python sync_online.py index.html README.md  # sync given files
  python sync_online.py --check               # compare only, do not write
"""
import base64
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

REPO = "xiezuoxun/skill-nav-hub"
BRANCH = "main"
SITE = "https://xiezuoxun.github.io/skill-nav-hub/"
API = "https://api.github.com"
ROOT = os.path.dirname(os.path.abspath(__file__))
HEADER_FILE = os.path.join(os.path.expanduser("~"), ".workbuddy", "github-mcp-headers.txt")


def die(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def read_token():
    if not os.path.exists(HEADER_FILE):
        die("header file not found: " + HEADER_FILE)
    with io.open(HEADER_FILE, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\s*Authorization\s*:\s*Bearer\s+(\S+)", line)
            if m:
                return m.group(1)
    die("no Bearer token found in " + HEADER_FILE)


def call(method, path, tok, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        API + path,
        data=data,
        method=method,
        headers={
            "Authorization": "Bearer " + tok,
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "wb-nav-sync",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            body = r.read().decode("utf-8")
            return r.status, (json.loads(body) if body else {})
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return 404, {}
        die("HTTP %s %s -> %s" % (e.code, path, e.read().decode("utf-8", "ignore")[:300]))


def main():
    args = sys.argv[1:]
    check = "--check" in args
    files = [a for a in args if not a.startswith("--")] or ["index.html"]
    tok = read_token()

    changed = []
    for rel in files:
        local = os.path.join(ROOT, rel)
        if not os.path.exists(local):
            die("local file missing: " + local)
        with open(local, "rb") as f:
            raw = f.read()
        # GitHub stores LF; local Windows editors often write CRLF.
        # Normalize so line endings alone never trigger a fake commit.
        raw = raw.replace(b"\r\n", b"\n")
        b64 = base64.b64encode(raw).decode("ascii")
        quoted = urllib.parse.quote(rel, safe="/")
        st, remote = call("GET", "/repos/%s/contents/%s?ref=%s" % (REPO, quoted, BRANCH), tok)
        remote_b64 = (remote.get("content") or "").replace("\n", "").replace("\r", "")
        if st == 200 and remote_b64 == b64:
            print("[same]  %s (%d bytes)" % (rel, len(raw)))
            continue
        print("[%s]  %s (%d bytes)" % ("diff" if st == 200 else "new ", rel, len(raw)))
        changed.append((rel, quoted, b64, remote.get("sha") if st == 200 else None))

    if check:
        print("CHECK ONLY - %d file(s) need push" % len(changed))
        return
    if not changed:
        print("OK: online is already up to date -> " + SITE)
        return

    for rel, quoted, b64, sha in changed:
        payload = {
            "message": "sync skill-nav-hub: %s (auto)" % rel,
            "content": b64,
            "branch": BRANCH,
        }
        if sha:
            payload["sha"] = sha
        st, res = call("PUT", "/repos/%s/contents/%s" % (REPO, quoted), tok, payload)
        commit = str(res.get("commit", {}).get("sha", "?"))[:12]
        print("[pushed] %s -> commit %s" % (rel, commit))
    print("DONE. Pages rebuild in 1-2 min -> " + SITE)


if __name__ == "__main__":
    main()
