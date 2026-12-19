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


def log_usage(args, returned_ids):
    scenes_doc = load("experience_scenes.json")
    errs = set(scenes_doc["error_categories"])
    if args.error_category not in errs:
        print(f"error-category 必须是：{', '.join(sorted(errs))}", file=sys.stderr)
        return 2
    if args.outcome not in scenes_doc["outcome_values"]:
        print(f"outcome 必须是：{', '.join(scenes_doc['outcome_values'])}", file=sys.stderr)
        return 2
    if not args.chapter or not args.scene:
        print("--log 需要 --chapter 与 --scene，便于把使用记录关联到章节/事件。", file=sys.stderr)
        return 2
    usage = [json.loads(l) for l in (DATA / "experience_usage.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()] if (DATA / "experience_usage.jsonl").exists() else []
    all_ids = {x["id"] for x in load("experiences.json")["experiences"]}
    for label, ids in (("returned", split_csv(args.returned) or returned_ids), ("applicable", split_csv(args.applicable)), ("adopted", split_csv(args.adopted))):
        bad = [i for i in ids if i not in all_ids]
        if bad:
            print(f"{label} 中存在未知经验 ID：{bad}", file=sys.stderr)
            return 2
    all_ids_set = {x["id"] for x in load("experiences.json")["experiences"]}
    # --adopted is normally a status enum; for convenience, if a comma list of
    # EXP ids is passed we treat it as adopted-ids (status=adopted).
    adopted_status = args.adopted
    adopted_ids = split_csv(getattr(args, "adopted_ids", ""))
    if adopted_status not in scenes_doc["adopted_values"]:
        candidate = split_csv(adopted_status)
        if candidate and all(i in all_ids_set for i in candidate):
            adopted_ids = candidate
            adopted_status = "adopted"
        else:
            print(f"adopted 必须是：{', '.join(scenes_doc['adopted_values'])}（或用 --adopted-ids 传经验 ID）", file=sys.stderr)
            return 2
    now = datetime.now(TZ).replace(microsecond=0)
    rec = {
        "id": "use-" + now.strftime("%Y%m%d-%H%M%S") + f"-{len(usage)+1:03d}",
        "timestamp": now.isoformat(),
        "chapter_id": args.chapter,
        "turn": args.turn,
        "scene": args.scene,
        "action": args.action,
        "query_tags": split_csv(args.tag),
        "returned_ids": split_csv(args.returned) or returned_ids,
        "applicable_ids": split_csv(args.applicable),
        "adopted_ids": adopted_ids,
        "adopted": adopted_status,
        "outcome": args.outcome,
        "result_zh": args.result or "",
        "error_category": args.error_category,
        "error_note_zh": args.error_note or "",
        "notes_zh": args.notes or "",
        "decision_maker": "AI Mark",
        "tool_role": "retrieval_and_logging_only",
    }
    usage.append(rec)
    (DATA / "experience_usage.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in usage) + "\n", encoding="utf-8")
    print(f"已记录 {rec['id']} → data/experience_usage.jsonl（工具不替 AI 做决定）")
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
    ap.add_argument("--adopted", default="unknown", help="日志：adopted/partially_adopted/rejected/not_applicable/unknown")
    ap.add_argument("--adopted-ids", default="", help="日志：实际采用的经验 ID，逗号分隔（可配合 --adopted adopted）")
    ap.add_argument("--outcome", default="unknown", help="日志：success/partial/failure/unknown/not_applicable")
    ap.add_argument("--result", default="", help="日志：实际结果简述")
    ap.add_argument("--error-category", default="none", help="日志：错误归因（默认 none）")
    ap.add_argument("--error-note", default="", help="日志：错误归因说明")
    ap.add_argument("--notes", default="", help="日志：备注")
    ap.add_argument("--turn", type=int, default=None, help="日志：回合")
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
