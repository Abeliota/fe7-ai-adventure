#!/usr/bin/env python3
"""Run the FE7-AI-Adventure 2.1 release pipeline in order.

Order (as required by the 2.1 spec):
  update data (manual) → collect-screens → index-saves → validate-data →
  build_archive → validate-site → unittest → [optional git commit/push]

No game input is sent; resume/load is a separate gated tool.
Default does NOT commit or push. Use --push only when you intend to publish.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable


def run(label, args):
    print(f"\n=== {label} ===")
    r = subprocess.run([PY] + args, cwd=ROOT)
    if r.returncode != 0:
        print(f"FAILED at {label} (exit {r.returncode})", file=sys.stderr)
        raise SystemExit(r.returncode)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skip-index", action="store_true", help="不重新采集 screenshots/saves 索引（只改页面/文档时可用）")
    ap.add_argument("--skip-tests", action="store_true", help="不运行 unittest（不建议用于发布）")
    ap.add_argument("--push", action="store_true", help="全部通过后 git add -A / commit / push origin main")
    ap.add_argument("--message", default="Update FE7 archive 2.1", help="--push 时使用的提交信息")
    args = ap.parse_args(argv)
    if not args.skip_index:
        run("1/6 collect screenshots", ["tools/archive.py", "collect-screens"])
        run("2/6 index saves", ["tools/archive.py", "index-saves"])
    run("2b sync derived metrics", ["tools/archive.py", "sync-metrics"])
    run("3/6 validate source data", ["tools/archive.py", "validate-data"])
    run("4/6 build website", ["tools/build_archive.py"])
    run("5/6 validate generated site", ["tools/archive.py", "validate-site"])
    if not args.skip_tests:
        run("6/6 regression tests", ["-m", "unittest", "discover", "-s", "tests", "-v"])
    if args.push:
        print("\n=== publish: git add / commit / push ===")
        subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
        subprocess.run(["git", "commit", "-m", args.message], cwd=ROOT, check=True)
        for attempt in range(1, 4):
            print(f"push attempt {attempt}")
            r = subprocess.run(["git", "push", "origin", "main"], cwd=ROOT)
            if r.returncode == 0:
                break
        else:
            print("push failed after 3 attempts", file=sys.stderr)
            return 1
    else:
        print("\nPipeline passed. Not pushing (pass --push to publish).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
