#!/usr/bin/env python3
"""Drive Concat's MCP server (headless, stdio JSON-RPC) from the shell.

Concat (https://github.com/jub0t/Concat) ships an MCP server inside the app:
`concat --mcp headless` runs the editor engine with no window. This client
spawns it, does the initialize handshake, and calls tools.

Binary resolution: $CONCAT_BIN if set, else `concat` on PATH. On Linux the
.deb/.rpm installs /usr/bin/concat; an AppImage is its own binary (in
FUSE-less environments, --appimage-extract it first and point CONCAT_BIN at
squashfs-root/usr/bin/concat). Export on GPU-less machines may need Mesa's
lavapipe software Vulkan driver (Ubuntu: sudo apt install mesa-vulkan-drivers).

Usage:
  concat_mcp.py tools [name ...]   list tool names, or dump schemas for named tools
  concat_mcp.py run job.json       run [{"tool": name, "args": {...}, "timeout": secs}, ...]
                                   in one server session (project state lives in the
                                   session; project_save persists it to disk)
  concat_mcp.py call <tool> '<json-args>'   single call in its own session

Each result is printed as one JSON line: {"tool": name, "result": ...} or
{"tool": name, "error": ...}. Exit code is non-zero if any call errors.
"""

import json
import os
import queue
import subprocess
import sys
import threading
import time

import shutil

BIN = os.environ.get("CONCAT_BIN") or shutil.which("concat") or "concat"


class ConcatMCP:
    def __init__(self):
        self.proc = subprocess.Popen(
            [BIN, "--mcp", "headless"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        self.queue = queue.Queue()
        threading.Thread(target=self._reader, daemon=True).start()
        self._next_id = 0
        self._call_raw(
            "initialize",
            {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "concat-mcp-client", "version": "1.0"},
            },
            timeout=30,
        )
        self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def _reader(self):
        for line in self.proc.stdout:
            self.queue.put(line)

    def _send(self, obj):
        self.proc.stdin.write(json.dumps(obj) + "\n")
        self.proc.stdin.flush()

    def _recv(self, want_id, timeout):
        end = time.time() + timeout
        while time.time() < end:
            try:
                line = self.queue.get(timeout=max(1, end - time.time()))
            except queue.Empty:
                break
            try:
                msg = json.loads(line)
            except Exception:
                continue
            if msg.get("id") == want_id:
                return msg
        raise TimeoutError(f"no response to id {want_id} within {timeout}s")

    def _call_raw(self, method, params, timeout=120):
        self._next_id += 1
        rid = self._next_id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
        msg = self._recv(rid, timeout)
        if "error" in msg:
            raise RuntimeError(json.dumps(msg["error"], ensure_ascii=False))
        return msg.get("result")

    def list_tools(self):
        return self._call_raw("tools/list", {}, timeout=30).get("tools", [])

    def call(self, tool, args=None, timeout=120):
        result = self._call_raw(
            "tools/call", {"name": tool, "arguments": args or {}}, timeout=timeout
        )
        if result and result.get("isError"):
            raise RuntimeError(json.dumps(result, ensure_ascii=False))
        return result

    def close(self):
        try:
            self.proc.stdin.close()
        except Exception:
            pass
        try:
            self.proc.wait(timeout=5)
        except Exception:
            self.proc.kill()


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    client = ConcatMCP()
    try:
        if cmd == "tools":
            tools = client.list_tools()
            if len(argv) > 2:
                want = set(argv[2:])
                for t in tools:
                    if t["name"] in want:
                        print(json.dumps(t, ensure_ascii=False, indent=1))
            else:
                for t in tools:
                    print(t["name"])
            return 0
        if cmd == "call":
            tool = argv[2]
            args = json.loads(argv[3]) if len(argv) > 3 else {}
            result = client.call(tool, args)
            print(json.dumps({"tool": tool, "result": result}, ensure_ascii=False))
            return 0
        if cmd == "run":
            with open(argv[2], encoding="utf-8") as f:
                job = json.load(f)
            failed = False
            for step in job:
                tool = step["tool"]
                try:
                    result = client.call(
                        tool, step.get("args") or {}, timeout=step.get("timeout", 120)
                    )
                    print(
                        json.dumps(
                            {"tool": tool, "result": result}, ensure_ascii=False
                        ),
                        flush=True,
                    )
                except Exception as e:
                    failed = True
                    print(
                        json.dumps(
                            {"tool": tool, "error": str(e)}, ensure_ascii=False
                        ),
                        flush=True,
                    )
                    break
            return 1 if failed else 0
        print(f"unknown command: {cmd}", file=sys.stderr)
        return 2
    finally:
        client.close()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
