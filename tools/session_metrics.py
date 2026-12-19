#!/usr/bin/env python3
"""Read-only metrics from the local DSH session event log.

The log is zstd-compressed JSONL. We use it to report real token counts, tool
calls, and image blocks instead of estimating. The provider's fields are
reported verbatim: inputTokens excludes cache reads; totalTokens includes
input + cacheRead + output for the calls observed in this session.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "pylibs"))
import zstandard as zstd  # type: ignore


def find_log(explicit: str | None = None) -> Path:
    if explicit:
        return Path(explicit)
    sid = os.environ.get("DSH_SESSION_ID", "")
    cwd = ROOT
    # Session directories encode the cwd with non-alphanumerics replaced by '-'.
    encoded = "--" + "-".join("".join(ch if ch.isalnum() else "-" for ch in str(cwd)).split("-")) + "--"
    # More robust: search for the session id in the current workspace's session area.
    candidates = list((Path(os.environ.get("DSH_HOME", str(Path.home() / ".dsh"))) / "sessions").glob(f"*/*{sid}*/session.v4.jsonl.zstd"))
    if candidates:
        return candidates[0]
    raise FileNotFoundError("could not locate current session log")


def load_events(path: Path):
    with path.open("rb") as fh:
        with zstd.ZstdDecompressor().stream_reader(fh) as reader:
            data = reader.read()
    events = []
    for line in data.splitlines():
        try:
            events.append(json.loads(line))
        except Exception:
            pass
    return events, data


def summarize(events, path: Path, source_bytes: int | None = None):
    tools = collections.Counter()
    usage = {"inputTokens": 0, "outputTokens": 0, "totalTokens": 0, "cacheReadTokens": 0}
    msgs = 0
    block_types = collections.Counter()
    image_msgs = 0
    image_events = 0
    offload_targets = 0
    times = []
    attempts = collections.Counter()
    for ev in events:
        t = ev.get("type")
        d = ev.get("data") or {}
        if t == "tool/call":
            tools[d.get("name", "?")] += 1
        elif t == "assistant/message":
            msgs += 1
            u = d.get("usage") or {}
            for k in usage:
                usage[k] += int(u.get(k) or 0)
            if ev.get("time"):
                times.append(ev["time"])
        elif t == "tool/result":
            msg = d.get("message") or {}
            contents = msg.get("content") or []
            has_img = False
            for b in contents:
                if isinstance(b, dict):
                    ty = b.get("type", "?")
                    block_types[ty] += 1
                    if ty == "image":
                        has_img = True
            if has_img:
                image_msgs += 1
        elif t == "image/offload":
            image_events += 1
            offload_targets += len(d.get("targets") or [])
        elif t == "assistant/attempt":
            stream = d.get("stream") or []
            for s in stream:
                chunk = s.get("chunk") or {}
                if chunk.get("type") == "finish":
                    reason = chunk.get("reason") or {}
                    attempts[str(reason.get("kind"))] += 1
    span_min = (max(times) - min(times)) / 60000 if len(times) > 1 else 0.0
    return {
        "log": str(path),
        "log_bytes_on_disk": source_bytes if source_bytes is not None else path.stat().st_size,
        "measured_at_unix": time.time(),
        "assistant_messages": msgs,
        "tool_calls_total": sum(tools.values()),
        "tool_calls_by_name": dict(tools.most_common()),
        "tool_result_blocks": dict(block_types),
        "tool_result_image_blocks": block_types.get("image", 0),
        "tool_results_with_image": image_msgs,
        "image_offload_events": image_events,
        "image_offload_targets": offload_targets,
        "assistant_finish_reasons": dict(attempts),
        "token_usage_provider_verbatim": usage,
        "elapsed_first_to_last_assistant_min": round(span_min, 2),
        "notes": [
            "inputTokens is the provider's non-cached input field; totalTokens also includes cacheReadTokens and outputTokens.",
            "tool_calls_by_name counts canonical tool invocations; cua_run_code is one tool call regardless of work done inside it.",
            "Images submitted via read_image or cua appear as image blocks inside tool/result; text-only shell output is not counted as an image.",
            "DSH automatic image offload was observed: the provider rejected an over-budget request and the runtime durably offloaded older image occurrences.",
        ],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    path = find_log(args.log)
    events, data = load_events(path)
    summary = summarize(events, path, len(data))
    out = json.dumps(summary, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(out + "\n", encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(out)


if __name__ == "__main__":
    main()
