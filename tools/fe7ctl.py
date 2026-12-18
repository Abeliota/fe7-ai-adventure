#!/usr/bin/env python3
"""Small localhost client for fe7_bridge.lua running inside mGBA 0.10.5.

Only uses normal GBA buttons for gameplay. Exposes read-only memory inspection
for verification/statistics; never writes memory or ROM.
"""
from __future__ import annotations

import argparse
import json
import socket
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OBS_DIR = ROOT / "screenshots" / "observations"
HILITE_DIR = ROOT / "screenshots" / "highlights"
STATE_DIR = ROOT / "saves" / "states"
LOG_DIR = ROOT / "logs"
HOST, PORT = "127.0.0.1", 8765


class BridgeError(RuntimeError):
    pass


class Bridge:
    def __init__(self, host: str = HOST, port: int = PORT, timeout: float = 10.0):
        self.host, self.port, self.timeout = host, port, timeout
        self.sock = None
        self.buf = b""
        self.next_id = 1

    def connect(self):
        if self.sock is None:
            self.sock = socket.create_connection((self.host, self.port), timeout=self.timeout)
            self.sock.settimeout(self.timeout)
        return self

    def close(self):
        if self.sock is not None:
            try:
                # Graceful bridge-side cleanup (otherwise the Lua server keeps
                # a CLOSE_WAIT client and polls it every frame, slowing mGBA).
                try:
                    self.sock.sendall(b'{"id":0,"method":"bye","params":{}}\n')
                except Exception:
                    pass
                self.sock.close()
            finally:
                self.sock = None

    def __enter__(self):
        return self.connect()

    def __exit__(self, *exc):
        self.close()

    def call(self, method: str, **params):
        self.connect()
        # Lightweight local telemetry: which bridge methods were actually used.
        try:
            LOG_DIR.mkdir(parents=True, exist_ok=True)
            with open(LOG_DIR / "bridge_rpc.jsonl", "a", encoding="utf-8") as fh:
                fh.write(json.dumps({"t": round(time.time(), 3), "method": method}, separators=(",", ":")) + "\n")
        except Exception:
            pass
        req_id = self.next_id
        self.next_id += 1
        payload = json.dumps({"id": req_id, "method": method, "params": params}, ensure_ascii=True)
        self.sock.sendall(payload.encode("utf-8") + b"\n")
        deadline = time.monotonic() + self.timeout
        while True:
            if b"\n" in self.buf:
                line, self.buf = self.buf.split(b"\n", 1)
                msg = json.loads(line.decode("utf-8"))
                if msg.get("id") != req_id:
                    continue
                if "error" in msg:
                    raise BridgeError(msg["error"].get("message", str(msg["error"])))
                return msg.get("result")
            if time.monotonic() > deadline:
                raise BridgeError(f"timeout waiting for {method}")
            chunk = self.sock.recv(65536)
            if not chunk:
                raise BridgeError("bridge closed connection")
            self.buf += chunk

    # ---- convenience methods ----
    def info(self):
        return self.call("get_info")

    def press(self, buttons, frames: int = 3, release: int = 6):
        if isinstance(buttons, str):
            buttons = [buttons]
        return self.call("press_buttons", buttons=list(buttons), frames=frames, release_frames=release)

    def press_many(self, steps):
        """steps: list of (buttons, hold, release) tuples or dicts."""
        norm = []
        for st in steps:
            if isinstance(st, dict):
                norm.append(st)
            else:
                b, hold, rel = st
                if isinstance(b, str):
                    b = [b]
                norm.append({"buttons": list(b), "frames": hold, "release_frames": rel})
        return self.call("press_many", steps=norm)

    def queue(self):
        return self.call("get_queue")

    def clear_input(self):
        return self.call("clear_input")

    def wait_idle(self, timeout: float = 30.0, poll: float = 0.04):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            q = self.queue()
            if q.get("queue", 0) == 0 and q.get("active") is None:
                return q
            time.sleep(poll)
        raise BridgeError("input queue did not drain in time")

    def run_sequence(self, steps, lead_in: float = 0.0, tail_wait: float = 0.12):
        """Queue inputs and wait for their frames to finish.

        Steps may be:
          ("A", hold, release) / (["A"], hold, release)  -> press
          ("wait", nframes, 0)                           -> just idle frames
        """
        if lead_in:
            time.sleep(lead_in)
        total_frames = 0
        actual = []
        for st in steps:
            if isinstance(st, dict):
                rec = st
            else:
                b, hold, rel = st
                if b == "wait":
                    rec = {"buttons": [], "frames": int(hold), "release_frames": int(rel)}
                else:
                    rec = {"buttons": [b] if isinstance(b, str) else list(b), "frames": hold, "release_frames": rel}
            total_frames += int(rec.get("frames", 3)) + int(rec.get("release_frames", 6))
            actual.append(rec)
        if not actual:
            return 0
        self.press_many(actual)
        # Poll the bridge's own frame-driven queue rather than assuming 60 fps:
        # mGBA can be run in fast-forward while input durations stay frame-exact.
        if tail_wait:
            time.sleep(min(tail_wait, 0.1))
        self.wait_idle(timeout=max(8.0, total_frames / 15.0 + 5.0))
        return total_frames

    def screenshot(self, path: Path, upscale: int = 0):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.call("screenshot", path=str(path).replace("\\", "/"))
        if upscale and upscale > 1:
            from PIL import Image
            img = Image.open(path).convert("RGB")
            up = img.resize((img.width * upscale, img.height * upscale), Image.Resampling.NEAREST)
            up_path = path.with_name(path.stem + f"@{upscale}x" + path.suffix)
            up.save(up_path)
            return path, up_path
        return path

    def save_state(self, path: Path):
        path = Path(path)
        if not path.is_absolute():
            path = ROOT / path
        path.parent.mkdir(parents=True, exist_ok=True)
        return self.call("save_state", path=str(path).replace("\\", "/"))

    def load_state(self, path: Path):
        path = Path(path)
        if not path.is_absolute():
            path = ROOT / path
        return self.call("load_state", path=str(path).replace("\\", "/"))

    def read_mem(self, address: int, length: int) -> bytes:
        res = self.call("read_mem", address=address, length=length)
        return bytes.fromhex(res["hex"])


def _parse_int(x: str) -> int:
    return int(x, 0)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Control the running FE7 session in mGBA")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("ping")
    sub.add_parser("info")

    p = sub.add_parser("press", help="press one or more buttons together")
    p.add_argument("keys", nargs="+")
    p.add_argument("--frames", type=int, default=3)
    p.add_argument("--release", type=int, default=6)
    p.add_argument("--times", type=int, default=1)
    p.add_argument("--wait", type=float, default=0.0)
    p.add_argument("--no-wait", action="store_true")

    p = sub.add_parser("steps", help="queue a compact input timeline")
    p.add_argument("spec", help="e.g. 'A:3:6|wait:30:0|A+B:2:8'; hold:release after each key, 'wait' idles")
    p.add_argument("--lead", type=float, default=0.0)
    p.add_argument("--tail", type=float, default=0.1)

    p = sub.add_parser("shot", help="take screenshot (native 240x160 + optional upscale)")
    p.add_argument("name", nargs="?", default="latest")
    p.add_argument("--dir", default="observations", choices=["observations", "highlights"])
    p.add_argument("--up", type=int, default=3)
    p.add_argument("--raw-only", action="store_true")

    p = sub.add_parser("save", help="save emulator state")
    p.add_argument("path", nargs="?", default=str(STATE_DIR / "checkpoint.sav"))

    p = sub.add_parser("load", help="load emulator state")
    p.add_argument("path")

    p = sub.add_parser("read", help="read memory as hex")
    p.add_argument("address")
    p.add_argument("length", type=_parse_int)
    p.add_argument("--out", help="optional raw binary output path")

    p = sub.add_parser("wait", help="wait until queued inputs finish")
    p.add_argument("--timeout", type=float, default=30.0)

    args = ap.parse_args(argv)

    try:
        with Bridge() as b:
            if args.cmd == "ping":
                print(json.dumps(b.call("ping")))
            elif args.cmd == "info":
                print(json.dumps(b.info(), ensure_ascii=False, indent=2))
            elif args.cmd == "press":
                for i in range(args.times):
                    b.press(args.keys, args.frames, args.release)
                    if not args.no_wait:
                        b.wait_idle()
                print(json.dumps({"keys": args.keys, "times": args.times, "sent": True}))
            elif args.cmd == "steps":
                steps = []
                spec = args.spec.strip()
                if spec.startswith("["):
                    steps = json.loads(spec)
                else:
                    for token in spec.split("|"):
                        if not token.strip():
                            continue
                        parts = token.split(":")
                        keypart = parts[0]
                        hold = int(parts[1]) if len(parts) > 1 and parts[1] else 3
                        rel = int(parts[2]) if len(parts) > 2 and parts[2] else 6
                        if keypart == "wait":
                            steps.append(("wait", hold, 0))
                        else:
                            keys = keypart.split("+")
                            steps.append((keys, hold, rel))
                frames = b.run_sequence(steps, lead_in=args.lead, tail_wait=args.tail)
                print(json.dumps({"frames": frames, "done": True}))
            elif args.cmd == "shot":
                base = OBS_DIR if args.dir == "observations" else HILITE_DIR
                path = base / f"{args.name}.png"
                res = b.screenshot(path, upscale=0 if args.raw_only else args.up)
                print(json.dumps([str(x) for x in (res if isinstance(res, tuple) else (res,))]))
            elif args.cmd == "save":
                print(json.dumps(b.save_state(Path(args.path)), ensure_ascii=False))
            elif args.cmd == "load":
                print(json.dumps(b.load_state(Path(args.path)), ensure_ascii=False))
            elif args.cmd == "read":
                data = b.read_mem(int(args.address, 0), args.length)
                print(data.hex())
                if args.out:
                    Path(args.out).write_bytes(data)
            elif args.cmd == "wait":
                print(json.dumps(b.wait_idle(args.timeout)))
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
