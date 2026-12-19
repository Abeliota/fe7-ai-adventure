#!/usr/bin/env python3
"""Lightweight experience lookup + closed-loop usage logging for FE7-AI-Adventure.

This tool only RETRIEVES relevant experiences and records what the AI decided
afterwards. It never chooses actions, orders units, or writes game state.

Examples:
  python tools/experience_lookup.py --scene end_turn --chapter ch14
  python tools/experience_lookup.py --scene boss_high_def --tag 高防 --limit 4
  python tools/experience_lookup.py --action attack --chapter ch14 --json

Logging a usage record (run only after the actual in-game decision/outcome):
  python tools/experience_lookup.py --scene low_hp --chapter ch14 --turn 2 --log \
      --returned EXP-003,EXP-005,EXP-011 --applicable EXP-005,EXP-011 \
      --adopted EXP-005 --outcome success --result "退回安全格并结束回合" \
      --error-category none
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TZ = timezone(timedelta(hours=8))


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def split_csv(s):
    return [x.strip() for x in (s or "").split(",") if x.strip()]


def retrieve(scene=None, tags=None, chapter=None, action=None, limit=5):
    exps = load("experiences.json")["experiences"]
    scenes_doc = load("experience_scenes.json")
    scenes = scenes_doc["scenes"]
    action_scenes = scenes_doc.get("action_scenes", {})
    tags = tags or []
    wanted_scenes = []
    if scene:
        wanted_scenes.extend([s.strip() for s in scene.split(",") if s.strip()])
    if action and action in action_scenes:
        wanted_scenes.extend(action_scenes[action])
    wanted_scenes = list(dict.fromkeys(wanted_scenes))
    scene_exp = set()
    for sc in wanted_scenes:
        if sc in scenes:
            scene_exp.update(scenes[sc].get("exp_ids", []))
    scored = []
    for x in exps:
        score = 0
        reasons = []
        if x["id"] in scene_exp:
            score += 4; reasons.append("场景")
        xtags = set(x.get("tags", []))
        hit_tags = xtags.intersection(tags)
        if hit_tags:
            score += 2 * len(hit_tags); reasons.append("标签:" + ",".join(sorted(hit_tags)))
        if chapter and chapter in x.get("source_chapter_ids", []):
            score += 1; reasons.append("来源章节")
        if chapter and any(a.get("chapter_id") == chapter for a in x.get("applications", []) + x.get("violations", [])):
            score += 1; reasons.append("曾应用于本章")
        # if no filter at all, return all with base score; otherwise require a match
        has_filter = bool(wanted_scenes or tags or chapter or action)
        if has_filter and score == 0:
            continue
        scored.append({"id": x["id"], "score": score, "reasons": reasons, "exp": x})
    scored.sort(key=lambda z: (-z["score"], z["id"]))
    return scored[:max(1, limit)], scenes, scenes_doc


def print_results(results, scene=None, chapter=None, tags=None, action=None):
    print("FE7 经验检索（只提供相关经验与提示；不替 AI 做决定）")
    print(f"查询：scene={scene or '—'} chapter={chapter or '—'} tags={','.join(tags or []) or '—'} action={action or '—'}")
    if not results:
        print("未找到匹配；考虑补充标签/场景映射，或按 knowledge_gap 记录。")
        return
    for i, r in enumerate(results, 1):
        x = r["exp"]
        print(f"\n{i}. {x['id']} [{x['category']}] {x['title_zh']}  (score={r['score']}; {','.join(r['reasons']) or '概览'})")
        print(f"   {x['statement_zh']}")
        print(f"   触发：{x['trigger_zh']}")
        print(f"   来源：{','.join(x.get('source_chapter_ids', []))} · 可信度 {x.get('confidence')} · 标签 {','.join(x.get('tags', []))}")
        if x.get("exceptions_zh"):
            print("   例外：" + " / ".join(x["exceptions_zh"]))
        apps = x.get("applications", [])
        viol = x.get("violations", [])
        print(f"   记录：应用 {len(apps)} · 违反 {len(viol)}")


def _dedupe(seq):
    return list(dict.fromkeys(seq))


def _err(msg):
    print(msg, file=sys.stderr)
    return 2


def _refs_for(args, chapter, timeline_id, save_id, timeline_map, event_map, saves_by_id, chapters):
    """Resolve & validate lightweight stable references for one log record.

    Returns (refs, error_message). Auto-fills current timeline/save only when
    logging against the current chapter; otherwise references are optional.
    """
    cur = load("current_state.json") if (DATA / "current_state.json").exists() else {}
    si = load("saves_index.json") if (DATA / "saves_index.json").exists() else {"entries": []}
    cur_entry = next((e for e in si.get("entries", []) if e.get("status") == "current"), None)
    if timeline_id is None and cur and chapter == cur.get("chapter_id"):
        timeline_id = cur.get("recovery_timeline_id") or cur.get("timeline_id")
    if timeline_id is not None:
        if timeline_id not in timeline_map:
            return None, f"timeline 不存在：{timeline_id}"
        if timeline_map[timeline_id].get("chapter_id") != chapter:
            return None, f"timeline {timeline_id} 属于 {timeline_map[timeline_id].get('chapter_id')}，与 chapter {chapter} 不一致"
    if save_id is None and cur_entry and chapter == cur.get("chapter_id") and timeline_id == cur.get("recovery_timeline_id"):
        save_id = cur_entry.get("id")
    if save_id is not None:
        if save_id not in saves_by_id:
            return None, f"save-id 不存在：{save_id}"
        sv = saves_by_id[save_id]
        if sv.get("chapter_id") is not None and sv["chapter_id"] != chapter:
            return None, f"存档 {save_id} 属于章节 {sv['chapter_id']}，与 chapter {chapter} 不一致"
        if timeline_id is not None and sv.get("timeline_id") not in ("main", "in_game") and sv["timeline_id"] != timeline_id:
            return None, f"存档 {save_id} 属于时间线 {sv.get('timeline_id')}，与 timeline {timeline_id} 不一致"
    rp = getattr(args, "recovery_point", None)
    if rp is not None:
        if not (ROOT / rp).exists():
            return None, f"recovery-point 文件不存在：{rp}"
        if save_id is not None and saves_by_id[save_id]["path"] != rp:
            return None, f"recovery-point 与 save-id 的存档路径不一致：{rp} != {saves_by_id[save_id]['path']}"
        if save_id is None:
            by_path = next((e for e in si.get("entries", []) if e.get("path") == rp), None)
            if by_path is None:
                return None, f"recovery-point 不在 saves_index 中：{rp}"
            save_id = by_path["id"]
    tev = getattr(args, "event", None)
    if tev is not None:
        if tev not in event_map:
            return None, f"event 不存在：{tev}"
        ev = event_map[tev]
        if ev.get("chapter_id") != chapter:
            return None, f"触发/关联事件 {tev} 属于 {ev.get('chapter_id')}，与 chapter {chapter} 不一致"
        if timeline_id is not None and ev.get("timeline_id") != timeline_id:
            return None, f"触发/关联事件 {tev} 属于时间线 {ev.get('timeline_id')}，与 timeline {timeline_id} 不一致"
    return {"timeline_id": timeline_id, "trigger_event_id": tev, "save_id": save_id, "recovery_point": rp}, None


def log_usage(args, returned_ids):
    """Validate and append one lightweight experience usage record.

    Logical rules:
      all IDs exist; applicable ⊆ returned; adopted ⊆ applicable;
      adopted/partially_adopted need adopted_ids; rejected/not_applicable/unknown
      must not carry adopted_ids; not_applicable means applicable_ids empty.
    """
    scenes_doc = load("experience_scenes.json")
    allowed_status = set(scenes_doc["adopted_values"])
    allowed_outcome = set(scenes_doc["outcome_values"])
    errs = set(scenes_doc["error_categories"])
    if args.error_category not in errs:
        return _err(f"error-category 必须是：{', '.join(sorted(errs))}")
    if args.outcome not in allowed_outcome:
        return _err(f"outcome 必须是：{', '.join(sorted(allowed_outcome))}")
    if not args.chapter or not args.scene:
        return _err("--log 需要 --chapter 与 --scene，便于把使用记录关联到章节/事件。")
    exps = load("experiences.json")["experiences"]
    all_ids = {x["id"] for x in exps}
    chapters = load("chapters.json")
    chapter_by = {c["id"]: c for c in chapters}
    if args.chapter not in chapter_by:
        return _err(f"chapter 不存在：{args.chapter}（可用：{', '.join(chapter_by)}）")
    if args.turn is not None and args.turn < 0:
        return _err("--turn 必须是非负整数")
    scene_list = [s.strip() for s in args.scene.split(",") if s.strip()]
    if len(scene_list) != 1 or scene_list[0] not in scenes_doc["scenes"]:
        return _err(f"--log 的 --scene 必须是单个有效场景：{', '.join(scenes_doc['scenes'])}")
    if args.action is not None and args.action not in scenes_doc.get("action_scenes", {}):
        return _err(f"action 不存在：{args.action}（可用：{', '.join(scenes_doc.get('action_scenes', {}))}）")
    # returned defaults to this retrieval's results; explicit --returned wins
    returned = _dedupe(split_csv(args.returned)) if args.returned is not None else _dedupe(returned_ids)
    applicable = _dedupe(split_csv(args.applicable or ""))
    adopted_arg = args.adopted
    adopted_ids = _dedupe(split_csv(args.adopted_ids or ""))
    for label, ids in (("returned", returned), ("applicable", applicable), ("adopted-ids", adopted_ids)):
        bad = [i for i in ids if i not in all_ids]
        if bad:
            return _err(f"{label} 中存在未知经验 ID：{bad}")
    if args.returned is not None and len(returned) != len(split_csv(args.returned)):
        return _err("returned 中有重复经验 ID")
    if len(applicable) != len(split_csv(args.applicable or "")):
        return _err("applicable 中有重复经验 ID")
    if len(adopted_ids) != len(split_csv(args.adopted_ids or "")):
        return _err("adopted-ids 中有重复经验 ID")
    # adopted status: explicit enum; legacy shorthand (status given as IDs); or inferred from --adopted-ids
    status = adopted_arg
    if status is None:
        status = "adopted" if adopted_ids else "unknown"
    elif status not in allowed_status:
        candidate = _dedupe(split_csv(status))
        if candidate and all(i in all_ids for i in candidate):
            if adopted_ids:
                return _err("--adopted 已作为经验 ID 列表使用，不能同时再传 --adopted-ids")
            adopted_ids = candidate
            status = "adopted"
        else:
            return _err(f"adopted 必须是：{', '.join(sorted(allowed_status))}（或仅传 --adopted-ids）")
    if not set(applicable).issubset(set(returned)):
        extra = [i for i in applicable if i not in returned]
        return _err(f"applicable 必须是 returned 的子集；未检索到却标适用：{extra}")
    if not set(adopted_ids).issubset(set(applicable)):
        extra = [i for i in adopted_ids if i not in applicable]
        return _err(f"adopted-ids 必须是 applicable 的子集；未标适用却标采用：{extra}")
    if status in ("adopted", "partially_adopted"):
        if not adopted_ids:
            return _err(f"--adopted {status} 需要 --adopted-ids（哪些经验实际被采用）")
    else:
        if adopted_ids:
            return _err(f"--adopted {status} 时不能传 --adopted-ids；如采用请用 adopted/partially_adopted")
    if status == "not_applicable" and applicable:
        return _err("--adopted not_applicable 时 applicable 必须为空")
    # reference integrity: chapter / timeline / event / save / recovery point
    tl_doc = load("timelines.json")
    timeline_map = {t["id"]: t for t in tl_doc.get("timelines", [])}
    event_map = {json.loads(l)["id"]: json.loads(l) for l in (DATA / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
    si = load("saves_index.json") if (DATA / "saves_index.json").exists() else {"entries": []}
    saves_by_id = {s["id"]: s for s in si.get("entries", [])}
    refs, msg = _refs_for(args, args.chapter, args.timeline, args.save_id, timeline_map, event_map, saves_by_id, chapters)
    if msg:
        return _err(msg)
    usage = [json.loads(l) for l in (DATA / "experience_usage.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()] if (DATA / "experience_usage.jsonl").exists() else []
    now = datetime.now(TZ).replace(microsecond=0)
    rec = {
        "id": "use-" + now.strftime("%Y%m%d-%H%M%S") + f"-{len(usage)+1:03d}",
        "timestamp": now.isoformat(),
        "chapter_id": args.chapter,
        "turn": args.turn,
        "scene": scene_list[0],
        "action": args.action,
        "query_tags": split_csv(args.tag),
        "returned_ids": returned,
        "applicable_ids": applicable,
        "adopted_ids": adopted_ids,
        "adopted": status,
        "outcome": args.outcome,
        "result_zh": args.result or "",
        "error_category": args.error_category,
        "error_note_zh": args.error_note or "",
        "notes_zh": args.notes or "",
        "decision_maker": "AI Mark",
        "tool_role": "retrieval_and_logging_only",
        **refs,
    }
    if any(r["id"] == rec["id"] for r in usage):
        return _err("usage id 冲突，请稍后重试")
    usage.append(rec)
    (DATA / "experience_usage.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in usage) + "\n", encoding="utf-8")
    tag = "（已自动关联当前时间线/恢复点）" if refs.get("timeline_id") or refs.get("save_id") else ""
    print(f"已记录 {rec['id']} → data/experience_usage.jsonl{tag}（工具不替 AI 做决定）")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scene", help="场景（逗号分隔）：turn_start,planning,end_turn,boss_high_def,low_hp,rescue,recruit,objective,promotion,item_use,heal,move,time_magic")
    ap.add_argument("--tag", help="标签，逗号分隔")
    ap.add_argument("--chapter", help="章节 id，如 ch14")
    ap.add_argument("--action", help="行动类型：attack, attack_boss, end_turn, rescue, drop, recruit, talk, heal, item, wait, move, seize, visit, promote, time_magic")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--json", action="store_true", help="输出 JSON（供其他工具读取）")
    ap.add_argument("--list-scenes", action="store_true", help="列出全部场景映射")
    ap.add_argument("--log", action="store_true", help="记录一次实际使用/结果（需要 --chapter --scene）")
    ap.add_argument("--returned", help="日志：检索返回的 ID，逗号分隔（默认用本次结果）")
    ap.add_argument("--applicable", default="", help="日志：AI 判断适用的 ID，逗号分隔")
    ap.add_argument("--adopted", default=None, help="日志：adopted/partially_adopted/rejected/not_applicable/unknown（默认：有 --adopted-ids 时 adopted，否则 unknown；也兼容直接传 EXP-ID 列表）")
    ap.add_argument("--adopted-ids", default="", help="日志：实际采用的经验 ID，逗号分隔；必须是 applicable 的子集")
    ap.add_argument("--outcome", default="unknown", help="日志：success/partial/failure/unknown/not_applicable")
    ap.add_argument("--result", default="", help="日志：实际结果简述")
    ap.add_argument("--error-category", default="none", help="日志：错误归因（默认 none）")
    ap.add_argument("--error-note", default="", help="日志：错误归因说明")
    ap.add_argument("--notes", default="", help="日志：备注")
    ap.add_argument("--turn", type=int, default=None, help="日志：回合")
    ap.add_argument("--timeline", default=None, help="日志：时间线 ID（默认：若记录当前章节则自动取 current_state.recovery_timeline_id）")
    ap.add_argument("--event", default=None, help="日志：关联/触发事件 ID（可选；必须属于本章，若指定 timeline 则必须属于该时间线）")
    ap.add_argument("--save-id", default=None, help="日志：关联存档 ID（可选；默认记录当前章节时自动取当前恢复点）")
    ap.add_argument("--recovery-point", default=None, help="日志：关联恢复点路径（可选；必须在 saves_index 中，且与 save-id 一致）")
    ap.add_argument("--no-write", action="store_true", help="强制只读（与 --log 一起会报错）")
    args = ap.parse_args(argv)
    tags = split_csv(args.tag)
    if args.list_scenes:
        scenes = load("experience_scenes.json")["scenes"]
        for k, v in scenes.items():
            print(f"{k:14} {v['label_zh']}：{', '.join(v['exp_ids'])}")
        return 0
    results, scenes, _ = retrieve(args.scene, tags, args.chapter, args.action, args.limit)
    returned = [r["id"] for r in results]
    if args.json:
        print(json.dumps({"query": {"scene": args.scene, "tags": tags, "chapter": args.chapter, "action": args.action}, "returned": [{"id": r["id"], "score": r["score"], "reasons": r["reasons"]} for r in results]}, ensure_ascii=False, indent=2))
    else:
        print_results(results, args.scene, args.chapter, tags, args.action)
    if args.log:
        if args.no_write:
            print("--no-write 与 --log 不可同时使用", file=sys.stderr); return 2
        return log_usage(args, returned)
    if not args.json:
        print("\n提示：检索不等于采用。记录实际是否适用/采用/结果时加 --log；错误归因可选 knowledge_gap / retrieval_failure / judgment_error / observation_error / execution_error / uncontrollable_random。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
