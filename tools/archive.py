#!/usr/bin/env python3
"""FE7-AI-Adventure archive data tools.

Commands:
  collect-screens  Normalize screenshots/highlights/*/highlights.json -> data/screenshots.json
  index-saves      Hash & classify saves/states + saves/gba -> data/saves_index.json
  validate         Validate the structured archive and generated website
  status           Print a compact summary of data/current_state.json

This module only reads game artifacts. It never sends input to mGBA and never
modifies saves, ROMs or emulator state.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TZ = timezone(timedelta(hours=8))
SCHEMA_VERSION = "2.0.0"


def now_iso() -> str:
    return datetime.now(TZ).replace(microsecond=0).isoformat()


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def dump(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tracked_files() -> set[str]:
    try:
        out = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True, encoding="utf-8")
        return set(out.splitlines())
    except Exception:
        return set()


# --------------------------------------------------------------------------
# screenshots
# --------------------------------------------------------------------------

DIR_TO_CHAPTER = {
    "prologue": "prologue", "chapter1": "ch01", "chapter2": "ch02", "chapter3": "ch03",
    "chapter4": "ch04", "chapter5": "ch05", "chapter6": "ch06", "chapter7": "ch07",
    "chapter8": "ch08", "chapter8_retry": "ch08", "chapter9_retry": "ch09",
    "chapter10_retry": "ch10", "chapter11": "ch11", "chapter12": "ch12", "chapter13": "ch13",
}


def _infer_shot_category(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ["clear_save", "save_screen", "clear_save_screen", "通关存档", "存档画面", "终章", "chapter 10", "chapter 12 通关", "chapter 13 通关"]):
        return "通关"
    if any(k in t for k in ["level up", "level-up", "升级", "lv.", "lv ", "升到", "升至"]):
        return "升级"
    if any(k in t for k in ["rescue", "救援", "背起", "背着", "背他", "drop", "放下"]):
        return "救援"
    if any(k in t for k in ["talk", "说得", "加入", "recruit"]):
        return "角色加入"
    if any(k in t for k in ["boss", "boies", "zagan", "lundgren", "yogi", "heintz", "migal", "bool", "batta", "zugu", "glass", "grozny", "博伊斯", "扎甘", "伦德格伦", "海因茨", "米加尔", "巴格"]):
        return "Boss击破"
    if any(k in t for k in ["1 hp", "1hp", "hp1", "濒死", "残血", "hp4", "hp7", "hp→1", "hp 1"]):
        return "濒死"
    if any(k in t for k in ["forecast", "预测", "伤害", "mt", "hit"]):
        return "战斗预测"
    return "剧情/战场"


def _shot_characters(text: str, chars: list[dict]) -> list[str]:
    ids = []
    for c in chars:
        names = [c.get("name_zh", ""), c.get("name_en", "")] + c.get("aliases", [])
        for n in names:
            if n and n.lower() in text.lower():
                ids.append(c["id"])
                break
    # common short names not always present in text
    alias = {"琳": "lyn", "艾利乌德": "eliwood", "马库斯": "marcus", "罗文": "lowen", "蕾贝卡": "rebecca",
             "巴特尔": "bartre", "赫克托尔": "hector", "奥森": "oswin", "塞拉": "serra", "疾": "guy",
             "多尔克斯": "dorcas", "马修": "matthew", "拉斯": "rath", "威尔": "wil", "艾尔克": "erk"}
    for k, v in alias.items():
        if k in text and v not in ids:
            ids.append(v)
    return ids


def collect_screens() -> dict:
    chars = load("characters.json")["characters"]
    sets = []
    for d in sorted((ROOT / "screenshots" / "highlights").iterdir()):
        if not d.is_dir() or d.name not in DIR_TO_CHAPTER:
            continue
        jp = d / "highlights.json"
        if not jp.exists():
            continue
        raw = json.loads(jp.read_text(encoding="utf-8"))
        entries = raw.get("images") or raw.get("items") or []
        cid = DIR_TO_CHAPTER[d.name]
        timeline = "ch08-old" if d.name == "chapter8" else ("ch08-final" if d.name == "chapter8_retry" else "main")
        for idx, it in enumerate(entries, 1):
            fname = it.get("file")
            if not fname:
                continue
            text = " ".join(str(it.get(k, "")) for k in ("caption", "event", "why", "characters", "turn"))
            cat = _infer_shot_category(fname + " " + text)
            if raw.get("images"):
                caption = it.get("caption", "")
                why = ""
                dchars = _shot_characters(caption, chars)
                turn = it.get("turn")
            else:
                cap_parts = [it.get("event", "")]
                if it.get("why"):
                    cap_parts.append(it["why"])
                caption = " ".join(x for x in cap_parts if x)
                why = it.get("why", "")
                raw_names = list(dict.fromkeys(list(it.get("characters", [])) + _shot_characters(caption, chars)))
                dchars = list(raw_names)
                # convert English character names (old items) to stable ids when possible
                name2id = {}
                for c in chars:
                    name2id[c.get("name_en")] = c["id"]; name2id[c.get("name_zh")] = c["id"]
                dchars = [name2id.get(x, x) for x in dchars]
                dchars = [x for x in dict.fromkeys(dchars) if x in name2id.values()]
                reported = raw_names
                turn = None
            if raw.get("images"):
                reported = list(dict.fromkeys(_shot_characters(caption, chars)))
            sets.append({
                "id": f"shot-{d.name}-{idx:02d}",
                "chapter_id": cid,
                "highlight_set": d.name,
                "timeline_id": timeline,
                "file": f"screenshots/highlights/{d.name}/{fname}",
                "caption_zh": caption,
                "why_zh": why,
                "turn": turn,
                "category": cat,
                "character_ids": dchars,
                "reported_names": reported,
                "source": "real mGBA screenshot",
                "schema_source": "images" if raw.get("images") else "items",
            })
    obj = {"schema_version": SCHEMA_VERSION, "generated_at": now_iso(), "count": len(sets),
           "source_note": "Generated by tools/archive.py collect-screens from original highlights.json; original files untouched.",
           "images": sets}
    dump(DATA / "screenshots.json", obj)
    return obj


# --------------------------------------------------------------------------
# saves index
# --------------------------------------------------------------------------

def _guess_chapter(name: str):
    m = re.match(r"ch(\d+)", name, re.I)
    if m:
        n = int(m.group(1)); return "prologue" if n == 0 else f"ch{n:02d}"
    if name.lower().startswith("prologue"):
        return "prologue"
    m = re.search(r"FE7_ch(\d+)_", name, re.I)
    if m:
        n = int(m.group(1)); return f"ch{n:02d}"
    return None


def _guess_turn(name: str):
    m = re.search(r"(?:_t|turn)(\d+)", name, re.I)
    if m:
        return int(m.group(1))
    m = re.search(r"ch14_(\d+)_", name)
    return None


def index_saves() -> dict:
    tracked = tracked_files()
    cur = load("current_state.json")
    recovery = cur.get("recovery_point")
    entries = []
    for folder in ("saves/states", "saves/gba"):
        for p in sorted((ROOT / folder).glob("*.sav")):
            rel = p.relative_to(ROOT).as_posix()
            name = p.name
            cid = _guess_chapter(name)
            turn = _guess_turn(name)
            lower = name.lower()
            if rel == recovery:
                purpose = "current_recovery"; status = "current"
            elif "prep" in lower or "preparation" in lower:
                purpose = "preparation"; status = "historical"
            elif "clear" in lower or "ch13_71_post_seize" in lower or "ch13_70_t50" in lower:
                purpose = "chapter_clear_or_end"; status = "historical"
            elif "boss" in lower or "seize" in lower:
                purpose = "key_event"; status = "historical"
            elif "start" in lower:
                purpose = "turn_start"; status = "historical"
            else:
                purpose = "checkpoint"; status = "historical"
            if name.startswith("ch8_"):
                timeline = "ch08-old"; status = "superseded"
            elif name.startswith("ch8r_"):
                timeline = "ch08-final"
            else:
                timeline = "main" if folder == "saves/states" else "in_game"
            entries.append({
                "id": "save-" + hashlib.sha1(rel.encode()).hexdigest()[:12],
                "path": rel, "kind": "state" if folder.endswith("states") else "gba_save",
                "sha256": sha256_file(p), "bytes": p.stat().st_size,
                "chapter_id": cid, "turn": turn, "timeline_id": timeline,
                "purpose": purpose, "status": status, "tracked": rel in tracked,
                "observed_mtime": datetime.fromtimestamp(p.stat().st_mtime, TZ).isoformat(),
            })
    # dedupe groups
    by = defaultdict(list)
    for e in entries:
        by[e["sha256"]].append(e["id"])
    groups = [{"sha256": h, "count": len(v), "ids": v[:20], "additional": max(0, len(v) - 20)}
              for h, v in by.items() if len(v) > 1]
    wasted = sum((len(v) - 1) * next(e["bytes"] for e in entries if e["id"] == v[0]) for v in by.values() if len(v) > 1)
    backups = ROOT / "saves" / "backups"
    backup_files = list(backups.rglob("*")) if backups.exists() else []
    backup_files = [p for p in backup_files if p.is_file()]
    obj = {
        "schema_version": SCHEMA_VERSION, "generated_at": now_iso(),
        "current_recovery": recovery,
        "summary": {
            "total_files": len(entries), "total_bytes": sum(e["bytes"] for e in entries),
            "tracked_files": sum(1 for e in entries if e["tracked"]),
            "tracked_bytes": sum(e["bytes"] for e in entries if e["tracked"]),
            "unique_sha256": len(by), "duplicate_groups": len(groups),
            "duplicate_wasted_bytes": wasted,
            "by_chapter": dict(Counter(e["chapter_id"] or "unknown" for e in entries)),
            "local_backups_untracked": {"files": len(backup_files), "bytes": sum(p.stat().st_size for p in backup_files),
                                         "note_zh": "saves/backups 仅保存在本机，未纳入 Git；此处仅统计，未读取内容/未删除。"},
        },
        "duplicate_groups": sorted(groups, key=lambda g: -g["count"]),
        "entries": entries,
        "notes_zh": ["未删除或移动任何存档。", "章节/回合/用途/时间线由文件名与已知状态推断；无法确定时用 null，不猜测。", "current_recovery 来自 data/current_state.json；恢复时优先加载它。", "saves/gba/FE7.sav 是游戏内存档，不等于当前进行中的状态。"],
    }
    dump(DATA / "saves_index.json", obj)
    return obj


# --------------------------------------------------------------------------
# validation
# --------------------------------------------------------------------------

def validate() -> tuple[bool, list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []
    checks = 0
    def req(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    chs = load("chapters.json")
    ids = [c["id"] for c in chs]
    req(len(ids) == len(set(ids)), "chapter IDs not unique")
    req([c["order"] for c in chs] == list(range(len(chs))), "chapter order must be 0..N-1")
    req(len(chs) >= 15 and chs[-1]["id"] == "ch14" and chs[-1]["status"] == "in_progress", "expected ch14 in_progress as latest chapter")
    chapter_by = {c["id"]: c for c in chs}
    for c in chs:
        for key in ("report_html", "report_md", "highlights"):
            if c.get(key):
                req((ROOT / c[key]).exists(), f"missing chapter file {c['id']}: {c[key]}")
        for drop in ("deliverables",):
            pass
        if c["status"] == "cleared":
            req(c["report_html"] is not None, f"cleared chapter {c['id']} needs report_html")

    tm = load("time_magic.json")
    req(tm["schema_version"] == SCHEMA_VERSION, "time_magic schema version")
    formal = [e for e in tm["formal_events"] if e["counted_formal"]]
    req(len(formal) == len(tm["formal_events"]), "all formal_events must be counted_formal")
    req(len(formal) == tm["formal_total"] == 10, "formal time magic total must be 10")
    for s in tm["chapters_summary"]:
        evs = [e for e in formal if e["chapter_id"] == s["chapter_id"]]
        req(len(evs) == s["used"], f"formal count mismatch {s['chapter_id']}: {len(evs)} != {s['used']}")
        ch = chapter_by[s["chapter_id"]]
        if ch.get("formal_time_magic_used") is not None:
            req(ch["formal_time_magic_used"] == s["used"], f"chapter formal count mismatch {s['chapter_id']}")
        req(0 <= s["used"] <= 5 and s["remaining"] == 5 - s["used"], f"formal limit invalid {s['chapter_id']}")
    # unknown must stay null, not zero
    for c in chs:
        if c["order"] <= 7:
            req(c.get("formal_time_magic_used") is None, f"early chapter {c['id']} formal count must stay null (unknown), not 0")
    req(sum(1 for c in chs if c["status"] == "cleared") == 14, "expected 14 cleared entries incl prologue")

    cur = load("current_state.json")
    req(cur.get("is_live") is False and cur.get("mode") == "paused", "current_state must be truthful paused/not-live")
    req(cur.get("chapter_id") in chapter_by, "current_state chapter exists")
    req(cur.get("recovery_point") and (ROOT / cur["recovery_point"]).exists(), "current recovery point missing")
    req((ROOT / cur["recovery_point"]).stat().st_size > 0, "current recovery point empty")
    req(len(cur.get("party", [])) == 11, "current party must list 11 active units")
    chars = load("characters.json")["characters"]
    cids = [c["id"] for c in chars]
    req(len(cids) == len(set(cids)), "character IDs not unique")
    for p in cur["party"]:
        req(p["character_id"] in cids, f"party character missing: {p['character_id']}")
        req(0 < p["hp"] <= p["max_hp"], f"invalid HP for {p['character_id']}")
    req(cur.get("enemies_remaining") == 16, "ch14 enemies remaining expected 16")

    # events
    evp = DATA / "events.jsonl"
    evs = [json.loads(l) for l in evp.read_text(encoding="utf-8").splitlines() if l.strip()]
    eids = [e["id"] for e in evs]
    req(len(eids) == len(set(eids)), "event IDs not unique")
    for e in evs:
        req(e["chapter_id"] in chapter_by, f"event bad chapter: {e['id']}")
        for k in ("id", "chapter_id", "turn", "phase", "timeline_id", "type", "title_zh", "summary_zh", "source", "confidence"):
            req(k in e, f"event {e.get('id')} missing {k}")
        for evd in (e.get("evidence") or {}).values():
            if isinstance(evd, str) and (evd.startswith("reports/") or evd.startswith("screenshots/") or evd.startswith("saves/")):
                req((ROOT / evd).exists(), f"event {e['id']} evidence missing: {evd}")
        if e["actor_ids"]:
            for a in e["actor_ids"]:
                req(a in cids or a == "Lahus soldier" or a in ("Bandit", "Natalie"), f"event {e['id']} unknown actor {a}")

    # experiences
    ex = load("experiences.json")["experiences"]
    exids = [x["id"] for x in ex]
    req(len(exids) == len(set(exids)), "experience IDs not unique")
    for x in ex:
        for cid in x["source_chapter_ids"]:
            req(cid in chapter_by, f"experience {x['id']} bad chapter {cid}")
        req(x["confidence"] in ("high", "medium", "low"), f"experience {x['id']} confidence")
        for app in x.get("applications", []):
            req(app["chapter_id"] in chapter_by, f"experience {x['id']} app bad chapter")
        for v in x.get("violations", []):
            req(v["chapter_id"] in chapter_by, f"experience {x['id']} violation bad chapter")

    # screenshots
    shots = load("screenshots.json")["images"]
    sids = [s["id"] for s in shots]
    req(len(sids) == len(set(sids)), "screenshot IDs not unique")
    req(len(shots) >= 90, "expected >=90 normalized highlight screenshots")
    for s in shots:
        req((ROOT / s["file"]).exists(), f"missing screenshot {s['file']}")
        req(s["chapter_id"] in chapter_by, f"screenshot bad chapter {s['id']}")
        for c in s.get("character_ids", []):
            req(c in cids, f"screenshot {s['id']} bad character {c}")

    # saves index
    si = load("saves_index.json")
    req(si["current_recovery"] == cur["recovery_point"], "saves_index current_recovery mismatch")
    req(len(si["entries"]) >= 900, "expected >=900 save entries")
    req(len(si["duplicate_groups"]) >= 1, "expected duplicate groups recorded")
    for e in si["entries"]:
        req(len(e["sha256"]) == 64, f"bad sha in {e['id']}")
        req((ROOT / e["path"]).exists(), f"save missing {e['path']}")
        req(e["chapter_id"] is None or e["chapter_id"] in chapter_by, f"save bad chapter {e['path']}: {e['chapter_id']}")

    # metrics
    m = load("metrics.json")
    req(m["game_progress"]["formal_time_magic_total"] == 10, "metrics formal total")
    req(m["game_progress"]["ordinary_undo_count"] is None, "ordinary undo count unknown must be null")
    req(m["game_progress"]["final_permanent_losses"] == 1, "metrics permanent losses")
    req(m["game_progress"]["chapters_cleared"] == 14, "metrics cleared count")

    # audit / lore
    a = load("audit_findings.json")["findings"]
    req(len({x["id"] for x in a}) == len(a), "audit IDs not unique")
    L = load("lore.json")
    req(len({x["id"] for x in L["places"]}) == len(L["places"]), "lore place IDs duplicated")
    req(len({x["id"] for x in L["terms"]}) == len(L["terms"]), "lore term IDs duplicated")

    # generated pages & links
    pages = ["index.html", "campaign.html", "characters.html", "chronicle.html", "time-magic.html",
             "experiences.html", "lab.html", "gallery.html", "saves.html", "lore.html", "reports/index.html"]
    for pn in pages:
        p = ROOT / pn
        req(p.exists() and p.stat().st_size > 500, f"missing generated page {pn}")
        if p.exists():
            t = p.read_text(encoding="utf-8")
            for href in re.findall(r'(?:href|src)="([^"#]+)"', t):
                if href.startswith(("http://", "https://", "mailto:", "data:", "javascript:")):
                    continue
                target = (p.parent / href).resolve()
                try:
                    target.relative_to(ROOT.resolve())
                except ValueError:
                    continue
                req(target.exists(), f"broken link in {pn}: {href}")
    idx = (ROOT / "index.html").read_text(encoding="utf-8")
    req("reports/chapter" in idx or "reports/prologue" in idx, "homepage should link reports")
    req(not re.search(r'href="reports/[^"]+\.md"', idx), "homepage must not link raw markdown reports")
    req("paused" in idx.lower() or "暂停" in idx, "homepage should show paused state truthfully")
    req("generated" in idx.lower() or "档案" in idx, "homepage generated marker")
    req((ROOT / "archive/handcrafted_index_through_ch13.html").exists(), "legacy handcrafted homepage missing")

    # privacy: no account path in tracked text files
    for rel in ("README.md", "memory/session_resume.md", "memory/efficiency_report.md", "tools/session_metrics.py"):
        if (ROOT / rel).exists():
            t = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
            req("C:\\Users\\78637" not in t, f"account path remains in {rel}")

    # legacy docs preserved and marked
    for rel in ("memory/session_resume.md", "memory/characters.md", "memory/game_progress.md"):
        t = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
        req(("历史" in t and ("data/current_state.json" in t or "data/characters.json" in t or "data/" in t)), f"legacy doc not marked: {rel}")

    summary = {"errors": errors, "warnings": warnings, "checks": checks,
               "chapters": len(chs), "events": len(evs), "experiences": len(ex), "screenshots": len(shots),
               "saves": len(si["entries"]), "save_duplicate_groups": len(si["duplicate_groups"]),
               "pages": len(pages)}
    return (len(errors) == 0), errors, summary


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("collect-screens")
    sub.add_parser("index-saves")
    sub.add_parser("validate")
    sub.add_parser("status")
    args = ap.parse_args(argv)
    if args.cmd == "collect-screens":
        o = collect_screens(); print(f"wrote data/screenshots.json: {o['count']} images")
    elif args.cmd == "index-saves":
        o = index_saves(); s = o["summary"]
        print(f"wrote data/saves_index.json: {s['total_files']} files, {s['unique_sha256']} unique, {s['duplicate_groups']} duplicate groups, wasted {s['duplicate_wasted_bytes']/1048576:.1f} MB")
    elif args.cmd == "validate":
        ok, errors, summary = validate()
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        if not ok:
            print("VALIDATION FAILED:")
            for e in errors:
                print(" -", e)
            return 1
        print("ARCHIVE VALIDATION PASSED")
        return 0
    elif args.cmd == "status":
        c = load("current_state.json")
        print(f"{c['status_label']} | {c['chapter_title_zh']} | Turn {c['turn']} | {c['phase']}")
        print(f"recovery: {c['recovery_point']}")
        print("party:", ", ".join(f"{p['name_zh']}({p['pos'][0]},{p['pos'][1]}) HP{p['hp']}/{p['max_hp']}" for p in c["party"]))
        print("enemies remaining:", c.get("enemies_remaining"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
