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
SCHEMA_VERSION = "2.1.0"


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

def _norm_chapter_number(value) -> str:
    """Normalize an actual chapter number such as '07', '7x', '13x' for matching."""
    s = str(value if value is not None else "").strip().lower()
    m = re.match(r"^0*(\d+)([a-z]*)$", s)
    return (m.group(1) + m.group(2)) if m else s


def build_dir_chapter_map(chapters: list[dict], highlight_root: Path) -> dict[str, str]:
    """Map highlight directory -> chapter id from data first, then filename heuristics.

    No chapter number is hardcoded: new chapters automatically map by their
    `highlights` field or by `chapter<N>` / `ch<N>` directory names.
    """
    mapping: dict[str, str] = {}
    number_to_id = {_norm_chapter_number(c.get("number", c.get("order"))): c["id"] for c in chapters}
    for c in chapters:
        hp = c.get("highlights")
        if hp:
            mapping[Path(hp).parent.name] = c["id"]
    for d in highlight_root.iterdir() if highlight_root.exists() else []:
        if not d.is_dir() or d.name in mapping:
            continue
        name = re.sub(r"(_retry|_old|_abandoned|_failed)$", "", d.name, flags=re.I)
        m = re.search(r"(?:chapter|ch)[_-]?(\d+[a-z]?)", name, re.I)
        if m:
            candidate = number_to_id.get(_norm_chapter_number(m.group(1)))
            if not candidate:
                digits = re.match(r"\d+", m.group(1))
                candidate = f"ch{int(digits.group(0)):02d}" if digits else None
            if candidate:
                mapping[d.name] = candidate
                continue
        if name.lower() in ("prologue", "ch00", "chapter0"):
            mapping[d.name] = number_to_id.get("0", "prologue")
            continue
        mapping[d.name] = f"extra:{d.name}"
    mapping.setdefault("prologue", "prologue")
    return mapping


def _infer_shot_category(text: str, boss_names: tuple[str, ...] = ()) -> str:
    t = text.lower()
    if any(k in t for k in ["clear_save", "save_screen", "clear_save_screen", "通关存档", "存档画面", "终章", "通关", "victory", "chapter clear"]):
        return "通关"
    if any(k in t for k in ["level up", "level-up", "升级", "lv.", "lv ", "升到", "升至"]):
        return "升级"
    if any(k in t for k in ["rescue", "救援", "背起", "背着", "背他", "drop", "放下"]):
        return "救援"
    if any(k in t for k in ["talk", "说得", "加入", "recruit"]):
        return "角色加入"
    names = [x.lower() for x in boss_names if x]
    if any(k in t for k in ["boss", "头目", "ボス", "boss击破", "boss 击破"] + names):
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
    return ids


def collect_screens() -> dict:
    chars = load("characters.json")["characters"]
    chapters = load("chapters.json")
    timeline_doc = load("timelines.json")
    dir_map = build_dir_chapter_map(chapters, ROOT / "screenshots" / "highlights")
    chapter_ids = {c["id"] for c in chapters}
    dir_timeline: dict[str, str] = {}
    for t in timeline_doc.get("timelines", []):
        for hd in t.get("highlight_dirs", []):
            dir_timeline[hd] = t["id"]
    boss_names = tuple(n for c in chars if c.get("role") == "boss" for n in (c.get("name_zh"), c.get("name_en")))
    sets = []
    for d in sorted((ROOT / "screenshots" / "highlights").iterdir()):
        if not d.is_dir() or d.name not in dir_map:
            continue
        jp = d / "highlights.json"
        if not jp.exists():
            continue
        raw = json.loads(jp.read_text(encoding="utf-8"))
        entries = raw.get("images") or raw.get("items") or []
        cid = dir_map[d.name]
        if cid not in chapter_ids:
            continue
        timeline = dir_timeline.get(d.name, "main")
        for idx, it in enumerate(entries, 1):
            fname = it.get("file")
            if not fname:
                continue
            text = " ".join(str(it.get(k, "")) for k in ("caption", "event", "why", "characters", "turn"))
            cat = _infer_shot_category(fname + " " + text, boss_names)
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

def _guess_chapter(name: str, number_to_id: dict[str, str] | None = None):
    """Infer chapter_id from a save filename using the actual chapter-number map.

    ID and actual number are separate: e.g. gaiden13x may have id 'gaiden13x'
    and number '13x'; ch16 has id 'ch16' / number '16'. The filename 'ch13x_...'
    is looked up by number, not transformed into a hardcoded 'chNN' id.
    """
    number_to_id = number_to_id or {}
    low = name.lower()
    if low.startswith("prologue"):
        return "prologue"
    m = re.search(r"(?:^|_)ch[_-]?(\d+[a-z]?)(?=[_\-.])", low)
    if not m:
        m = re.search(r"(?:^|_)ch[_-]?(\d+[a-z]?)", low)
    if not m:
        return None
    num = _norm_chapter_number(m.group(1))
    if num in number_to_id:
        return number_to_id[num]
    digits = re.match(r"\d+", num)
    if not digits:
        return None
    suffix = num[len(digits.group(0)):]
    if suffix in ("x", "xx", "side"):
        # A side-chapter-looking save without a registered side chapter must
        # not silently be attributed to the base chapter number.
        return None
    # 'ch8r_...' (historical retry) and similar letters fall back to the digit map.
    return number_to_id.get(digits.group(0))


def _guess_turn(name: str):
    m = re.search(r"(?:_t|turn)(\d+)", name, re.I)
    if m:
        return int(m.group(1))
    return None


def index_saves() -> dict:
    tracked = tracked_files()
    cur = load("current_state.json")
    recovery = cur.get("recovery_point")
    chapters = load("chapters.json")
    number_to_id = {_norm_chapter_number(c.get("number", c.get("order"))): c["id"] for c in chapters}
    timeline_doc = load("timelines.json") if (DATA / "timelines.json").exists() else {"timelines": []}
    prefix_rules = []
    for t in timeline_doc.get("timelines", []):
        for pref in t.get("save_prefixes", []) or []:
            prefix_rules.append((pref, t["id"], t.get("status")))
    prefix_rules.sort(key=lambda x: -len(x[0]))
    entries = []
    for folder in ("saves/states", "saves/gba"):
        for p in sorted((ROOT / folder).glob("*.sav")):
            rel = p.relative_to(ROOT).as_posix()
            name = p.name
            cid = _guess_chapter(name, number_to_id)
            turn = _guess_turn(name)
            lower = name.lower()
            if rel == recovery:
                purpose = "current_recovery"; status = "current"
                # The recovery save belongs to the chapter being played now.
                # Its filename may still carry the previous chapter number
                # (e.g. ch20_054_cleared.sav = Ch.20 end / Ch.21 opening).
                if cur.get("chapter_id"):
                    cid = cur["chapter_id"]
            elif "prep" in lower or "preparation" in lower:
                purpose = "preparation"; status = "historical"
            elif any(k in lower for k in ("clear", "post_seize", "at_gate", "seize_ready", "boss_down", "boss_defeated", "victory", "ending")):
                purpose = "chapter_clear_or_end"; status = "historical"
            elif "boss" in lower or "seize" in lower:
                purpose = "key_event"; status = "historical"
            elif "start" in lower:
                purpose = "turn_start"; status = "historical"
            else:
                purpose = "checkpoint"; status = "historical"
            timeline = "main" if folder == "saves/states" else "in_game"
            for pref, tid, tstatus in prefix_rules:
                if name.startswith(pref):
                    timeline = tid
                    if tstatus in ("abandoned", "superseded"):
                        status = "superseded"
                    break
            if rel == recovery and cur.get("recovery_timeline_id"):
                timeline = cur["recovery_timeline_id"]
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

ALLOWED_MODES = {"paused", "active", "playing", "in_progress", "cleared", "unknown"}
ALLOWED_CHAPTER_STATUS = {"cleared", "in_progress", "planned", "unknown", "missed", "unavailable"}
ALLOWED_EVENT_TYPES = {
    "time_magic_reload", "boss_breakthrough", "boss_defeated", "boss_damage", "boss_counter_kill",
    "objective_complete", "side_chapter_missed", "permanent_death", "recruit", "level_up",
    "forecast_scouted", "rescue_drop", "item_use", "rescue_save", "chapter_start", "pause",
    "enemy_defeated", "enemy_defeated_by_counter", "feedback", "level_up", "promotion", "item_get",
    "visit_village", "reward", "note",
}
ALLOWED_TIMELINE_STATUS = {"active", "final", "historical", "abandoned", "superseded", "failed"}


def _evidence_paths_exist(ev: dict, errors: list[str], checks_holder: list[int], eid: str):
    for v in (ev.get("evidence") or {}).values():
        if isinstance(v, str) and (v.startswith("reports/") or v.startswith("screenshots/") or v.startswith("saves/")):
            checks_holder[0] += 1
            if not (ROOT / v).exists():
                errors.append(f"event {eid} evidence missing: {v}")


def sync_metrics() -> dict:
    """Regenerate derived chapter/game metrics from chapters + time_magic.

    AI efficiency snapshot is historical and preserved. This avoids hand-editing
    duplicated counts after adding/clearing a chapter.
    """
    chs = load("chapters.json"); tm = load("time_magic.json")
    m = load("metrics.json")
    gp = dict(m.get("game_progress", {}))
    gp.update({
        "chapters_cleared": sum(1 for c in chs if c.get("status") == "cleared"),
        "chapters_in_progress": sum(1 for c in chs if c.get("status") == "in_progress"),
        "final_permanent_losses": len(tm.get("permanent_losses", [])),
        "formal_time_magic_total": tm.get("formal_total"),
        "ordinary_undo_count": tm.get("ordinary_undo", {}).get("count"),
    })
    m["game_progress"] = gp
    m["chapters"] = [{"chapter_id": c["id"], "status": c["status"], "turns": c.get("turns"), "play_time": c.get("play_time"),
                       "survivors": c.get("survivors"), "party_total": c.get("party_total"),
                       "permanent_deaths": len(c.get("permanent_losses", [])),
                       "formal_time_magic_used": c.get("formal_time_magic_used")} for c in chs]
    m["schema_version"] = SCHEMA_VERSION
    m["updated_at"] = now_iso()
    dump(DATA / "metrics.json", m)
    return m


def validate_data() -> tuple[bool, list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []
    checks = 0

    def req(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    # ---- chapters ----
    chs = load("chapters.json")
    req(isinstance(chs, list) and len(chs) >= 1, "chapters.json must contain at least one chapter")
    ids = [c.get("id") for c in chs]
    req(len(ids) == len(set(ids)), "chapter IDs not unique")
    numbers = [_norm_chapter_number(c.get("number")) for c in chs]
    req(all(c.get("number") not in (None, "") for c in chs), "every chapter needs an actual number field (e.g. '7', '13x')")
    req(len(numbers) == len(set(numbers)), "chapter actual numbers not unique")
    req([c.get("order") for c in chs] == list(range(len(chs))), "chapter order must be contiguous 0..N-1")
    chapter_by = {c["id"]: c for c in chs}
    for c in chs:
        for key in ("id", "number", "order", "story", "title_zh", "title_en", "status", "objective_zh"):
            req(key in c, f"chapter {c.get('id')} missing key {key}")
        req(c.get("status") in ALLOWED_CHAPTER_STATUS, f"chapter {c.get('id')} invalid status {c.get('status')}")
        # A cleared chapter's formal report is the auto-generated unified dossier
        # (chapters/<id>.html). report_html is OPTIONAL legacy/extra narrative and
        # must not be forced for future chapters.
        for key in ("report_html", "report_md", "highlights"):
            if c.get(key):
                req((ROOT / c[key]).exists(), f"missing chapter file {c['id']}: {c[key]}")
        if c.get("report_html"):
            req((ROOT / c["report_html"]).stat().st_size > 0, f"empty legacy report {c['report_html']}")
    # latest chapter may be cleared or in progress; no fixed chapter number/status requirement
    req(len(chs) >= 1, "no chapters")

    # ---- current state ----
    cur = load("current_state.json")
    req(cur.get("is_live") is False, "current_state.is_live must be false for a static archive snapshot")
    req(cur.get("mode") in ALLOWED_MODES, f"current_state.mode invalid: {cur.get('mode')}")
    req(cur.get("chapter_id") in chapter_by, "current_state chapter must exist in chapters.json")
    req(bool(cur.get("status_label")), "current_state.status_label required")
    req(bool(cur.get("recovery_point")), "current_state.recovery_point required")
    if cur.get("recovery_point"):
        rp = ROOT / cur["recovery_point"]
        req(rp.exists() and rp.stat().st_size > 0, f"current recovery point missing/empty: {cur['recovery_point']}")
        if rp.exists():
            actual_rp_sha = sha256_file(rp)
            if cur.get("recovery_point_sha256"):
                req(actual_rp_sha == cur["recovery_point_sha256"], "current recovery SHA-256 does not match current_state.recovery_point_sha256")
            else:
                warnings.append("current_state.recovery_point_sha256 missing (recommended for tools/resume.py --check)")
    party = cur.get("party", [])
    req(isinstance(party, list), "current_state.party must be a list")
    pids = [p.get("character_id") for p in party]
    req(len(pids) == len(set(pids)), "current party has duplicate characters")
    if cur.get("mode") in ("paused", "active", "playing", "in_progress"):
        req(len(party) > 0, "active/paused current_state should list current party (or set mode=cleared/unknown)")
    for p in party:
        req(p.get("character_id") in {c["id"] for c in load("characters.json")["characters"]}, f"party character missing: {p.get('character_id')}")
        if p.get("hp") is not None and p.get("max_hp") is not None:
            req(0 <= p["hp"] <= p["max_hp"], f"invalid HP for {p.get('character_id')}")
    # enemy counts: scanned vs inferred are separate; do not require 16
    scanned = cur.get("enemy_scanned_count")
    inferred = cur.get("enemy_inferred_remaining")
    if scanned is not None:
        req(isinstance(scanned, int) and scanned >= 0, "enemy_scanned_count must be non-negative int or null")
        if isinstance(cur.get("enemy_positions"), list):
            req(len(cur["enemy_positions"]) == scanned, "enemy_scanned_count must equal len(enemy_positions)")
    if inferred is not None:
        req(isinstance(inferred, int) and inferred >= 0, "enemy_inferred_remaining must be non-negative int or null")
        if scanned is not None:
            req(inferred <= scanned, "inferred remaining should not exceed scanned count (unless documented separately)")
    if "enemies_remaining" in cur and inferred is not None:
        req(cur["enemies_remaining"] == inferred, "legacy enemies_remaining should mirror enemy_inferred_remaining if present")
    if cur.get("enemy_hud_left_ocr") is not None:
        req(isinstance(cur["enemy_hud_left_ocr"], int), "enemy_hud_left_ocr must be an int or null")
    # unknown must stay null, not silently 0 -> explicitly allow null; no fixed count

    # ---- characters ----
    chars = load("characters.json")["characters"]
    cids = [c["id"] for c in chars]
    req(len(cids) == len(set(cids)), "character IDs not unique")
    req(len(chars) >= 1, "characters must not be empty")
    char_by = {c["id"]: c for c in chars}
    roles = {"lord", "playable", "npc", "boss"}
    for c in chars:
        for key in ("id", "name_zh", "name_en", "role", "class_zh", "stories", "current_status", "snapshots"):
            req(key in c, f"character {c.get('id')} missing key {key}")
        req(c.get("role") in roles, f"character {c.get('id')} invalid role {c.get('role')}")
        req(isinstance(c.get("snapshots", []), list), f"character {c.get('id')} snapshots must be list")
        for s in c.get("snapshots", []):
            req("chapter_id" in s and (s["chapter_id"] in chapter_by or s.get("scope") == "external"), f"character {c['id']} snapshot chapter invalid")
            # snapshots are append-only history; we cannot enforce 'first is latest'; UI must sort explicitly

    # ---- timelines ----
    tl_doc = load("timelines.json")
    tls = tl_doc.get("timelines", [])
    tlids = [t.get("id") for t in tls]
    req(len(tlids) == len(set(tlids)), "timeline IDs not unique")
    req(len(tls) >= 1, "timelines.json must contain timelines")
    tmap = {t["id"]: t for t in tls}
    if cur.get("recovery_timeline_id"):
        req(cur["recovery_timeline_id"] in tmap, f"current_state.recovery_timeline_id not in timelines.json: {cur['recovery_timeline_id']}")
        if cur["recovery_timeline_id"] in tmap:
            req(tmap[cur["recovery_timeline_id"]].get("chapter_id") == cur.get("chapter_id"), "current_state chapter_id must match recovery_timeline chapter_id")
    for t in tls:
        for key in ("id", "chapter_id", "label_zh", "status"):
            req(key in t, f"timeline {t.get('id')} missing {key}")
        req(t.get("status") in ALLOWED_TIMELINE_STATUS, f"timeline {t['id']} invalid status {t.get('status')}")
        parent = t.get("parent_id")
        if parent is not None:
            req(parent in tmap, f"timeline {t['id']} unknown parent {parent}")
        req(t.get("chapter_id") in chapter_by, f"timeline {t['id']} bad chapter {t.get('chapter_id')}")
        # new timeline branches must carry a stable trigger/rollback metadata if they are not the main line
        if t.get("parent_id"):
            for key in ("trigger_event_id", "rollback_turn", "rollback_checkpoint"):
                req(key in t and t[key] is not None, f"branch timeline {t['id']} missing {key}")
            if isinstance(t.get("rollback_checkpoint"), str) and t["rollback_checkpoint"].startswith("saves/"):
                req((ROOT / t["rollback_checkpoint"]).exists(), f"branch timeline {t['id']} rollback checkpoint missing: {t['rollback_checkpoint']}")
    # cycle check
    for t in tls:
        seen = set(); x = t
        while x and x.get("parent_id"):
            if x["id"] in seen: errors.append(f"timeline cycle at {x['id']}"); break
            seen.add(x["id"]); x = tmap.get(x["parent_id"])
    # every event / formal event references a known timeline
    # ---- time magic ----
    tm = load("time_magic.json")
    limit = tm.get("limit_per_chapter")
    req(isinstance(limit, int) and limit >= 0, "limit_per_chapter must be int")
    formal = [e for e in tm.get("formal_events", []) if e.get("counted_formal")]
    req(len(formal) == len(tm.get("formal_events", [])), "all formal_events must be counted_formal")
    ftotal = tm.get("formal_total")
    req(isinstance(ftotal, int), "formal_total must be int")
    req(ftotal == len(formal), f"formal_total ({ftotal}) must equal number of formal events ({len(formal)})")
    req(ftotal == sum(s.get("used", 0) for s in tm.get("chapters_summary", [])), "formal_total must equal sum of chapters_summary.used")
    known_ch_sum = sum((c.get("formal_time_magic_used") or 0) for c in chs if c.get("formal_time_magic_used") is not None)
    req(ftotal == known_ch_sum, f"formal_total ({ftotal}) must equal sum of non-null chapter formal_time_magic_used ({known_ch_sum})")
    for s in tm.get("chapters_summary", []):
        req(s.get("chapter_id") in chapter_by, f"formal summary bad chapter {s.get('chapter_id')}")
        used = s.get("used", 0)
        req(isinstance(used, int) and 0 <= used <= limit, f"formal used out of limit {s.get('chapter_id')}: {used}/{limit}")
        req(s.get("limit") == limit, f"formal limit mismatch {s.get('chapter_id')}")
        req(s.get("remaining") == limit - used, f"formal remaining mismatch {s.get('chapter_id')}")
        req(len([e for e in formal if e.get("chapter_id") == s.get("chapter_id")]) == used, f"formal events/chapter summary mismatch {s.get('chapter_id')}")
        ch = chapter_by.get(s.get("chapter_id"))
        if ch is not None and ch.get("formal_time_magic_used") is not None:
            req(ch["formal_time_magic_used"] == used, f"chapter/summary formal count mismatch {s.get('chapter_id')}")
    for e in tm.get("formal_events", []):
        for key in ("id", "chapter_id", "turn", "phase", "character_id", "cause_zh", "checkpoint", "replan_zh", "outcome_zh", "counted_formal"):
            req(key in e, f"formal event {e.get('id')} missing {key}")
        req(e.get("chapter_id") in chapter_by, f"formal event bad chapter {e.get('id')}")
        req(e.get("character_id") in char_by, f"formal event bad character {e.get('id')}")
        if e.get("timeline_id") is not None:
            req(e["timeline_id"] in tmap, f"formal event {e.get('id')} unknown timeline {e.get('timeline_id')}")
            if e["timeline_id"] in tmap:
                req(tmap[e["timeline_id"]].get("chapter_id") == e.get("chapter_id"), f"formal event {e.get('id')} timeline/chapter mismatch")
    # permanent losses must match chapter lists (order-insensitive)
    losses = tm.get("permanent_losses", [])
    loss_pairs = {(x.get("chapter_id"), x.get("character_id")) for x in losses}
    chapter_loss_pairs = {(c["id"], cid) for c in chs for cid in c.get("permanent_losses", [])}
    req(loss_pairs == chapter_loss_pairs, f"permanent losses mismatch between time_magic and chapters: {loss_pairs ^ chapter_loss_pairs}")
    for x in losses:
        req(x.get("chapter_id") in chapter_by and x.get("character_id") in char_by, f"permanent loss bad ref {x.get('id')}")
    ou = tm.get("ordinary_undo", {})
    req(isinstance(ou.get("categories", []), list), "ordinary_undo.categories must be list")
    req(ou.get("count") is None or isinstance(ou.get("count"), int), "ordinary undo count must be int or null (unknown)")
    # ---- events ----
    evp = DATA / "events.jsonl"
    req(evp.exists(), "events.jsonl missing")
    evs = [json.loads(l) for l in evp.read_text(encoding="utf-8").splitlines() if l.strip()] if evp.exists() else []
    eids = [e["id"] for e in evs]
    req(len(eids) == len(set(eids)), "event IDs not unique")
    req(len(evs) >= 1, "events.jsonl should not be empty")
    evidence_checks = [0]
    for e in evs:
        for k in ("id", "chapter_id", "turn", "phase", "timeline_id", "type", "title_zh", "summary_zh", "source", "confidence"):
            req(k in e, f"event {e.get('id')} missing {k}")
        req(e.get("chapter_id") in chapter_by, f"event bad chapter: {e.get('id')}")
        req(e.get("type") in ALLOWED_EVENT_TYPES, f"event bad type: {e.get('id')} -> {e.get('type')}")
        req(e.get("timeline_id") in tmap, f"event unknown timeline: {e.get('id')} -> {e.get('timeline_id')}")
        if e.get("timeline_id") in tmap:
            req(tmap[e["timeline_id"]].get("chapter_id") == e.get("chapter_id"), f"event {e.get('id')} timeline/chapter mismatch: {e.get('timeline_id')}")
        for a in e.get("actor_ids", []) or []:
            req(a in char_by, f"event {e['id']} unknown actor {a}")
        if e.get("type") == "boss_damage":
            target = e.get("target")
            boss_names = {n for c in chars if c.get("role") == "boss" for n in (c.get("id"), c.get("name_zh"), c.get("name_en")) if n}
            req(target in boss_names or any(b in str(target or "") for b in boss_names), f"boss_damage event {e['id']} target must be a boss, not {target!r}")
        _evidence_paths_exist(e, errors, evidence_checks, e.get("id", "?"))
    # formal events should be present in events.jsonl by same stable id (if events layer exists)
    evid_set = set(eids)
    for f in formal:
        req(f.get("id") in evid_set, f"formal time magic event {f.get('id')} missing from events.jsonl")
    ev_by_id = {e["id"]: e for e in evs}
    for t in tls:
        trig = t.get("trigger_event_id")
        if trig is not None:
            req(trig in ev_by_id, f"timeline {t['id']} trigger_event_id missing from events: {trig}")
            if trig in ev_by_id:
                req(ev_by_id[trig].get("timeline_id") == t["id"], f"timeline {t['id']} trigger event {trig} belongs to {ev_by_id[trig].get('timeline_id')}")
                req(ev_by_id[trig].get("chapter_id") == t.get("chapter_id"), f"timeline {t['id']} trigger event chapter mismatch")

    # ---- experiences ----
    exdoc = load("experiences.json")
    ex = exdoc.get("experiences", [])
    exids = [x["id"] for x in ex]
    req(len(exids) == len(set(exids)), "experience IDs not unique")
    req(len(ex) >= 1, "experiences must not be empty")
    cats = set(exdoc.get("categories", {}).keys())
    for x in ex:
        for k in ("id", "title_zh", "category", "statement_zh", "trigger_zh", "source_chapter_ids", "evidence", "confidence", "verification", "applications", "violations"):
            req(k in x, f"experience {x.get('id')} missing {k}")
        req(x.get("category") in cats, f"experience {x.get('id')} invalid category {x.get('category')}")
        for cid in x.get("source_chapter_ids", []):
            req(cid in chapter_by, f"experience {x['id']} bad chapter {cid}")
        for app in x.get("applications", []):
            req(app.get("chapter_id") in chapter_by, f"experience {x['id']} app bad chapter")
        for v in x.get("violations", []):
            req(v.get("chapter_id") in chapter_by, f"experience {x['id']} violation bad chapter")

    # ---- experience usage log (retrieval/applicability/adoption/outcome references) ----
    usage_path = DATA / "experience_usage.jsonl"
    if usage_path.exists():
        usage = [json.loads(l) for l in usage_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        uids = [u.get("id") for u in usage]
        req(len(uids) == len(set(uids)), "experience usage IDs not unique")
        scdoc = load("experience_scenes.json")
        allowed_err = set(scdoc.get("error_categories", {}).keys())
        allowed_adopted = set(scdoc.get("adopted_values", []))
        allowed_outcome = set(scdoc.get("outcome_values", []))
        scenes_map = scdoc.get("scenes", {})
        action_map = scdoc.get("action_scenes", {})
        si_u = load("saves_index.json") if (DATA / "saves_index.json").exists() else {"entries": []}
        save_by_id_u = {s["id"]: s for s in si_u.get("entries", [])}
        for u in usage:
            uid = u.get("id", "?")
            for k in ("id", "timestamp", "chapter_id", "scene", "returned_ids", "applicable_ids", "adopted_ids", "adopted", "outcome", "error_category", "tool_role"):
                req(k in u, f"usage {uid} missing {k}")
            req(u.get("chapter_id") in chapter_by, f"usage {uid} bad chapter {u.get('chapter_id')}")
            req(u.get("tool_role") == "retrieval_and_logging_only", f"usage {uid} tool_role must be retrieval_and_logging_only")
            req(u.get("scene") in scenes_map, f"usage {uid} bad scene {u.get('scene')}")
            if u.get("action") is not None:
                req(u["action"] in action_map, f"usage {uid} bad action {u.get('action')}")
            ret = u.get("returned_ids") or []; app = u.get("applicable_ids") or []; ado = u.get("adopted_ids") or []
            for nm, ids in (("returned", ret), ("applicable", app), ("adopted", ado)):
                req(isinstance(ids, list), f"usage {uid}.{nm}_ids must be a list")
                req(len(ids) == len(set(ids)), f"usage {uid}.{nm}_ids has duplicates")
                for i in ids:
                    req(i in exids, f"usage {uid} {nm} unknown experience {i}")
            req(set(app).issubset(set(ret)), f"usage {uid}: applicable_ids must be subset of returned_ids")
            req(set(ado).issubset(set(app)), f"usage {uid}: adopted_ids must be subset of applicable_ids")
            req(u.get("adopted") in allowed_adopted, f"usage {uid} bad adopted status {u.get('adopted')}")
            req(u.get("outcome") in allowed_outcome, f"usage {uid} bad outcome {u.get('outcome')}")
            req(u.get("error_category") in allowed_err, f"usage {uid} bad error_category {u.get('error_category')}")
            if u.get("adopted") in ("adopted", "partially_adopted"):
                req(len(ado) > 0, f"usage {uid}: adopted/partially_adopted requires adopted_ids")
            else:
                req(len(ado) == 0, f"usage {uid}: adopted_ids must be empty unless adopted is adopted/partially_adopted")
            if u.get("adopted") == "not_applicable":
                req(len(app) == 0, f"usage {uid}: not_applicable requires applicable_ids empty")
            tli = u.get("timeline_id")
            if tli is not None:
                req(tli in tmap, f"usage {uid} unknown timeline_id {tli}")
                if tli in tmap:
                    req(tmap[tli].get("chapter_id") == u.get("chapter_id"), f"usage {uid} timeline/chapter mismatch")
            tev = u.get("trigger_event_id")
            if tev is not None:
                req(tev in ev_by_id, f"usage {uid} unknown trigger_event_id {tev}")
                if tev in ev_by_id:
                    req(ev_by_id[tev].get("chapter_id") == u.get("chapter_id"), f"usage {uid} trigger_event chapter mismatch")
                    if tli is not None:
                        req(ev_by_id[tev].get("timeline_id") == tli, f"usage {uid} trigger_event timeline mismatch")
            sid = u.get("save_id")
            if sid is not None:
                req(sid in save_by_id_u, f"usage {uid} unknown save_id {sid}")
                if sid in save_by_id_u:
                    sv = save_by_id_u[sid]
                    req((ROOT / sv["path"]).exists(), f"usage {uid} referenced save missing: {sv['path']}")
                    if sv.get("chapter_id") is not None:
                        req(sv["chapter_id"] == u.get("chapter_id"), f"usage {uid} save/chapter mismatch")
                    if tli is not None and sv.get("timeline_id") not in ("main", "in_game"):
                        req(sv.get("timeline_id") == tli, f"usage {uid} save/timeline mismatch")
            rp = u.get("recovery_point")
            if rp is not None:
                req((ROOT / rp).exists(), f"usage {uid} recovery_point missing: {rp}")
                if sid is not None and sid in save_by_id_u:
                    req(save_by_id_u[sid]["path"] == rp, f"usage {uid} recovery_point/save_id mismatch")

    # ---- lore / audit ----
    L = load("lore.json")
    for key, idkey in (("places", "id"), ("terms", "id"), ("quotes", "id")):
        vals = [x.get(idkey) for x in L.get(key, [])]
        req(len(vals) == len(set(vals)), f"lore {key} IDs duplicated")
    for q in L.get("quotes", []):
        req(q.get("chapter_id") in chapter_by, f"lore quote bad chapter {q.get('id')}")
    a = load("audit_findings.json")["findings"]
    req(len({x["id"] for x in a}) == len(a), "audit IDs not unique")

    # ---- screenshots ----
    shots = load("screenshots.json")["images"]
    sids = [s["id"] for s in shots]
    req(len(sids) == len(set(sids)), "screenshot IDs not unique")
    for s in shots:
        req((ROOT / s["file"]).exists(), f"missing screenshot {s['file']}")
        req(s.get("chapter_id") in chapter_by, f"screenshot bad chapter {s['id']}")
        for c in s.get("character_ids", []):
            req(c in char_by, f"screenshot {s['id']} bad character {c}")

    # ---- saves index ----
    si = load("saves_index.json")
    req(si.get("current_recovery") == cur.get("recovery_point"), "saves_index current_recovery mismatch")
    entries = si.get("entries", [])
    req(len(entries) >= 1, "saves_index must contain at least the recovery point")
    summary = si.get("summary", {})
    req(summary.get("total_files") == len(entries), "saves summary total_files mismatch")
    req(summary.get("total_bytes") == sum(e.get("bytes", 0) for e in entries), "saves summary total_bytes mismatch")
    req(summary.get("unique_sha256") == len({e["sha256"] for e in entries}), "saves summary unique_sha256 mismatch")
    req(summary.get("duplicate_groups") == len(si.get("duplicate_groups", [])), "saves summary duplicate_groups mismatch")
    allowed_purpose = {"current_recovery", "preparation", "chapter_clear_or_end", "key_event", "turn_start", "checkpoint"}
    allowed_save_status = {"current", "historical", "superseded"}
    for e in entries:
        req(len(e.get("sha256", "")) == 64, f"bad sha in {e.get('id')}")
        req(e.get("purpose") in allowed_purpose, f"bad save purpose {e.get('path')}")
        req(e.get("status") in allowed_save_status, f"bad save status {e.get('path')}")
        req((ROOT / e["path"]).exists(), f"save missing {e['path']}")
        req(e.get("chapter_id") is None or e.get("chapter_id") in chapter_by, f"save bad chapter {e.get('path')}: {e.get('chapter_id')}")
        tl_id = e.get("timeline_id")
        req(tl_id in ("main", "in_game") or tl_id in tmap, f"save {e.get('path')} unknown timeline_id {tl_id}")
        if tl_id in tmap and e.get("chapter_id") is not None:
            req(tmap[tl_id].get("chapter_id") == e["chapter_id"], f"save {e.get('path')} timeline/chapter mismatch: {tl_id} vs {e['chapter_id']}")
    cur_saves = [e for e in entries if e.get("status") == "current"]
    req(len(cur_saves) == 1, "exactly one saves_index entry should be status=current")
    if cur_saves:
        req(cur_saves[0]["path"] == cur.get("recovery_point"), "current saves entry must be current_state recovery_point")
        req(cur_saves[0]["sha256"] == cur.get("recovery_point_sha256"), "current saves entry sha256 must match current_state.recovery_point_sha256")
        req(cur_saves[0].get("timeline_id") == cur.get("recovery_timeline_id"), "current save timeline_id must match current_state.recovery_timeline_id")

    # ---- metrics (dynamic consistency) ----
    m = load("metrics.json")
    gp = m.get("game_progress", {})
    cleared = sum(1 for c in chs if c.get("status") == "cleared")
    inprog = sum(1 for c in chs if c.get("status") == "in_progress")
    req(gp.get("chapters_cleared") == cleared, f"metrics chapters_cleared {gp.get('chapters_cleared')} != {cleared}")
    req(gp.get("chapters_in_progress") == inprog, f"metrics chapters_in_progress {gp.get('chapters_in_progress')} != {inprog}")
    req(gp.get("final_permanent_losses") == len(losses), "metrics final_permanent_losses mismatch")
    req(gp.get("formal_time_magic_total") == ftotal, "metrics formal_time_magic_total mismatch")
    req(gp.get("ordinary_undo_count") == ou.get("count"), "metrics ordinary_undo_count must mirror time_magic.ordinary_undo.count (null=unknown)")
    req(m.get("chapters") == [{"chapter_id": c["id"], "status": c["status"], "turns": c.get("turns"), "play_time": c.get("play_time"),
                               "survivors": c.get("survivors"), "party_total": c.get("party_total"),
                               "permanent_deaths": len(c.get("permanent_losses", [])), "formal_time_magic_used": c.get("formal_time_magic_used")} for c in chs],
        "metrics.chapters out of sync with chapters.json (run build_archive or update metrics)")
    # token accounting sanity: if present, total should be >= input+cache+output? do not impose exact provider semantics, just fields exist
    a = m.get("ai_efficiency_snapshot", {})
    if a:
        tu = a.get("token_usage_provider_verbatim", {})
        for k in ("inputTokens", "cacheReadTokens", "outputTokens", "totalTokens"):
            req(k in tu, f"ai_efficiency token field missing: {k}")

    # ---- privacy & legacy docs (static text only) ----
    for rel in ("README.md", "memory/efficiency_report.md", "memory/session_resume.md", "tools/session_metrics.py"):
        if (ROOT / rel).exists():
            t = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
            req("C:\\Users\\78637" not in t, f"account path remains in {rel}")
    # required isolation: builder is not allowed to change saves; validation itself only reads.

    summary = {"stage": "data", "errors": errors, "warnings": warnings, "checks": checks + evidence_checks[0],
               "chapters": len(chs), "events": len(evs), "experiences": len(ex), "screenshots": len(shots),
               "saves": len(entries), "save_duplicate_groups": len(si.get("duplicate_groups", [])),
               "timelines": len(tls), "characters": len(chars), "formal_total": ftotal}
    return (len(errors) == 0), errors, warnings, summary


def _extract_anchors(text: str) -> set[str]:
    return set(re.findall(r'(?:id|name)=["\']([^"\']+)["\']', text))


def validate_site() -> tuple[bool, list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []
    checks = 0

    def req(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    manp = DATA / "manifest.json"
    req(manp.exists(), "manifest.json missing; run build_archive.py")
    if not manp.exists():
        return False, errors, warnings, {"stage": "site", "errors": errors, "warnings": warnings, "checks": checks}
    man = json.loads(manp.read_text(encoding="utf-8"))
    req(man.get("schema_version") == SCHEMA_VERSION, "manifest schema_version mismatch")
    # source hashes must match
    for name, info in (man.get("source_data") or {}).items():
        p = DATA / name
        req(p.exists(), f"manifest source missing: {name}")
        if p.exists():
            req(sha256_file(p) == info.get("sha256"), f"manifest source hash outdated: {name} (rebuild after data changes)")
    # counts must match current data
    counts = man.get("counts", {})
    chs = load("chapters.json")
    tm = load("time_magic.json")
    shots = load("screenshots.json")["images"]
    si = load("saves_index.json")
    cur = load("current_state.json")
    expected_counts = {
        "chapters": len(chs),
        "cleared": sum(1 for c in chs if c.get("status") == "cleared"),
        "in_progress": sum(1 for c in chs if c.get("status") == "in_progress"),
        "characters": len(load("characters.json")["characters"]),
        "events": len([l for l in (DATA / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]),
        "experiences": len(load("experiences.json")["experiences"]),
        "screenshots": len(shots),
        "saves": len(si["entries"]),
        "saves_unique_sha256": si["summary"]["unique_sha256"],
        "audit_findings": len(load("audit_findings.json")["findings"]),
    }
    for k, v in expected_counts.items():
        req(counts.get(k) == v, f"manifest count {k} ({counts.get(k)}) != actual ({v})")
    pages = man.get("pages", [])
    req(len(pages) >= 1 and "index.html" in pages, "manifest pages must include index.html")
    # every expected generated page for the current data exists
    # (derive expected root + subpages dynamically rather than fixed counts)
    expected_pages = ["index.html", "campaign.html", "characters.html", "chronicle.html", "time-magic.html",
                      "experiences.html", "experience-lookup.html", "lab.html", "gallery.html", "saves.html", "lore.html",
                      "reports/index.html", "journal/index.html"] + [f"chapters/{c['id']}.html" for c in chs]
    if (ROOT / "journal").exists():
        expected_pages += [f"journal/{p.stem}.html" for p in sorted((ROOT / "journal").glob("*.md"))]
    for pn in expected_pages:
        req(pn in pages, f"manifest pages missing expected generated page {pn}")
    # every character has a detail page (new 2.1 requirement; see build_archive)
    chars = load("characters.json")["characters"]
    for c in chars:
        req(f"characters/{c['id']}.html" in pages, f"manifest pages missing character detail page characters/{c['id']}.html")
    # verify files + links + anchors
    html_cache = {}
    for pn in pages:
        p = ROOT / pn
        req(p.exists() and p.stat().st_size > 300, f"missing/empty generated page {pn}")
        if not p.exists():
            continue
        t = p.read_text(encoding="utf-8")
        html_cache[pn] = t
        for raw in re.findall(r'(?:href|src)="([^"]+)"', t):
            href = raw.strip()
            if not href or href.startswith(("http://", "https://", "mailto:", "data:", "javascript:")):
                continue
            path_part, _, anchor = href.partition("#")
            if not path_part:
                target = p
            else:
                target = (p.parent / path_part).resolve()
            if not target.exists():
                errors.append(f"broken link in {pn}: {href}")
                checks += 1
                continue
            checks += 1
            if anchor and target.suffix.lower() == ".html":
                try:
                    rel = target.relative_to(ROOT.resolve()).as_posix()
                except ValueError:
                    rel = None
                tt = html_cache.get(rel) if rel else None
                if tt is None and target.exists():
                    tt = target.read_text(encoding="utf-8")
                if tt is None or anchor not in _extract_anchors(tt):
                    errors.append(f"broken anchor in {pn}: {href}")
    idx = html_cache.get("index.html", (ROOT / "index.html").read_text(encoding="utf-8") if (ROOT / "index.html").exists() else "")
    req(len(idx) > 300, "index.html missing")
    req("非实时" in idx, "homepage must state it is not a live feed")
    req("is_live=false" in idx or "is_live = false" in idx, "homepage should expose is_live=false state")
    req(cur.get("status_label", "") in idx or "当前状态" in idx, "homepage should show current status label")
    req(not re.search(r'href="reports/[^"]+\.md"', idx), "homepage must not link raw markdown reports")
    req((ROOT / "reports" / "index.html").exists(), "reports/index.html missing")
    # old legacy page is optional, but if linked it must exist (link check above covers)
    # stage summary
    summary = {"stage": "site", "errors": errors, "warnings": warnings, "checks": checks,
               "pages_expected": len(expected_pages), "pages_in_manifest": len(pages), "characters": len(chars)}
    return (len(errors) == 0), errors, warnings, summary


def validate() -> tuple[bool, list[str], dict]:
    ok1, e1, w1, s1 = validate_data()
    ok2, e2, w2, s2 = validate_site()
    return ok1 and ok2, e1 + e2, {"data": s1, "site": s2, "errors": e1 + e2, "warnings": w1 + w2}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("collect-screens")
    sub.add_parser("index-saves")
    sub.add_parser("validate")
    sub.add_parser("validate-data")
    sub.add_parser("validate-site")
    sub.add_parser("sync-metrics")
    sub.add_parser("status")
    args = ap.parse_args(argv)
    if args.cmd == "collect-screens":
        o = collect_screens(); print(f"wrote data/screenshots.json: {o['count']} images")
    elif args.cmd == "index-saves":
        o = index_saves(); s = o["summary"]
        print(f"wrote data/saves_index.json: {s['total_files']} files, {s['unique_sha256']} unique, {s['duplicate_groups']} duplicate groups, wasted {s['duplicate_wasted_bytes']/1048576:.1f} MB")
    elif args.cmd in ("validate-data", "validate-site"):
        ok, errors, warnings, summary = validate_data() if args.cmd == "validate-data" else validate_site()
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        if not ok:
            print("VALIDATION FAILED:")
            for e in errors:
                print(" -", e)
            return 1
        print("ARCHIVE DATA VALIDATION PASSED" if args.cmd == "validate-data" else "ARCHIVE SITE VALIDATION PASSED")
        return 0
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
    elif args.cmd == "sync-metrics":
        m = sync_metrics()
        print("synced data/metrics.json from chapters + time_magic:",
              {k: m["game_progress"].get(k) for k in ("chapters_cleared", "chapters_in_progress", "final_permanent_losses", "formal_time_magic_total", "ordinary_undo_count")})
        return 0
    elif args.cmd == "status":
        c = load("current_state.json")
        print(f"{c['status_label']} | {c['chapter_title_zh']} | Turn {c['turn']} | {c['phase']}")
        print(f"mode={c.get('mode')} is_live={c.get('is_live')} recovery={c['recovery_point']}")
        p = ROOT / c["recovery_point"]
        print(f"recovery exists={p.exists()} sha256={sha256_file(p)[:16] if p.exists() else 'MISSING'}")
        print("party:", ", ".join(f"{x['name_zh']}({x.get('pos')}) HP{x.get('hp')}/{x.get('max_hp')}" for x in c.get("party", [])))
        print("enemies scanned:", c.get("enemy_scanned_count"), "| inferred remaining:", c.get("enemy_inferred_remaining"), "| HUD OCR:", c.get("enemy_hud_left_ocr"))
        print("next:", "; ".join(c.get("next_actions_zh", [])[:3]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
