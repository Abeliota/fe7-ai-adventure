"""Regression + dynamic fixture tests for FE7-AI-Adventure archive 2.1.

Run: python -m unittest discover -s tests -v

Design:
- Tests against the real repo are READ-ONLY and assert *consistency*, never
  fixed counts / fixed chapter / paused / fixed party size.
- A fully isolated temp copy simulates a new cleared chapter, a new in-progress
  chapter, new screenshots, characters, events, formal time magic, a permanent
  loss, an ordinary undo entry, recruit/death/pause events and cleared/active/
  paused/unknown states. It never writes to the real data or saves.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PY = sys.executable


def load(name, data_dir=None):
    base = Path(data_dir) if data_dir else DATA
    return json.loads((base / name).read_text(encoding="utf-8"))


def dump(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(cmd, cwd):
    return subprocess.run([PY] + cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8")


class RealArchiveContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chapters = load("chapters.json")
        cls.chapter_by = {c["id"]: c for c in cls.chapters}
        cls.chars = load("characters.json")["characters"]
        cls.char_by = {c["id"]: c for c in cls.chars}
        cls.tm = load("time_magic.json")
        cls.cur = load("current_state.json")
        cls.events = [json.loads(l) for l in (DATA / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        cls.exps = load("experiences.json")["experiences"]
        cls.shots = load("screenshots.json")["images"]
        cls.saves = load("saves_index.json")
        cls.metrics = load("metrics.json")
        cls.audit = load("audit_findings.json")["findings"]
        cls.lore = load("lore.json")
        cls.timelines = load("timelines.json")["timelines"]
        cls.tl_by = {t["id"]: t for t in cls.timelines}

    # ---- manifest / dynamic counts ----
    def test_manifest_matches_current_data(self):
        m = load("manifest.json")
        self.assertEqual(m["schema_version"], "2.1.0")
        self.assertGreaterEqual(m["counts"]["pages"], len(self.chapters) + len(self.chars))
        for name, info in m["source_data"].items():
            p = DATA / name
            self.assertTrue(p.exists(), name)
            self.assertEqual(sha(p), info["sha256"], name)
        self.assertEqual(m["counts"]["chapters"], len(self.chapters))
        self.assertEqual(m["counts"]["characters"], len(self.chars))
        self.assertEqual(m["counts"]["events"], len(self.events))
        self.assertEqual(m["counts"]["experiences"], len(self.exps))
        self.assertEqual(m["counts"]["screenshots"], len(self.shots))
        self.assertEqual(m["counts"]["timelines"], len(self.timelines))

    def test_chapters_dynamic_shape(self):
        ids = [c["id"] for c in self.chapters]
        self.assertEqual(len(ids), len(set(ids)))
        nums = [str(c.get("number")) for c in self.chapters]
        self.assertNotIn("None", nums)
        self.assertEqual(len(nums), len(set(nums)))
        self.assertEqual([c["order"] for c in self.chapters], list(range(len(self.chapters))))
        statuses = {"cleared", "in_progress", "planned", "unknown", "missed", "unavailable"}
        for c in self.chapters:
            self.assertIn(c["status"], statuses)
            # Unified dossier is the formal report; report_html is optional legacy/extra.
            self.assertTrue((ROOT / f"chapters/{c['id']}.html").exists(), c["id"])
            if c.get("report_html"):
                self.assertTrue((ROOT / c["report_html"]).exists(), c["id"])
        # no fixed chapter count/status; latest may be cleared, in-progress or planned in future
        self.assertGreaterEqual(len(self.chapters), 1)

    def test_current_state_consistent_without_fixed_snapshot(self):
        cur = self.cur
        self.assertIn(cur["mode"], {"paused", "active", "playing", "in_progress", "cleared", "unknown"})
        self.assertIs(cur["is_live"], False)
        self.assertIn(cur["chapter_id"], self.chapter_by)
        rp = ROOT / cur["recovery_point"]
        self.assertTrue(rp.exists() and rp.stat().st_size > 0)
        self.assertEqual(sha(rp), cur["recovery_point_sha256"])
        entry = next((e for e in self.saves["entries"] if e["path"] == cur["recovery_point"]), None)
        self.assertIsNotNone(entry)
        self.assertEqual(entry["sha256"], cur["recovery_point_sha256"])
        self.assertEqual(self.saves["current_recovery"], cur["recovery_point"])
        cur_saves = [e for e in self.saves["entries"] if e["status"] == "current"]
        self.assertEqual(len(cur_saves), 1)
        # party size/ids come from data, never a fixed number
        pids = [p["character_id"] for p in cur.get("party", [])]
        self.assertEqual(len(pids), len(set(pids)))
        for p in cur.get("party", []):
            self.assertIn(p["character_id"], self.char_by)
            self.assertLessEqual(p["hp"], p["max_hp"])
        # enemy counts: scanned and inferred are separate fields; no fixed 16
        scanned = cur.get("enemy_scanned_count")
        inferred = cur.get("enemy_inferred_remaining")
        if scanned is not None:
            self.assertIsInstance(scanned, int)
            self.assertEqual(len(cur.get("enemy_positions", [])), scanned)
        if inferred is not None:
            self.assertIsInstance(inferred, int)
            self.assertLessEqual(inferred, scanned)
        if "enemies_remaining" in cur and inferred is not None:
            self.assertEqual(cur["enemies_remaining"], inferred)
        self.assertIn("enemy_count_note_zh", cur)

    def test_time_magic_ledger_dynamic(self):
        tm = self.tm
        formal = [x for x in tm["formal_events"] if x["counted_formal"]]
        limit = tm["limit_per_chapter"]
        self.assertEqual(len(formal), len(tm["formal_events"]))
        self.assertEqual(tm["formal_total"], len(formal))
        self.assertEqual(tm["formal_total"], sum(s["used"] for s in tm["chapters_summary"]))
        self.assertEqual(tm["formal_total"], sum(c["formal_time_magic_used"] for c in self.chapters if c.get("formal_time_magic_used") is not None))
        for s in tm["chapters_summary"]:
            self.assertEqual(s["remaining"], limit - s["used"])
            self.assertEqual(len([e for e in formal if e["chapter_id"] == s["chapter_id"]]), s["used"])
            self.assertLessEqual(s["used"], limit)
            self.assertEqual(self.chapter_by[s["chapter_id"]]["formal_time_magic_used"], s["used"])
        # unknown old formal count stays null (not coerced to 0)
        nulls = [c for c in self.chapters if c.get("formal_time_magic_used") is None]
        self.assertTrue(all(c["status"] in ("cleared", "in_progress") for c in nulls))
        self.assertIsNone(self.metrics["game_progress"]["ordinary_undo_count"] if tm["ordinary_undo"]["count"] is None else None)
        self.assertEqual(self.metrics["game_progress"]["ordinary_undo_count"], tm["ordinary_undo"]["count"])
        # permanent losses match chapters both directions
        lp = {(x["chapter_id"], x["character_id"]) for x in tm["permanent_losses"]}
        cp = {(c["id"], cid) for c in self.chapters for cid in c.get("permanent_losses", [])}
        self.assertEqual(lp, cp)

    def test_events_are_semantic_and_timeline_linked(self):
        ids = [x["id"] for x in self.events]
        self.assertEqual(len(ids), len(set(ids)))
        evids = set(ids)
        for e in self.events:
            for k in ("id", "chapter_id", "turn", "phase", "timeline_id", "type", "title_zh", "summary_zh", "source", "confidence"):
                self.assertIn(k, e, e.get("id"))
            self.assertIn(e["chapter_id"], self.chapter_by)
            self.assertIn(e["timeline_id"], self.tl_by, f"{e['id']} -> {e['timeline_id']}")
            for a in e.get("actor_ids", []) or []:
                self.assertIn(a, self.char_by)
        # every formal time magic event also exists in the event log by stable id and timeline
        for f in self.tm["formal_events"]:
            self.assertIn(f["id"], evids)
            self.assertIn(f.get("timeline_id"), self.tl_by)
        # ordinary enemy kill must not be mislabeled as boss damage (actual regression)
        ev14 = next((e for e in self.events if e["id"] == "ev-ch14-02"), None)
        if ev14:
            self.assertEqual(ev14["type"], "enemy_defeated")
            self.assertEqual(ev14.get("target_kind"), "generic_enemy")
            self.assertNotEqual(ev14["type"], "boss_damage")
        # any boss_damage must target a boss character
        boss_names = {n for c in self.chars if c.get("role") == "boss" for n in (c["id"], c["name_zh"], c["name_en"]) if n}
        for e in self.events:
            if e["type"] == "boss_damage":
                self.assertTrue(e.get("target") in boss_names or any(b in str(e.get("target")) for b in boss_names), e["id"])

    def test_timeline_schema_and_branch_lineage(self):
        self.assertGreaterEqual(len(self.timelines), 1)
        for t in self.timelines:
            self.assertIn(t["status"], {"active", "final", "historical", "abandoned", "superseded", "failed"})
            self.assertIn(t["chapter_id"], self.chapter_by)
            if t.get("parent_id"):
                self.assertIn(t["parent_id"], self.tl_by)
                for k in ("trigger_event_id", "rollback_turn", "rollback_checkpoint"):
                    self.assertIsNotNone(t.get(k), f"branch {t['id']} missing {k}")
                self.assertIsNotNone(t["trigger_event_id"])
        # branch created for historical ch8 old -> final lineage
        old = self.tl_by.get("ch08-old")
        if old:
            self.assertEqual(old["status"], "abandoned")
            finals = [t for t in self.timelines if t.get("parent_id") == "ch08-old"]
            self.assertTrue(finals)

    def test_characters_schema_evaluations_snapshots_avatars(self):
        self.assertGreaterEqual(len(self.chars), 1)
        av = load("avatars.json")["avatars"]
        self.assertGreaterEqual(len(av), 1)
        for a in av:
            self.assertTrue((ROOT / a["file"]).exists(), a["file"])
        for c in self.chars:
            for k in ("id", "name_zh", "name_en", "role", "class_zh", "stories", "current_status", "snapshots", "evaluations", "development_plans"):
                self.assertIn(k, c, c.get("id"))
            self.assertIn(c["role"], {"lord", "playable", "npc", "boss"})
            for s in c["snapshots"]:
                self.assertIn(s["chapter_id"], self.chapter_by)
                if s.get("observed_at"):
                    self.assertRegex(s["observed_at"], r"^\d{4}-\d{2}-\d{2}T")
            # evaluations/plans are append-only histories; legacy single strings preserved too
            for x in c["evaluations"]:
                self.assertIn("summary_zh", x)
            for x in c["development_plans"]:
                self.assertIn("plan_zh", x)
        # historical cross-story semantics preserved as content, not current-snapshot counts
        if "serra" in self.char_by:
            self.assertIn("琳篇", self.char_by["serra"]["stories"])
            self.assertIn("艾利乌德篇", self.char_by["serra"]["stories"])
        if "kent" in self.char_by:
            self.assertNotEqual(self.char_by["kent"]["current_status"], "dead")

    def test_experiences_scenes_lookup_consistency(self):
        ids = {x["id"] for x in self.exps}
        self.assertEqual(len(ids), len(self.exps))
        self.assertTrue(any(x.get("applications") for x in self.exps))
        self.assertTrue(any(x.get("violations") for x in self.exps))
        sc = load("experience_scenes.json")
        for k, v in sc["scenes"].items():
            self.assertTrue(v.get("exp_ids"), k)
            for i in v["exp_ids"]:
                self.assertIn(i, ids, f"scene {k} unknown exp {i}")
        for action, scenes in sc.get("action_scenes", {}).items():
            for s in scenes:
                self.assertIn(s, sc["scenes"], f"action {action} unknown scene {s}")
        self.assertIn("knowledge_gap", sc["error_categories"])
        self.assertIn("observation_error", sc["error_categories"])

    def test_saves_index_consistency_no_fixed_counts(self):
        si = self.saves
        self.assertGreaterEqual(len(si["entries"]), 1)
        self.assertEqual(si["summary"]["total_files"], len(si["entries"]))
        self.assertEqual(si["summary"]["unique_sha256"], len({e["sha256"] for e in si["entries"]}))
        self.assertEqual(si["summary"]["duplicate_groups"], len(si["duplicate_groups"]))
        for e in si["entries"]:
            self.assertTrue((ROOT / e["path"]).exists(), e["path"])
            self.assertEqual(len(e["sha256"]), 64)
        self.assertEqual(self.saves["current_recovery"], self.cur["recovery_point"])

    def test_metrics_dynamic_consistency(self):
        gp = self.metrics["game_progress"]
        self.assertEqual(gp["chapters_cleared"], sum(1 for c in self.chapters if c["status"] == "cleared"))
        self.assertEqual(gp["chapters_in_progress"], sum(1 for c in self.chapters if c["status"] == "in_progress"))
        self.assertEqual(gp["final_permanent_losses"], len(self.tm["permanent_losses"]))
        self.assertEqual(gp["formal_time_magic_total"], self.tm["formal_total"])
        self.assertEqual(gp["ordinary_undo_count"], self.tm["ordinary_undo"]["count"])
        self.assertTrue(any("不是实时" in n or "非实时" in n for n in self.metrics["ai_efficiency_snapshot"]["notes"]))
        a = self.metrics["ai_efficiency_snapshot"]
        self.assertNotIn("log", a)

    def test_lore_privacy_legacy(self):
        self.assertIn("拉乌斯", {p["name_zh"] for p in self.lore["places"]})
        for q in self.lore["quotes"]:
            self.assertIn(q["chapter_id"], self.chapter_by)
        for rel in ("README.md", "memory/efficiency_report.md", "memory/session_resume.md", "tools/session_metrics.py"):
            t = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
            self.assertNotIn("C:\\Users\\78637", t, rel)
        for rel, mark in (("memory/session_resume.md", "唯一恢复入口"),
                          ("archive/session_resume_through_ch13.md", "历史原文归档"),
                          ("memory/characters.md", "历史角色档案"),
                          ("memory/game_progress.md", "历史进度日志")):
            t = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn(mark, t)
            if rel != "archive/session_resume_through_ch13.md":
                self.assertIn("data/", t)
        self.assertIn("Kent", (ROOT / "memory/characters.md").read_text(encoding="utf-8"))
        self.assertIn("Kent", (ROOT / "archive/session_resume_through_ch13.md").read_text(encoding="utf-8"))
        self.assertTrue((ROOT / "archive/handcrafted_index_through_ch13.html").exists())

    def test_pages_links_anchors_and_features_exist(self):
        res = run(["tools/archive.py", "validate-data"], ROOT)
        self.assertEqual(res.returncode, 0, res.stdout[-2000:] + res.stderr[-1000:])
        res = run(["tools/archive.py", "validate-site"], ROOT)
        self.assertEqual(res.returncode, 0, res.stdout[-2000:] + res.stderr[-1000:])
        for p in ("characters.html", "characters/eliwood.html", "journal/index.html", "journal/2026-12-19.html",
                  "experience-lookup.html", "lab.html"):
            self.assertTrue((ROOT / p).exists(), p)
        # #EXP-xxx anchors from chapter pages must resolve to experiences.html#EXP-xxx (previously missing ../)
        t = (ROOT / "chapters/ch13.html").read_text(encoding="utf-8")
        for href in re.findall(r'href="(\.\./experiences\.html#EXP-[^"]+)"', t):
            target = (ROOT / "chapters" / href.split("#")[0]).resolve()
            self.assertTrue(target.exists(), href)
            anchor = href.split("#", 1)[1]
            self.assertIn(f'id="{anchor}"', target.read_text(encoding="utf-8"))
        self.assertNotIn('href="experiences.html#EXP-', t)
        idx = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r'href="reports/[^"]+\.md"', idx))
        self.assertIn("非实时", idx)
        self.assertIn(self.cur["status_label"], idx)
        # dynamic latest clear & latest screenshot should come from latest cleared chapter
        cleared = [c for c in self.chapters if c["status"] == "cleared"]
        if cleared:
            self.assertIn(cleared[-1]["title_zh"], idx)

    def test_character_detail_content(self):
        c = self.char_by["hector"] if "hector" in self.char_by else self.chars[0]
        t = (ROOT / f"characters/{c['id']}.html").read_text(encoding="utf-8")
        for phrase in ("基础属性与装备", "成长曲线与快照历史", "加入经历、贡献、救援与阵亡", "历次 AI 评价与培养计划", "HP 条", "真实 GBA 头像"):
            self.assertIn(phrase, t)
        self.assertTrue((ROOT / "assets/portraits/SOURCE.md").exists())
        for ch in self.chars:
            if ch.get("evaluations"):
                self.assertTrue((ROOT / f"characters/{ch['id']}.html").exists())

    def test_lab_charts_and_dynamic_text(self):
        t = (ROOT / "lab.html").read_text(encoding="utf-8")
        for phrase in ("各章节回合数", "正式时间魔法（每章已用）", "普通悔棋原因分布", "经验应用与违反次数", "当前队伍等级", "Token 口径", "工具调用分布", "最终有效时间线 vs 全部尝试"):
            self.assertIn(phrase, t)
        self.assertIn("不能单凭回合减少判断 AI 能力提升", t)

    def test_readme_workflow_no_stale_recovery(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("ch9_retry_01_turn1_start.sav", readme)
        self.assertNotIn("ch6_33_turn11_start.sav", readme)
        self.assertIn("tools/resume.py --check", readme)
        wf = (ROOT / "docs/AGENT_WORKFLOW.md").read_text(encoding="utf-8")
        self.assertIn("resume.py --check", wf)
        self.assertIn("resume.py --load --user-approved", wf)
        self.assertIn("validate-data", wf)
        self.assertIn("validate-site", wf)
        # current concrete state belongs in data/README auto block, not duplicated in long-term workflow
        self.assertNotIn("ch14_08_t1_mid_stopped.sav", wf)
        self.assertNotIn("第14章《蠢动者们》第1回合中途", wf)

    def test_no_current_snapshot_hardcoding_in_tools(self):
        code = (ROOT / "tools/build_archive.py").read_text(encoding="utf-8") + "\n" + (ROOT / "tools/archive.py").read_text(encoding="utf-8")
        for pat in ['"ch14"', "'ch14'", "chapter13/", "chapters/ch13", "reports/chapter13", "highlight_set\"] == \"chapter13\"",
                    "== 16", "== 11", "== 10", "== 41", "len(chs) >= 15", "len(formal) == tm[\"formal_total\"] == 10",
                    'cur.get("mode") == "paused"', "current party must list 11", "enemies_remaining\"] == 16"]:
            self.assertNotIn(pat, code, f"hardcoded current snapshot found: {pat}")
        # dynamic chapter directory regex/mapping handles future chapter15/16 etc.
        archive_code = (ROOT / "tools/archive.py").read_text(encoding="utf-8")
        self.assertIn("build_dir_chapter_map", archive_code)
        self.assertNotIn("DIR_TO_CHAPTER", archive_code)


class IsolatedFixtureTests(unittest.TestCase):
    """Simulate new progress in a temp copy; never touches real data/saves."""

    @classmethod
    def setUpClass(cls):
        cls.real_guard = {str(p): sha(p) for p in [DATA / "current_state.json", DATA / "chapters.json", DATA / "manifest.json", DATA / "saves_index.json"]}
        # Temp dir must be created manually under an existing workspace scratch dir:
        # tempfile.mkdtemp applies restrictive permissions the sandbox blocks for subdirs here.
        scratch = ROOT / ".tmp"
        scratch.mkdir(exist_ok=True)
        cls.T = scratch / ("fixture_" + uuid.uuid4().hex[:8])
        cls.T.mkdir(parents=True)
        for d in ("data", "assets", "reports", "screenshots/highlights", "journal", "docs"):
            shutil.copytree(ROOT / d, cls.T / d)
        if (ROOT / "README.md").exists():
            shutil.copy2(ROOT / "README.md", cls.T / "README.md")
        (cls.T / "tools").mkdir(parents=True, exist_ok=True)
        for f in ("archive.py", "build_archive.py", "resume.py", "experience_lookup.py"):
            shutil.copy2(ROOT / "tools" / f, cls.T / "tools" / f)
        # minimal saves: only the files needed by fixture current_state and rollback
        (cls.T / "saves/states").mkdir(parents=True, exist_ok=True)
        (cls.T / "saves/gba").mkdir(parents=True, exist_ok=True)
        gba = ROOT / "saves/gba/FE7.sav"
        if gba.exists():
            shutil.copy2(gba, cls.T / "saves/gba/FE7.sav")
        # copy evidence referenced by existing events (e.g. old checkpoints/observation frames)
        for line in (ROOT / "data/events.jsonl").read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            ev = json.loads(line)
            for v in (ev.get("evidence") or {}).values():
                if isinstance(v, str) and (v.startswith("saves/") or v.startswith("screenshots/")):
                    src = ROOT / v
                    dst = cls.T / v
                    if src.exists() and not dst.exists():
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(src, dst)
        for t in load("timelines.json")["timelines"]:
            v = t.get("rollback_checkpoint")
            if isinstance(v, str) and v.startswith("saves/"):
                src = ROOT / v; dst = cls.T / v
                if src.exists() and not dst.exists():
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
        cls.T_readme = None
        cls._mutate()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.T, ignore_errors=True)

    @classmethod
    def _mutate(cls):
        T = cls.T; D = T / "data"
        chs = load("chapters.json", D); tm = load("time_magic.json", D); cur = load("current_state.json", D)
        chars = load("characters.json", D); tls = load("timelines.json", D); metrics = load("metrics.json", D)
        evs = [json.loads(l) for l in (D / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        n = len(chs)
        corder = n; iorder = n + 1
        # Deliberately separate all three identities:
        #   special side chapter: actual number = '<n>x', stable id = gaiden<n>x, order = n
        #   next main chapter:     actual number = '<n+1>', id = ch<n+1>, order = n+1
        cnum = f"{n}x"; enum = str(n + 1)
        cid = f"gaiden{n}x"; iid = f"ch{n+1:02d}"
        existing_ids = {c["id"] for c in chs}
        while cid in existing_ids:
            cid += "_f"
        while iid in existing_ids or iid == cid:
            iid += "_f"
        src_bytes = (ROOT / load("current_state.json")["recovery_point"]).read_bytes()
        current_save_rel = f"saves/states/ch{enum}_02_t2_start.sav"
        rollback_save_rel = f"saves/states/ch{cnum}_03_t3_start.sav"
        (T / current_save_rel).parent.mkdir(parents=True, exist_ok=True)
        (T / current_save_rel).write_bytes(src_bytes)
        (T / rollback_save_rel).write_bytes(src_bytes)
        # screenshot directory uses the special actual chapter number, with NO
        # chapter.highlights field, to exercise dynamic directory mapping.
        hdir = T / "screenshots/highlights" / f"chapter{cnum}"
        hdir.mkdir(parents=True, exist_ok=True)
        src_img = next((p for p in (T / "screenshots/highlights").rglob("*.png")), None)
        assert src_img, "no fixture image"
        shutil.copy2(src_img, hdir / "fixture_clear.png")
        shutil.copy2(src_img, hdir / "fixture_boss_forecast.png")
        dump(hdir / "highlights.json", {"images": [
            {"file": "fixture_clear.png", "turn": 5, "caption": "fixture 通关存档画面（隔离测试，不是真实游戏）"},
            {"file": "fixture_boss_forecast.png", "turn": 4, "caption": "fixture 对 Boss 的战斗预测（隔离测试）"},
        ]})
        # new characters: recruit(active), permanent loss, boss
        chars["characters"] += [
            {"id": "fixture_ally", "name_zh": "测试新兵", "name_en": "Fixture Ally", "aliases": [], "role": "playable", "class_zh": "剑士", "class_en": "Myrmidon", "first_met_chapter": cid, "join_chapter": cid, "stories": ["测试篇"], "biography_zh": "隔离 fixture 新角色。", "current_status": "active", "status_note_zh": "fixture 当前在队。", "ai_evaluation_zh": "fixture 评价", "development_zh": "fixture 培养方向", "snapshots": [
                {"chapter_id": cid, "turn": 5, "label_zh": f"第{cnum}章 通关时", "hp": 20, "max_hp": 20, "level": 1, "exp": 30, "pos": [1, 1], "stats": {"Str": 5, "Skill": 6, "Spd": 7, "Luck": 4, "Def": 3, "Res": 1, "Move": 5, "Con": 7}, "equipment": ["铁剑"], "items": [{"name_zh": "伤药", "uses": 2, "max_uses": 3}], "weapon_ranks": {"剑": "D"}, "source": "fixture", "confidence": "fixture"},
                {"chapter_id": iid, "turn": 2, "label_zh": f"第{enum}章 Turn2（最新）", "hp": 15, "max_hp": 20, "level": 2, "exp": 50, "pos": [2, 2], "observed_at": "2026-12-21T12:00:00+08:00", "source": "fixture", "confidence": "fixture"},
            ], "evaluations": [{"id": "eval-fixture-1", "chapter_id": cid, "summary_zh": "fixture 新评价", "basis_zh": "fixture"}], "development_plans": [{"id": "plan-fixture-1", "chapter_id": cid, "status": "active", "plan_zh": "fixture 培养计划"}]},
            {"id": "fixture_lost", "name_zh": "测试阵亡者", "name_en": "Fixture Lost", "aliases": [], "role": "playable", "class_zh": "战士", "class_en": "Fighter", "stories": ["测试篇"], "biography_zh": "隔离 fixture 永久损失角色。", "current_status": "dead", "status_note_zh": "fixture 永久阵亡。", "snapshots": [{"chapter_id": cid, "turn": 4, "label_zh": "阵亡时", "hp": 0, "max_hp": 20, "level": 1, "exp": 10, "source": "fixture", "confidence": "fixture"}], "evaluations": [], "development_plans": []},
            {"id": "fixture_boss", "name_zh": "测试头目", "name_en": "Fixture Boss", "aliases": [], "role": "boss", "class_zh": "山贼头目", "class_en": "Brigand", "stories": ["测试篇"], "biography_zh": "隔离 fixture Boss。", "current_status": "defeated", "status_note_zh": "fixture 已击破。", "snapshots": [], "evaluations": [], "development_plans": []},
        ]
        dump(D / "characters.json", chars)
        chs += [
            {"id": cid, "number": cnum, "order": corder, "story": "测试篇", "kind": "side", "title_zh": "测试·新章", "title_en": "Fixture Trial", "status": "cleared", "objective_zh": "击败测试头目", "turns": 5, "turns_source": "fixture", "play_time": "00:05.00", "survivors": 2, "party_total": 3, "permanent_losses": ["fixture_lost"], "formal_time_magic_used": 1, "formal_time_magic_limit": 5, "formal_ledger_note": "fixture", "report_html": None, "report_md": None, "highlights": None, "mvp": "测试新兵", "mvp_basis": "fixture MVP 理由", "best_support": "测试辅助", "best_support_basis_zh": "fixture 辅助理由", "best_decision": "fixture 最佳决策", "biggest_mistake": "fixture 最大失误", "luckiest": "fixture 幸运事件", "notes": "fixture cleared", "summary_zh": "fixture 新通关结果摘要。", "prebattle_plan_zh": ["fixture 战前计划：先处理枪兵"], "deployment_zh": "fixture 部署：测试新兵左路", "key_decisions": [{"turn": 1, "decision_zh": "fixture 事前决策", "rationale_zh": "fixture 当时依据", "expected_zh": "fixture 预期", "outcome_zh": "fixture 实际结果"}], "plan_vs_result_zh": "fixture 计划与实际一致", "growth_and_resources_zh": "fixture 测试新兵 Lv1→2；伤药 3→2", "story_summary_zh": "fixture 剧情总结（虚构隔离测试）", "postbattle_review_zh": "fixture 战后复盘：结束回合检查生效", "next_chapter_plan_zh": "fixture 下一章计划：保存阵亡者教训"},
            {"id": iid, "number": enum, "order": iorder, "story": "测试篇", "kind": "main", "title_zh": "测试·续章", "title_en": "Fixture Next", "status": "in_progress", "objective_zh": "测试进行中目标", "turns": 2, "play_time": None, "survivors": None, "party_total": 2, "permanent_losses": [], "formal_time_magic_used": None, "formal_time_magic_limit": 5, "report_html": None, "report_md": None, "highlights": None, "notes": "fixture in progress"},
        ]
        dump(D / "chapters.json", chs)
        # timelines for new chapters + a branch with parent for new cleared chapter
        tls["timelines"] += [
            {"id": f"{cid}-old", "chapter_id": cid, "label_zh": "fixture 旧线", "status": "abandoned", "parent_id": None, "trigger_event_id": None, "rollback_turn": None, "rollback_checkpoint": None, "summary_zh": "fixture 旧线", "source": "fixture", "confidence": "fixture"},
            {"id": f"{cid}-final", "chapter_id": cid, "label_zh": "fixture 最终线", "status": "final", "parent_id": f"{cid}-old", "trigger_event_id": "tm-fixture-01", "rollback_turn": 3, "rollback_checkpoint": rollback_save_rel, "summary_zh": "fixture 最终线", "source": "fixture", "confidence": "fixture"},
            {"id": f"{iid}-live", "chapter_id": iid, "label_zh": "fixture 进行线", "status": "active", "parent_id": None, "trigger_event_id": None, "rollback_turn": None, "rollback_checkpoint": None, "summary_zh": "fixture live", "source": "fixture", "confidence": "fixture"},
        ]
        dump(D / "timelines.json", tls)
        # formal time magic for new chapter
        tm["formal_events"].append({"id": "tm-fixture-01", "chapter_id": cid, "turn": 3, "phase": "enemy_phase", "character_id": "fixture_ally", "fate": "reloaded", "cause_zh": "fixture 阵亡→回档", "checkpoint": rollback_save_rel, "replan_zh": "fixture 新方案", "outcome_zh": "fixture 成功", "counted_formal": True, "timeline_id": f"{cid}-final", "evidence": {"save": rollback_save_rel}, "source": "fixture", "confidence": "fixture", "note_zh": "fixture"})
        tm["chapters_summary"].append({"chapter_id": cid, "used": 1, "limit": tm["limit_per_chapter"], "remaining": tm["limit_per_chapter"] - 1, "closed": True})
        tm["chapters_summary"].append({"chapter_id": iid, "used": 0, "limit": tm["limit_per_chapter"], "remaining": tm["limit_per_chapter"], "closed": False})
        tm["permanent_losses"].append({"id": "loss-fixture-01", "chapter_id": cid, "character_id": "fixture_lost", "turn": 4, "cause_zh": "fixture 被集火阵亡", "later_note_zh": "fixture 接受永久损失"})
        tm["formal_total"] += 1
        tm["ordinary_undo"]["count"] = 1
        tm["ordinary_undo"]["categories"].append({"id": "undo-fixture", "label_zh": "fixture 普通悔棋", "examples": [{"chapter_id": cid, "description_zh": "fixture 菜单误触后读回", "evidence": ["fixture"], "confidence": "fixture"}], "note_zh": "fixture 非正式时间魔法"})
        dump(D / "time_magic.json", tm)
        # events
        base = {"phase": "player_phase", "timeline_id": f"{cid}-final", "source": "fixture", "confidence": "fixture", "verified": "fixture", "evidence": {}}
        evs += [
            {**base, "id": "ev-fixture-recruit", "chapter_id": cid, "turn": 1, "type": "recruit", "title_zh": "测试新兵加入", "summary_zh": "fixture 新角色加入记录", "actor_ids": ["fixture_ally"], "target": None},
            {**base, "id": "ev-fixture-enemy", "chapter_id": cid, "turn": 2, "type": "enemy_defeated", "title_zh": "击破普通测试枪兵", "summary_zh": "fixture 普通敌兵击破（不是 Boss 伤害）", "actor_ids": ["fixture_ally"], "target": "测试枪兵", "target_kind": "generic_enemy"},
            {**base, "id": "ev-fixture-boss", "chapter_id": cid, "turn": 4, "type": "boss_defeated", "title_zh": "击破测试头目", "summary_zh": "fixture Boss 击破", "actor_ids": ["fixture_ally"], "target": "fixture_boss"},
            {**base, "id": "ev-fixture-perm", "chapter_id": cid, "turn": 4, "type": "permanent_death", "title_zh": "测试阵亡者永久阵亡", "summary_zh": "fixture 永久损失事件", "actor_ids": ["fixture_lost"], "target": None},
            {**base, "id": "tm-fixture-01", "chapter_id": cid, "turn": 3, "phase": "enemy_phase", "type": "time_magic_reload", "title_zh": "正式时间魔法：fixture 回档", "summary_zh": "fixture 正式回档事件", "actor_ids": ["fixture_ally"], "target": None},
            {"phase": "player_phase", "timeline_id": f"{iid}-live", "source": "fixture", "confidence": "fixture", "verified": "fixture", "evidence": {}, "id": "ev-fixture-pause", "chapter_id": iid, "turn": 2, "type": "pause", "title_zh": "fixture 暂停在续章 Turn2", "summary_zh": "fixture 进行中暂停", "actor_ids": [], "target": None},
        ]
        (D / "events.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in evs) + "\n", encoding="utf-8")
        # current state: active in new in-progress chapter, arbitrary party/enemy numbers
        rp = current_save_rel
        cur.update({"mode": "active", "status_label": "进行中 · fixture 非实时快照", "is_live": False, "chapter_id": iid, "chapter_title_zh": "测试·续章", "turn": 2, "phase": "player_phase_mid_turn", "recovery_point": rp, "recovery_point_sha256": sha(T / rp), "recovery_timeline_id": f"{iid}-live", "timeline_id": f"{iid}-live", "observed_at": "2026-12-21T12:00:00+08:00", "updated_at": "2026-12-21T12:00:00+08:00", "progress_zh": "fixture 正在测试 · 新进行章 Turn2", "party": [
            {"character_id": "fixture_ally", "name_zh": "测试新兵", "pos": [2, 2], "hp": 15, "max_hp": 20, "level": 2, "exp": 50, "acted": False, "class_zh": "剑士"},
            {"character_id": "eliwood", "name_zh": "艾利乌德", "pos": [1, 2], "hp": 18, "max_hp": 18, "level": 1, "exp": 0, "acted": True, "class_zh": "领主"},
        ], "enemy_scanned_count": 3, "enemy_inferred_remaining": 2, "enemies_remaining": 2, "enemy_hud_left_ocr": 4, "enemy_positions": [[5, 5, 20], [6, 5, 18], [7, 5, 19]], "enemy_boss": {"character_id": "fixture_boss", "name_zh": "测试头目", "pos": [7, 5], "hp": 19}, "next_actions_zh": ["fixture next action 1", "fixture next action 2"], "uncertainties": ["fixture uncertainty"], "enemy_count_note_zh": "fixture: scanned 3, inferred 2, HUD OCR 4 (unverified)"})
        dump(D / "current_state.json", cur)
        # derived indexes + metrics from scratch; metrics are auto-synced, not hand-edited
        for cmd in (["tools/archive.py", "collect-screens"], ["tools/archive.py", "index-saves"], ["tools/archive.py", "sync-metrics"], ["tools/archive.py", "validate-data"], ["tools/build_archive.py"], ["tools/archive.py", "validate-site"]):
            res = run(cmd, T)
            if res.returncode != 0:
                raise AssertionError(f"fixture step failed: {' '.join(cmd)}\n{res.stdout[-3000:]}\n{res.stderr[-2000:]}")
        cls.fixture_info = {"cid": cid, "iid": iid, "cnum": cnum, "enum": enum, "current_save": current_save_rel, "rollback_save": rollback_save_rel}

    def test_fixture_build_contains_dynamic_new_content(self):
        info = self.fixture_info; T = self.T
        idx = (T / "index.html").read_text(encoding="utf-8")
        for needle in ("测试·新章", "测试·续章", "测试新兵", "进行中 · fixture 非实时快照"):
            self.assertIn(needle, idx, needle)
        self.assertIn("非实时", idx)
        # latest cleared is the NEW fixture chapter, not ch13/ch14
        self.assertIn(f"chapters/{info['cid']}.html", idx)
        self.assertIn("最近通关", idx)
        self.assertIn("测试·新章", idx)
        # new character page + avatar fallback + evaluation history + snapshot sorted newest first (not array first)
        ct = (T / "characters/fixture_ally.html").read_text(encoding="utf-8")
        self.assertIn("测试新兵", ct)
        self.assertIn("fixture 新评价", ct)
        self.assertIn("fixture 培养计划", ct)
        self.assertIn("最新可靠快照", ct)
        self.assertIn("等级 / EXP", ct)
        self.assertIn("HP 15/20", ct)
        # snapshot table: newest observed_at must be rendered before the older snapshot,
        # even though the array stores the older one first
        newer_label = f"第{info['enum']}章 Turn2（最新）"
        older_label = f"第{info['cnum']}章 通关时"
        self.assertLess(ct.index(newer_label), ct.index(older_label))
        self.assertIn("2 / 50", ct)
        # new cleared chapter dossier includes new structured plan/decision/review fields
        ch = (T / f"chapters/{info['cid']}.html").read_text(encoding="utf-8")
        for phrase in ("fixture 战前计划", "fixture 事前决策", "fixture 当时依据", "fixture 实际结果", "fixture 剧情总结", "fixture 计划与实际一致", "fixture 下一章计划", "fixture 战后复盘"):
            self.assertIn(phrase, ch, phrase)
        self.assertIn("fixture 新通关结果摘要", ch)
        # side chapter: actual number '15x', stable id gaiden15x, order n must stay separate
        self.assertIn(f"外传 · 第{info['cnum']}章", ch)
        self.assertIn("统一章节档案", ch)
        self.assertNotIn("旧版完整战报（HTML）→", ch)
        # cleared chapter without report_html is still valid: unified dossier IS the formal report
        rp = (T / "reports/index.html").read_text(encoding="utf-8")
        self.assertIn("以统一章节档案为正式战报（无旧式 HTML）", rp)
        self.assertIn("测试·新章", rp)
        # actual number / id / order are separate fields
        fchs = load("chapters.json", T / "data")
        fc = next(c for c in fchs if c["id"] == info["cid"])
        fi = next(c for c in fchs if c["id"] == info["iid"])
        self.assertEqual(fc["number"], info["cnum"])
        self.assertEqual(fi["number"], info["enum"])
        self.assertNotEqual(fc["id"], fc["number"])
        self.assertLess(fc["order"], fi["order"])
        # special-number save mapped via number->id; screenshot dir chapter15x mapped by heuristic (no highlights field)
        fsi = load("saves_index.json", T / "data")
        s1 = next(e for e in fsi["entries"] if e["path"] == info["rollback_save"])
        self.assertEqual(s1["chapter_id"], info["cid"])
        self.assertEqual(s1["turn"], 3)
        s2 = next(e for e in fsi["entries"] if e["path"] == info["current_save"])
        self.assertEqual(s2["chapter_id"], info["iid"])
        self.assertEqual(s2["status"], "current")
        self.assertEqual(s2["timeline_id"], f"{info['iid']}-live")
        # new event + new timeline + new screenshot appear in generated pages
        self.assertIn("击破普通测试枪兵", (T / "chronicle.html").read_text(encoding="utf-8"))
        tm = (T / "time-magic.html").read_text(encoding="utf-8")
        self.assertIn(f"{info['cid']}-old", tm)
        self.assertIn(f"{info['cid']}-final", tm)
        self.assertIn("fixture 普通悔棋", tm)
        gal = (T / "gallery.html").read_text(encoding="utf-8")
        self.assertIn("fixture_clear.png", gal)
        # new character join/death + permanent loss + formal magic total render dynamically
        self.assertIn("永久损失", idx)
        self.assertIn("测试阵亡者", (T / "time-magic.html").read_text(encoding="utf-8"))
        self.assertIn("测试阵亡者", (T / f"characters/{'fixture_lost'}.html").read_text(encoding="utf-8"))
        # lab includes timeline & ordinary undo fixture data
        lab = (T / "lab.html").read_text(encoding="utf-8")
        self.assertIn("fixture 普通悔棋", lab)
        self.assertIn("测试·新章", lab)

    def test_fixture_modes_active_paused_cleared_unknown(self):
        T = self.T; D = T / "data"; info = self.fixture_info
        original = load("current_state.json", D)
        try:
            for mode, label, chap in (
                ("active", "进行中 · fixture 非实时快照", info["iid"]),
                ("paused", "已暂停 · fixture 非实时快照", info["iid"]),
                ("cleared", "已通关 · fixture 非实时快照", info["cid"]),
                ("unknown", "未知 · fixture 等待核对", info["iid"]),
            ):
                cur = json.loads(json.dumps(original))
                cur.update({"mode": mode, "status_label": label, "chapter_id": chap, "chapter_title_zh": next(c["title_zh"] for c in load("chapters.json", D) if c["id"] == chap), "is_live": False, "observed_at": "2026-12-21T12:30:00+08:00"})
                if mode == "cleared":
                    cur["recovery_point"] = info["rollback_save"]
                    cur["recovery_point_sha256"] = sha(T / cur["recovery_point"])
                    cur["recovery_timeline_id"] = f"{info['cid']}-final"; cur["timeline_id"] = f"{info['cid']}-final"
                dump(D / "current_state.json", cur)
                # recovery sha changes only for cleared; saves_index current entry needs regeneration for that mode
                res = run(["tools/archive.py", "index-saves"], T)
                self.assertEqual(res.returncode, 0, res.stderr)
                for cmd in (["tools/archive.py", "validate-data"], ["tools/build_archive.py"], ["tools/archive.py", "validate-site"]):
                    r = run(cmd, T)
                    self.assertEqual(r.returncode, 0, f"{mode} {cmd}\n{r.stdout[-2500:]}\n{r.stderr[-1000:]}")
                idx = (T / "index.html").read_text(encoding="utf-8")
                self.assertIn(label, idx, mode)
                self.assertIn("非实时", idx)
                self.assertIn("is_live=false", idx)
            # restore active for later tests
        finally:
            dump(D / "current_state.json", original)
            run(["tools/archive.py", "index-saves"], T)
            run(["tools/build_archive.py"], T)

    def test_fixture_build_does_not_touch_saves_or_real_repo(self):
        info = self.fixture_info; T = self.T
        protected = [T / info["current_save"], T / info["rollback_save"]]
        before = {p.name: sha(p) for p in protected}
        r = run(["tools/build_archive.py"], T)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(before, {p.name: sha(p) for p in protected})
        # real repo data untouched by isolated fixture
        for p_s, h in self.real_guard.items():
            self.assertEqual(sha(p_s), h, f"real repo changed: {p_s}")
        # resume entry in fixture should verify hash and never load without --user-approved
        r = run(["tools/resume.py", "--check"], T)
        self.assertEqual(r.returncode, 0, r.stdout[-1200:] + r.stderr[-600:])
        self.assertIn("校验：PASS", r.stdout)
        r = run(["tools/resume.py", "--load"], T)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("--user-approved", r.stdout + r.stderr)

    def test_fixture_experience_lookup_no_decision_and_log(self):
        T = self.T; D = T / "data"; info = self.fixture_info
        iid = info["iid"]
        base_log = ["--scene", "low_hp", "--chapter", iid, "--turn", "2", "--log", "--returned", "EXP-003,EXP-005,EXP-011"]
        usage = D / "experience_usage.jsonl"

        def rows():
            return [json.loads(l) for l in usage.read_text(encoding="utf-8").splitlines() if l.strip()] if usage.exists() else []

        def log(extra, expect_ok=True):
            before = len(rows())
            r = run(["tools/experience_lookup.py"] + base_log + extra, T)
            if expect_ok:
                self.assertEqual(r.returncode, 0, r.stdout[-1200:] + r.stderr[-800:])
                self.assertEqual(len(rows()), before + 1)
                return rows()[-1]
            self.assertNotEqual(r.returncode, 0, f"expected failure for {extra}; out={r.stdout[-500:]} err={r.stderr[-500:]}")
            self.assertEqual(len(rows()), before, f"failed log must not append: {extra}")
            return (r.stdout + r.stderr)

        # retrieval-only: JSON output is pure JSON, no usage log writes
        r = run(["tools/experience_lookup.py", "--scene", "boss_high_def", "--tag", "高防", "--chapter", info["cid"], "--json"], T)
        self.assertEqual(r.returncode, 0, r.stderr)
        obj = json.loads(r.stdout)
        self.assertTrue(any(x["id"] == "EXP-002" for x in obj["returned"]))
        self.assertEqual(len(rows()), 0)
        r = run(["tools/experience_lookup.py", "--scene", "end_turn", "--chapter", iid], T)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("不替 AI 做决定", r.stdout)
        self.assertEqual(len(rows()), 0)
        self.assertEqual(len(rows()), 0)

        # --adopted enum values + --adopted-ids / implicit adoption / default unknown
        rec = log(["--applicable", "EXP-005,EXP-011", "--adopted", "adopted", "--adopted-ids", "EXP-005", "--outcome", "success", "--result", "fixture 退回安全格", "--error-category", "none"])
        self.assertEqual(rec["adopted"], "adopted")
        self.assertEqual(rec["adopted_ids"], ["EXP-005"])
        self.assertEqual(rec["applicable_ids"], ["EXP-005", "EXP-011"])
        self.assertEqual(rec["returned_ids"], ["EXP-003", "EXP-005", "EXP-011"])
        self.assertEqual(rec["tool_role"], "retrieval_and_logging_only")
        # current chapter auto-links current timeline + current recovery save
        self.assertEqual(rec["timeline_id"], f"{iid}-live")
        self.assertIsNotNone(rec["save_id"])
        self.assertEqual(rec["trigger_event_id"], None)
        self.assertEqual(rec["recovery_point"], None)

        rec = log(["--applicable", "EXP-005,EXP-011", "--adopted", "partially_adopted", "--adopted-ids", "EXP-005,EXP-011", "--outcome", "partial"])
        self.assertEqual(rec["adopted"], "partially_adopted")
        self.assertEqual(rec["adopted_ids"], ["EXP-005", "EXP-011"])

        rec = log(["--applicable", "EXP-005", "--adopted", "rejected", "--outcome", "unknown"])
        self.assertEqual(rec["adopted"], "rejected")
        self.assertEqual(rec["adopted_ids"], [])

        rec = log(["--adopted", "not_applicable", "--outcome", "not_applicable"])
        self.assertEqual(rec["adopted"], "not_applicable")
        self.assertEqual(rec["applicable_ids"], [])
        self.assertEqual(rec["adopted_ids"], [])

        rec = log(["--applicable", "EXP-005", "--adopted", "unknown", "--outcome", "unknown"])
        self.assertEqual(rec["adopted"], "unknown")
        self.assertEqual(rec["adopted_ids"], [])

        # implicit: --adopted-ids without --adopted becomes adopted
        rec = log(["--applicable", "EXP-005", "--adopted-ids", "EXP-005", "--outcome", "success"])
        self.assertEqual(rec["adopted"], "adopted")
        self.assertEqual(rec["adopted_ids"], ["EXP-005"])

        # legacy shorthand --adopted EXP-ID (with applicable) remains supported
        rec = log(["--applicable", "EXP-005", "--adopted", "EXP-005", "--outcome", "success"])
        self.assertEqual(rec["adopted"], "adopted")
        self.assertEqual(rec["adopted_ids"], ["EXP-005"])

        # no adoption fields at all -> unknown, no adopted IDs
        rec = log([])
        self.assertEqual(rec["adopted"], "unknown")
        self.assertEqual(rec["adopted_ids"], [])

        # lightweight default: omit --returned; use this query's results + auto current timeline/save
        r = run(["tools/experience_lookup.py", "--scene", "end_turn", "--chapter", iid, "--log", "--outcome", "unknown"], T)
        self.assertEqual(r.returncode, 0, r.stdout[-800:] + r.stderr[-500:])
        rec = rows()[-1]
        self.assertIn("EXP-005", rec["returned_ids"])
        self.assertEqual(rec["applicable_ids"], [])
        self.assertEqual(rec["adopted"], "unknown")
        self.assertEqual(rec["timeline_id"], f"{iid}-live")
        self.assertIsNotNone(rec["save_id"])

        # explicit stable references: timeline + trigger event + current save + recovery point
        si = load("saves_index.json", D)
        cur_save = next(e for e in si["entries"] if e["status"] == "current")
        rec = log(["--applicable", "EXP-005", "--adopted", "adopted", "--adopted-ids", "EXP-005", "--outcome", "success",
                   "--timeline", f"{iid}-live", "--event", "ev-fixture-pause", "--save-id", cur_save["id"], "--recovery-point", cur_save["path"]])
        self.assertEqual(rec["timeline_id"], f"{iid}-live")
        self.assertEqual(rec["trigger_event_id"], "ev-fixture-pause")
        self.assertEqual(rec["save_id"], cur_save["id"])
        self.assertEqual(rec["recovery_point"], cur_save["path"])

        # ---- invalid adopted/id subset logic must not append ----
        bad_cases = [
            (["--adopted", "bogus"], "adopted 必须是"),
            (["--applicable", "EXP-005", "--adopted", "bogus"], "adopted 必须是"),
            (["--returned", "EXP-005", "--applicable", "EXP-011"], "applicable 必须是 returned 的子集"),
            (["--applicable", "EXP-005", "--adopted", "adopted", "--adopted-ids", "EXP-011"], "adopted-ids 必须是 applicable 的子集"),
            (["--applicable", "EXP-005", "--adopted", "adopted"], "需要 --adopted-ids"),
            (["--applicable", "EXP-005", "--adopted", "partially_adopted"], "需要 --adopted-ids"),
            (["--applicable", "EXP-005", "--adopted", "rejected", "--adopted-ids", "EXP-005"], "不能传 --adopted-ids"),
            (["--applicable", "EXP-005", "--adopted", "unknown", "--adopted-ids", "EXP-005"], "不能传 --adopted-ids"),
            (["--applicable", "EXP-005", "--adopted", "not_applicable"], "applicable 必须为空"),
            (["--applicable", "EXP-999", "--adopted", "unknown"], "未知经验 ID"),
            (["--returned", "EXP-999", "--adopted", "unknown"], "未知经验 ID"),
            (["--adopted-ids", "EXP-999", "--applicable", "EXP-005"], "未知经验 ID"),
            (["--timeline", "no-such-timeline", "--adopted", "unknown"], "timeline 不存在"),
            (["--timeline", f"{info['cid']}-final", "--adopted", "unknown"], "不一致"),
            (["--event", "ev-fixture-boss", "--adopted", "unknown"], "不一致"),
            (["--event", "ev-does-not-exist", "--adopted", "unknown"], "event 不存在"),
            (["--save-id", "save-does-not-exist", "--adopted", "unknown"], "save-id 不存在"),
            (["--recovery-point", "saves/states/no-such.sav", "--adopted", "unknown"], "recovery-point 文件不存在"),
            (["--error-category", "made_up_error"], "error-category"),
            (["--outcome", "made_up_outcome"], "outcome"),
        ]
        for extra, msg in bad_cases:
            out = log(extra, expect_ok=False)
            # --returned in extra overrides base; "--applicable EXP-005" without returned is subset of base returned
            self.assertIn(msg, out, f"extra={extra} output={out}")

        # all valid records pass source validation
        r = run(["tools/archive.py", "validate-data"], T)
        self.assertEqual(r.returncode, 0, r.stdout[-2500:] + r.stderr[-1000:])

        # corrupted usage log must be caught by reference/logic validation
        good_text = usage.read_text(encoding="utf-8")
        try:
            bad = dict(json.loads(good_text.splitlines()[0]))
            bad["id"] = "use-bad-logic-001"
            bad["returned_ids"] = ["EXP-005"]; bad["applicable_ids"] = ["EXP-011"]; bad["adopted_ids"] = []
            usage.write_text(good_text + json.dumps(bad, ensure_ascii=False) + "\n", encoding="utf-8")
            r = run(["tools/archive.py", "validate-data"], T)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("applicable_ids must be subset of returned_ids", r.stdout + r.stderr)
            bad2 = dict(json.loads(good_text.splitlines()[0]))
            bad2["id"] = "use-bad-ref-001"; bad2["timeline_id"] = "no-such-timeline"; bad2["adopted_ids"] = []; bad2["adopted"] = "unknown"
            usage.write_text(good_text + json.dumps(bad2, ensure_ascii=False) + "\n", encoding="utf-8")
            r = run(["tools/archive.py", "validate-data"], T)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("unknown timeline_id", r.stdout + r.stderr)
        finally:
            usage.write_text(good_text, encoding="utf-8")

        # builder surfaces usage log + explicit refs after rebuild
        r = run(["tools/build_archive.py"], T); self.assertEqual(r.returncode, 0, r.stderr)
        exp_page = (T / "experiences.html").read_text(encoding="utf-8")
        self.assertIn("fixture 退回安全格", exp_page)
        self.assertIn("use-", exp_page)
        self.assertIn(f"{iid}-live", exp_page)


    def test_fixture_reference_integrity_negative(self):
        """Trigger events, event timelines, current save timeline and recovery hash are cross-checked."""
        T = self.T; D = T / "data"; info = self.fixture_info
        cid, iid = info["cid"], info["iid"]
        bak = {name: (D / name).read_text(encoding="utf-8") for name in ("events.jsonl", "timelines.json", "saves_index.json", "current_state.json")}
        try:
            # 1) branch trigger event must belong to that timeline/chapter
            tls = load("timelines.json", D)
            t = next(x for x in tls["timelines"] if x["id"] == f"{cid}-final")
            t["trigger_event_id"] = "ev-fixture-pause"  # belongs to iid-live / iid
            dump(D / "timelines.json", tls)
            r = run(["tools/archive.py", "validate-data"], T)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("trigger event", r.stdout + r.stderr)
            (D / "timelines.json").write_text(bak["timelines.json"], encoding="utf-8")

            # 2) event timeline must match event chapter
            evs = [json.loads(l) for l in bak["events.jsonl"].splitlines() if l.strip()]
            ev = next(e for e in evs if e["id"] == "ev-fixture-pause")
            ev["timeline_id"] = f"{cid}-final"
            (D / "events.jsonl").write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in evs) + "\n", encoding="utf-8")
            r = run(["tools/archive.py", "validate-data"], T)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("timeline/chapter mismatch", r.stdout + r.stderr)
            (D / "events.jsonl").write_text(bak["events.jsonl"], encoding="utf-8")

            # 3) current save timeline must match current_state.recovery_timeline_id
            si = load("saves_index.json", D)
            cur_save = next(e for e in si["entries"] if e["status"] == "current")
            cur_save["timeline_id"] = "main"
            dump(D / "saves_index.json", si)
            r = run(["tools/archive.py", "validate-data"], T)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("current save timeline_id", r.stdout + r.stderr)
            (D / "saves_index.json").write_text(bak["saves_index.json"], encoding="utf-8")

            # 4) recovery point hash mismatch must fail (resume --check also fails)
            cur = load("current_state.json", D)
            cur["recovery_point_sha256"] = "0" * 64
            dump(D / "current_state.json", cur)
            r = run(["tools/archive.py", "validate-data"], T)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("recovery SHA-256", r.stdout + r.stderr)
            r = run(["tools/resume.py", "--check"], T)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("FAIL", r.stdout)
        finally:
            for name, text in bak.items():
                (D / name).write_text(text, encoding="utf-8")
        r = run(["tools/archive.py", "validate-data"], T)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-1000:])
if __name__ == "__main__":
    unittest.main()
