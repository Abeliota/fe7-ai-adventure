#!/usr/bin/env python3
"""Unified, safe resume entry for FE7-AI-Adventure.

Default is read-only verification:
  python tools/resume.py --check
It reads data/current_state.json, checks recovery_point exists, compares its
SHA-256 with current_state.recovery_point_sha256 and saves_index.json, and
prints the timeline / next actions. It NEVER loads a save or sends input.

Loading is explicit and gated (only use after the user has allowed gameplay):
  python tools/resume.py --load --user-approved
Without --user-approved, --load refuses to run. The tool does not send
keypresses or make gameplay decisions; it only does ping -> load -> status via
the existing fe7ctl/fe7game CLI.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check() -> tuple[bool, dict]:
    cur = json.loads((DATA / "current_state.json").read_text(encoding="utf-8"))
    si = json.loads((DATA / "saves_index.json").read_text(encoding="utf-8")) if (DATA / "saves_index.json").exists() else {"entries": []}
    rel = cur.get("recovery_point")
    p = ROOT / rel if rel else None
    exists = bool(p and p.exists() and p.stat().st_size > 0)
    actual = sha256_file(p) if exists else None
    expected_state = cur.get("recovery_point_sha256")
    idx_entry = next((e for e in si.get("entries", []) if e.get("path") == rel), None)
    expected_index = idx_entry.get("sha256") if idx_entry else None
    ok = bool(exists and expected_state and expected_index and actual == expected_state == expected_index and cur.get("is_live") is False)
    info = {
        "chapter_id": cur.get("chapter_id"),
        "chapter_title_zh": cur.get("chapter_title_zh"),
        "turn": cur.get("turn"),
        "phase": cur.get("phase"),
        "mode": cur.get("mode"),
        "status_label": cur.get("status_label"),
        "is_live": cur.get("is_live"),
        "recovery_point": rel,
        "recovery_timeline_id": cur.get("recovery_timeline_id") or cur.get("timeline_id"),
        "exists": exists,
        "size_bytes": p.stat().st_size if exists else None,
        "observed_at": cur.get("observed_at"),
        "sha256_actual": actual,
        "sha256_current_state": expected_state,
        "sha256_saves_index": expected_index,
        "hash_ok": ok,
        "next_actions_zh": cur.get("next_actions_zh", []),
        "uncertainties": cur.get("uncertainties", []),
        "enemy_scanned_count": cur.get("enemy_scanned_count"),
        "enemy_inferred_remaining": cur.get("enemy_inferred_remaining"),
    }
    return ok, info


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true", help="只读检查恢复点存在性与 SHA-256（默认）")
    g.add_argument("--load", action="store_true", help="实际加载恢复点（必须同时 --user-approved；会改变模拟器状态）")
    ap.add_argument("--user-approved", action="store_true", help="用户已明确允许继续游戏/加载存档；未提供时 --load 拒绝执行")
    ap.add_argument("--json", action="store_true", help="JSON 输出（--check）")
    args = ap.parse_args(argv)
    if not args.load and not args.check:
        args.check = True
    ok, info = check()
    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        print(f"状态：{info['status_label']} | {info['chapter_title_zh']} | Turn {info['turn']} | {info['phase']}")
        print(f"模式：{info['mode']} · is_live={info['is_live']} · 观测 {info['observed_at']}")
        print(f"恢复点：{info['recovery_point']}")
        print(f"时间线：{info['recovery_timeline_id'] or '未记录'}")
        print(f"存在：{info['exists']} · 大小 {info['size_bytes']} B")
        print(f"SHA-256 实际：{info['sha256_actual']}")
        print(f"SHA-256 current_state：{info['sha256_current_state']}")
        print(f"SHA-256 saves_index：{info['sha256_saves_index']}")
        print("校验：" + ("PASS" if info["hash_ok"] else "FAIL"))
        print("下一步（仅参考，AI 自行决策；未获用户允许不执行）：")
        for n in info["next_actions_zh"]:
            print(" -", n)
        print("未知/待确认：", "；".join(info["uncertainties"]) or "无")
        print("提示：本命令默认只读。恢复游戏需用户明确允许后：python tools/resume.py --load --user-approved")
    if args.load:
        if not args.user_approved:
            print("拒绝加载：未提供 --user-approved。只有用户明确允许继续游戏后才可执行加载。", file=sys.stderr)
            return 3
        if not ok:
            print("拒绝加载：恢复点缺失或 SHA-256 校验失败；请先人工核对 current_state/saves_index。", file=sys.stderr)
            return 2
        print("用户已授权；调用现有 fe7ctl/fe7game：ping → load → status（不发送任何游戏按键）。")
        cmds = [
            [sys.executable, str(ROOT / "tools/fe7ctl.py"), "ping"],
            [sys.executable, str(ROOT / "tools/fe7ctl.py"), "load", info["recovery_point"]],
            [sys.executable, str(ROOT / "tools/fe7game.py"), "status"],
        ]
        for c in cmds:
            r = subprocess.run(c, cwd=ROOT)
            if r.returncode != 0:
                print(f"命令失败（exit {r.returncode}）：{' '.join(c[1:])}", file=sys.stderr)
                return r.returncode or 1
        print("加载完成。后续按键/决策需按当前游戏状态与用户授权执行。")
        return 0
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
