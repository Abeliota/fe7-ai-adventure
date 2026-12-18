#!/usr/bin/env python3
"""High-level, event-driven FE7 operations for the local mGBA session.

The model decides *what* to do. This module executes the mechanics, captures
the result, and reports compact structured facts instead of a stream of images.
It never writes memory or ROM, never touches cheat functions, and offers no
tactical solver.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "pylibs"))

import cv2  # type: ignore
import numpy as np  # type: ignore

import fe7vision as vis
from fe7ctl import Bridge, OBS_DIR, STATE_DIR, LOG_DIR

LIVE = OBS_DIR / "_live.png"
ACTION_LOG = LOG_DIR / "actions.jsonl"
RUNTIME_STATE = ROOT / "memory" / "runtime_state.json"
DIALOGUE_LOG = LOG_DIR / "dialogue"


def _log_action(cmd: str, **fields):
    ACTION_LOG.parent.mkdir(parents=True, exist_ok=True)
    rec = {"t": time.time(), "cmd": cmd, **fields}
    with open(ACTION_LOG, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n")


def _changed_pixels(path_a: Path, path_b: Path) -> int:
    a = cv2.imread(str(path_a), cv2.IMREAD_COLOR)
    b = cv2.imread(str(path_b), cv2.IMREAD_COLOR)
    if a is None or b is None or a.shape != b.shape:
        return 999999
    d = cv2.absdiff(a, b).max(axis=2)
    return int((d > 12).sum())


class Game:
    def __init__(self):
        self.b = Bridge()
        self.t0 = time.time()
        self.last_state = None

    def close(self):
        self.b.close()

    # ---------------- captures / observations ----------------
    def shot(self, path: Path | str | None = None) -> Path:
        p = Path(path) if path else LIVE
        p.parent.mkdir(parents=True, exist_ok=True)
        self.b.screenshot(p, upscale=0)
        return p

    def wait_frames(self, n: int):
        self.b.run_sequence([("wait", int(n), 0)])

    def press(self, key: str, hold: int = 3, release: int = 10, wait_frames: int = 0):
        self.b.press([key], hold, release)
        self.b.wait_idle(timeout=15)
        if wait_frames:
            self.wait_frames(wait_frames)

    def status(self, tries: int = 5) -> dict:
        """Fresh screenshot -> classified state. Cheap OCR is cached by hash."""
        st = None
        for i in range(max(1, tries)):
            self.shot()
            st = vis.analyze_screenshot(LIVE)
            # The map cursor pulses; take a few cheap frames to catch its white-dot phase.
            if st["screen_type"] == "map" and st["cursor"] is None:
                self.wait_frames(3)
                continue
            break
        self.last_state = st
        return st

    def get_cursor(self, tries: int = 8) -> dict | None:
        """Cheap cursor detection only (no OCR), retrying across the pulse phase."""
        for i in range(tries):
            self.shot()
            rgb, _ = vis.load_rgb(LIVE)
            cur = vis.detect_cursor(rgb)
            if cur is not None:
                return cur
            self.wait_frames(2)
        return None

    def wait_until_stable(self, step_frames: int = 16, max_rounds: int = 50,
                          quiet_rounds: int = 2, small_change_px: int = 32) -> Path:
        """Wait until the screen barely changes between two samples.

        Tiny changes (blinking continue arrow, sparkle) are ignored. A pulsing
        map cursor changes more than the threshold, so do not call this while
        sitting on the map waiting for a decision; it is meant for text/menus.
        """
        self.shot()
        prev = LIVE.read_bytes()
        stable = 0
        for _ in range(max_rounds):
            self.wait_frames(step_frames)
            self.shot()
            cur = LIVE.read_bytes()
            if cur == prev:
                stable += 1
            else:
                # Compare pixels via cv2; screenshots are 240x160 so this is tiny.
                a = cv2.imdecode(np.frombuffer(prev, np.uint8), cv2.IMREAD_COLOR)
                b = cv2.imdecode(np.frombuffer(cur, np.uint8), cv2.IMREAD_COLOR)
                changed = int((cv2.absdiff(a, b).max(axis=2) > 12).sum()) if a is not None and b is not None and a.shape == b.shape else 999999
                if changed < small_change_px:
                    stable += 1
                else:
                    stable = 0
            prev = cur
            if stable >= quiet_rounds:
                break
        return LIVE

    # ---------------- text / story ----------------
    def advance_dialogue(self, max_presses: int = 80, tag: str | None = None,
                         highlight_regex: str | None = None,
                         stop_on_choice: bool = True) -> dict:
        """Read every text page with OCR, tap A, and return a full transcript.

        It stops as soon as the screen is no longer a message/title: at a map,
        action menu, battle forecast, etc. Yes/No question windows are left for
        the player to decide unless stop_on_choice is False.
        """
        t0 = time.time()
        st0 = self.status(tries=2)
        if not (st0["screen_type"] == "chapter_title" or
                (st0["screen_type"] == "dialogue" and st0["flags"]["message_box"]) or
                (st0["screen_type"] == "dialogue" and st0["flags"].get("menu") and st0["flags"].get("message_box"))):
            return {"pages": [], "presses": 0, "stopped_reason": "not_message",
                    "final_screen": vis.brief(st0), "tag": tag}

        pages = []
        presses = 0
        stop_reason = "max_presses"
        kept = []
        for _ in range(max_presses + 1):
            self.wait_until_stable(step_frames=16, max_rounds=55, quiet_rounds=2)
            st = vis.analyze_screenshot(LIVE)
            self.last_state = st
            is_msg = st["screen_type"] == "chapter_title" or (
                st["screen_type"] == "dialogue" and st["flags"]["message_box"])
            if not is_msg:
                stop_reason = "not_message"
                break
            page_text = st["ocr_text"].strip()
            if not pages or pages[-1]["sha1"] != st["sha1"]:
                pages.append({"index": len(pages), "sha1": st["sha1"], "screen_type": st["screen_type"],
                              "text": page_text, "ocr_text": page_text})
            if highlight_regex and re.search(highlight_regex, page_text, re.I):
                if not kept or kept[-1]["sha1"] != st["sha1"]:
                    safe = re.sub(r"[^A-Za-z0-9]+", "_", page_text)[:36].strip("_") or "line"
                    hp = OBS_DIR / f"auto_{tag or 'dialogue'}_{len(kept):02d}_{safe}.png"
                    hp.write_bytes(LIVE.read_bytes())
                    kept.append({"path": str(hp), "sha1": st["sha1"], "text": page_text})
            if stop_on_choice and st["flags"]["message_box"]:
                opts = set(st["flags"].get("menu") or [])
                # The confirmation screen has Yes/No next to a prompt. Leave it for a human/model decision.
                if ("Yes" in opts or "No" in opts) and st["screen_type"] != "chapter_title":
                    stop_reason = "choice"
                    break
            if presses >= max_presses:
                stop_reason = "max_presses"
                break
            self.b.press(["A"], 3, 10)
            self.b.wait_idle(timeout=15)
            presses += 1

        # One final OCR of the stable stopping frame.
        final = vis.analyze_screenshot(LIVE)
        self.last_state = final
        tag = tag or time.strftime("dialogue_%Y%m%d_%H%M%S")
        DIALOGUE_LOG.mkdir(parents=True, exist_ok=True)
        rec = {"tag": tag, "started": round(t0, 3), "seconds": round(time.time() - t0, 2),
               "presses": presses, "stopped_reason": stop_reason,
               "pages": pages, "kept": kept, "final_screen": vis.brief(final)}
        (DIALOGUE_LOG / f"{tag}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        (DIALOGUE_LOG / f"{tag}.txt").write_text(
            f"# {tag}\n" + "\n\n".join(f"[{p['index']:02d}] {p['text']}" for p in pages) + "\n", encoding="utf-8")
        _log_action("advance_dialogue", tag=tag, presses=presses, pages=len(pages),
                    stopped_reason=stop_reason, seconds=round(time.time() - t0, 2))
        return {"pages": pages, "presses": presses, "stopped_reason": stop_reason,
                "final_screen": vis.brief(final), "tag": tag,
                "kept": kept, "transcript": str(DIALOGUE_LOG / f"{tag}.txt")}

    # ---------------- cursor / map mechanics ----------------
    def cursor_to(self, x: float | None = None, y: float | None = None,
                  dx: int = 0, dy: int = 0, max_steps: int = 60) -> dict:
        """Move the map cursor to a screen-pixel tile center (or relative delta).

        Tracks camera pans: after each one-tile D-pad press we compare observed
        cursor movement with the expected 16 px. Any missing movement is a
        scroll, so the target's screen coordinate is shifted by that amount.
        """
        cur = self.get_cursor(tries=10)
        if cur is None:
            raise RuntimeError("cursor not detected; refusing to move blindly")
        if x is None or y is None:
            x = cur["cx"] + 16.0 * dx
            y = cur["cy"] + 16.0 * dy
        target = [float(x), float(y)]
        moved = 0
        for _ in range(max_steps):
            cur = self.get_cursor(tries=10)
            if cur is None:
                raise RuntimeError("cursor detection lost mid-move")
            ddx = int(round((target[0] - cur["cx"]) / 16.0))
            ddy = int(round((target[1] - cur["cy"]) / 16.0))
            if ddx == 0 and ddy == 0:
                _log_action("cursor_to", target=[round(target[0], 1), round(target[1], 1)],
                            moved=moved, cursor=[cur["cx"], cur["cy"]])
                return {"cursor": cur, "moved": moved, "target": [round(x, 1), round(y, 1)]}
            if ddx != 0:
                key, ex, ey = ("Right", 16, 0) if ddx > 0 else ("Left", -16, 0)
            else:
                key, ex, ey = ("Down", 0, 16) if ddy > 0 else ("Up", 0, -16)
            self.b.press([key], 2, 8)
            self.b.wait_idle(timeout=15)
            self.wait_frames(2)
            new = self.get_cursor(tries=10)
            if new is None:
                raise RuntimeError("cursor detection lost after a step")
            # Screen-space response should be exactly (ex, ey); any difference is camera scroll.
            shift_x = ex - (new["cx"] - cur["cx"])
            shift_y = ey - (new["cy"] - cur["cy"])
            target[0] -= shift_x
            target[1] -= shift_y
            moved += 1
            if abs(shift_x) > 20 or abs(shift_y) > 20:
                raise RuntimeError(f"implausible cursor response: expected {(ex, ey)}, got {(new['cx']-cur['cx'], new['cy']-cur['cy'])}")
        raise RuntimeError(f"cursor did not reach target in {max_steps} steps")

    def wait_for_player(self, timeout: float = 45.0, poll_frames: int = 24) -> dict:
        """Wait cheaply for a player-turn map cursor; no OCR until cursor appears."""
        t0 = time.time()
        while time.time() - t0 < timeout:
            cur = self.get_cursor(tries=1)
            if cur is not None:
                st = self.status(tries=3)
                if st["screen_type"] == "map":
                    _log_action("wait_for_player", ok=True, seconds=round(time.time() - t0, 2))
                    return {"ok": True, "seconds": round(time.time() - t0, 2), "screen": vis.brief(st)}
                # Dialogue popped up over the map; hand it back rather than skipping blind.
                if st["screen_type"] == "dialogue":
                    return {"ok": False, "reason": "dialogue", "screen": vis.brief(st)}
            self.wait_frames(poll_frames)
        st = self.status(tries=2)
        return {"ok": False, "reason": "timeout", "screen": vis.brief(st)}

    # ---------------- state bookkeeping ----------------
    def record_event(self, tag: str, seconds: float = 8.0, press_key: str | None = None,
                     static_stop: int = 70, min_interval: float = 0.004) -> dict:
        """Record real frames of a transition/battle without invoking the vision model.

        A separate bridge connection runs a capture thread. Unique frames are
        stored (SHA-1 deduplicated) under screenshots/observations/events/<tag>/;
        the model only looks at a curated contact sheet if needed. If press_key
        is given, the key is pressed just after capture starts (use 'A' on a
        battle forecast to record the battle itself).
        """
        outdir = OBS_DIR / "events" / tag
        outdir.mkdir(parents=True, exist_ok=True)
        frames = []
        seen_hashes = set()
        errors = []
        stop_flag = {"stop": False}

        def worker():
            b = Bridge()
            prev_hash = None
            static_count = 0
            t0 = time.time()
            tmp = outdir / "_capture_tmp.png"
            try:
                while time.time() - t0 < seconds and not stop_flag["stop"]:
                    b.screenshot(tmp, upscale=0)
                    raw = tmp.read_bytes()
                    h = hashlib.sha1(raw).hexdigest()
                    if h != prev_hash:
                        prev_hash = h
                        static_count = 0
                        # Save each distinct frame once. Looping animations
                        # revisit old frames; re-saving them wastes disk and
                        # makes contact-sheet review noisy.
                        if h not in seen_hashes and len(frames) < 220:
                            seen_hashes.add(h)
                            dest = outdir / f"f{len(frames):03d}_{h[:8]}.png"
                            dest.write_bytes(raw)
                            frames.append({"index": len(frames), "file": str(dest),
                                           "rel": str(dest.relative_to(ROOT)).replace("\\", "/"),
                                           "sha1": h, "t": round(time.time() - t0, 3)})
                    else:
                        static_count += 1
                    if static_count >= static_stop:
                        break
                    time.sleep(min_interval)
            except Exception as exc:  # keep partial captures
                errors.append(f"{type(exc).__name__}: {exc}")
            finally:
                try:
                    b.close()
                except Exception:
                    pass
                try:
                    if tmp.exists():
                        tmp.unlink()
                except Exception:
                    pass

        th = threading.Thread(target=worker, daemon=True)
        th.start()
        time.sleep(0.04)
        if press_key:
            self.b.press([press_key], 3, 10)
            self.b.wait_idle(timeout=15)
        th.join(timeout=seconds + 4.0)
        final_state = None
        if frames:
            final_state = vis.analyze_screenshot(frames[-1]["file"])
            self.last_state = final_state
        manifest = {"tag": tag, "seconds": seconds, "press_key": press_key,
                    "frames": frames, "errors": errors,
                    "final_screen": vis.brief(final_state) if final_state else None}
        (outdir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        _log_action("record_event", tag=tag, frames=len(frames), seconds=seconds,
                    pressed=press_key, errors=len(errors))
        return manifest

    # ---------------- state bookkeeping ----------------
    def update_runtime(self, **updates):
        old = {}
        if RUNTIME_STATE.exists():
            try:
                old = json.loads(RUNTIME_STATE.read_text(encoding="utf-8"))
            except Exception:
                old = {}
        old.update(updates)
        old["updated_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        RUNTIME_STATE.parent.mkdir(parents=True, exist_ok=True)
        RUNTIME_STATE.write_text(json.dumps(old, ensure_ascii=False, indent=2), encoding="utf-8")
        return old


def _print(obj, full=False):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("status"); p.add_argument("--full", action="store_true"); p.add_argument("--keep", default=None)
    p = sub.add_parser("cursor"); p.add_argument("--tries", type=int, default=10)
    p = sub.add_parser("press"); p.add_argument("key"); p.add_argument("--hold", type=int, default=3); p.add_argument("--release", type=int, default=10); p.add_argument("--wait", type=int, default=25); p.add_argument("--status", action="store_true")
    p = sub.add_parser("wait-frames"); p.add_argument("n", type=int)
    p = sub.add_parser("settle"); p.add_argument("--step-frames", type=int, default=16); p.add_argument("--max-rounds", type=int, default=55)
    p = sub.add_parser("dialogue"); p.add_argument("--max", type=int, default=80); p.add_argument("--tag", default=None); p.add_argument("--highlight-regex", default=None); p.add_argument("--allow-choices", action="store_true")
    p = sub.add_parser("wait-player"); p.add_argument("--timeout", type=float, default=45.0)
    p = sub.add_parser("cursor-move"); p.add_argument("--dx", type=int, default=0); p.add_argument("--dy", type=int, default=0); p.add_argument("--to", nargs=2, type=float, default=None)
    p = sub.add_parser("record-event"); p.add_argument("--tag", required=True); p.add_argument("--seconds", type=float, default=8.0); p.add_argument("--press", default=None); p.add_argument("--static-stop", type=int, default=70)
    p = sub.add_parser("update-state")
    p.add_argument("--json", default=None, help="inline JSON object (prefer --set from PowerShell)")
    p.add_argument("--json-file", default=None)
    p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    p = sub.add_parser("metrics"); p.add_argument("--out", default=None)

    args = ap.parse_args(argv)
    if args.cmd == "metrics":
        import session_metrics as sm
        path = sm.find_log()
        events, data = sm.load_events(path)
        summary = sm.summarize(events, path, len(data))
        if args.out:
            Path(args.out).write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        _print(summary)
        return 0

    g = Game()
    try:
        if args.cmd == "status":
            st = g.status()
            if args.keep:
                keep = OBS_DIR / f"{args.keep}.png"
                keep.write_bytes(LIVE.read_bytes())
                st["kept"] = str(keep)
            _print(st if args.full else vis.brief(st))
        elif args.cmd == "cursor":
            _print(g.get_cursor(tries=args.tries))
        elif args.cmd == "press":
            g.press(args.key, args.hold, args.release, args.wait)
            if args.status:
                _print(vis.brief(g.status()))
            else:
                _print({"ok": True, "key": args.key})
        elif args.cmd == "wait-frames":
            g.wait_frames(args.n); _print({"ok": True, "frames": args.n})
        elif args.cmd == "settle":
            g.wait_until_stable(step_frames=args.step_frames, max_rounds=args.max_rounds)
            _print(vis.brief(g.status(tries=3)))
        elif args.cmd == "dialogue":
            res = g.advance_dialogue(max_presses=args.max, tag=args.tag,
                                     highlight_regex=args.highlight_regex,
                                     stop_on_choice=not args.allow_choices)
            _print(res)
        elif args.cmd == "wait-player":
            _print(g.wait_for_player(args.timeout))
        elif args.cmd == "cursor-move":
            if args.to is not None:
                _print(g.cursor_to(x=args.to[0], y=args.to[1]))
            else:
                _print(g.cursor_to(dx=args.dx, dy=args.dy))
        elif args.cmd == "record-event":
            res = g.record_event(args.tag, seconds=args.seconds, press_key=args.press, static_stop=args.static_stop)
            _print({"tag": res["tag"], "seconds": res["seconds"],
                    "unique_frames": len(res["frames"]), "errors": res["errors"],
                    "final_screen": res["final_screen"],
                    "sample_frames": [f["rel"] for f in res["frames"][:3] + res["frames"][-3:]]})
        elif args.cmd == "update-state":
            patch = {}
            if args.json_file:
                patch.update(json.loads(Path(args.json_file).read_text(encoding="utf-8")))
            if args.json:
                patch.update(json.loads(args.json))
            for kv in args.set:
                k, _, v = kv.partition("=")
                vv = v
                if v.lower() in ("true", "false"):
                    vv = (v.lower() == "true")
                else:
                    try:
                        vv = int(v)
                    except ValueError:
                        pass
                patch[k] = vv
            _print(g.update_runtime(**patch))
    except Exception as exc:
        print(json.dumps({"error": f"{type(exc).__name__}: {exc}"}, ensure_ascii=False), file=sys.stderr)
        return 2
    finally:
        g.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
