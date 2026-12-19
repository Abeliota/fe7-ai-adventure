"""Regression tests for FE7-AI-Adventure's structured archive (stdlib only).

Run: python -m unittest discover -s tests -v
The test suite never sends input to mGBA and never writes to saves/.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "tools"))


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ArchiveTests(unittest.TestCase):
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

    # ---- P0 data layer ----
    def test_manifest_version_and_hashes(self):
        m = load("manifest.json")
        self.assertEqual(m["schema_version"], "2.0.0")
        self.assertGreaterEqual(m["counts"]["pages"], 26)
        self.assertIn("source_data", m)
        for name, info in m["source_data"].items():
            p = DATA / name
            self.assertTrue(p.exists(), name)
            self.assertEqual(sha(p), info["sha256"], name)

    def test_chapter_ids_order_and_status(self):
        ids = [c["id"] for c in self.chapters]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual([c["order"] for c in self.chapters], list(range(15)))
        self.assertEqual(self.chapters[-1]["id"], "ch14")
        self.assertEqual(self.chapters[-1]["status"], "in_progress")
        self.assertEqual(sum(1 for c in self.chapters if c["status"] == "cleared"), 14)

    def test_cleared_chapter_evidence_files_exist(self):
        for c in self.chapters:
            if c["status"] == "cleared":
                for k in ("report_html", "report_md", "highlights"):
                    self.assertTrue(c.get(k), f"{c['id']} missing {k}")
                    self.assertTrue((ROOT / c[k]).exists(), c[k])
                self.assertTrue((ROOT / f"chapters/{c['id']}.html").exists())

    def test_unknown_time_magic_is_null_not_zero(self):
        for c in self.chapters:
            if c["order"] <= 7:
                self.assertIsNone(c["formal_time_magic_used"], f"early chapter {c['id']} must stay unknown/null")
        self.assertIsNone(self.metrics["game_progress"]["ordinary_undo_count"])

    def test_time_magic_ledger_is_consistent(self):
        tm = self.tm
        formal = [x for x in tm["formal_events"] if x["counted_formal"]]
        self.assertEqual(len(formal), 10)
        self.assertEqual(tm["formal_total"], 10)
        for s in tm["chapters_summary"]:
            self.assertEqual(sum(1 for x in formal if x["chapter_id"] == s["chapter_id"]), s["used"], s["chapter_id"])
            self.assertEqual(s["remaining"], 5 - s["used"])
            self.assertLessEqual(s["used"], 5)
            self.assertEqual(self.chapter_by[s["chapter_id"]]["formal_time_magic_used"], s["used"])
        by = {x["id"]: x for x in formal}
        self.assertEqual(by["tm-ch08-01"]["character_id"], "kent")
        self.assertEqual(by["tm-ch08-02"]["character_id"], "serra")
        self.assertEqual(by["tm-ch12-01"]["character_id"], "bartre")
        self.assertEqual(by["tm-ch13-01"]["character_id"], "rebecca")
        self.assertEqual(len(tm["permanent_losses"]), 1)
        self.assertEqual(tm["permanent_losses"][0]["character_id"], "serra")
        self.assertEqual(tm["permanent_losses"][0]["turn"], 79)

    def test_ch8_three_reloads_but_two_formal(self):
        self.assertEqual(self.chapter_by["ch08"]["formal_time_magic_used"], 2)
        self.assertIn("3 次读档", self.chapter_by["ch08"]["formal_ledger_note"])
        self.assertTrue(any(x["id"] == "undo-risk" for x in self.tm["ordinary_undo"]["categories"]))
        self.assertEqual(self.tm["chapters_summary"][0]["used"], 2)

    def test_current_state_paused_and_recovery(self):
        cur = self.cur
        self.assertFalse(cur["is_live"])
        self.assertEqual(cur["mode"], "paused")
        self.assertEqual(cur["chapter_id"], "ch14")
        self.assertEqual(cur["turn"], 1)
        self.assertIn("recovery_point", cur)
        rp = ROOT / cur["recovery_point"]
        self.assertTrue(rp.exists() and rp.stat().st_size > 0)
        self.assertIn("ch14_08_t1_mid_stopped", cur["recovery_point"])
        self.assertNotIn("t1_start", cur["recovery_point"])
        self.assertEqual(len(cur["party"]), 11)
        self.assertEqual(cur["enemies_remaining"], 16)
        self.assertIn("14,1", cur["progress_zh"])
        self.assertTrue(any(p["character_id"] == "marcus" and p["acted"] is True for p in cur["party"]))
        self.assertTrue(any(p["character_id"] == "dorcas" and p["acted"] is None for p in cur["party"]))
        for p in cur["party"]:
            self.assertIn(p["character_id"], self.char_by)
            self.assertGreater(p["hp"], 0)
            self.assertLessEqual(p["hp"], p["max_hp"])

    def test_everything_not_live_clarity(self):
        idx = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("非实时", idx)
        self.assertIn("暂停", idx)
        self.assertIn("is_live=false", idx)
        self.assertNotIn("正在直播", idx)

    def test_characters_unique_and_story_status(self):
        ids = [c["id"] for c in self.chars]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 30)
        self.assertEqual(self.char_by["serra"]["role"], "playable")
        self.assertIn("琳篇", self.char_by["serra"]["stories"])
        self.assertIn("艾利乌德篇", self.char_by["serra"]["stories"])
        self.assertIn("永久阵亡", self.char_by["serra"]["status_note_zh"])
        self.assertIn("未在艾利乌德篇", self.char_by["kent"]["status_note_zh"])
        self.assertNotEqual(self.char_by["kent"]["current_status"], "dead")
        self.assertEqual(self.char_by["hector"]["name_en"], "Hector")
        self.assertEqual(self.char_by["matthew"]["name_en"], "Matthew")

    def test_snapshots_do_not_overwrite_history(self):
        hector = self.char_by["hector"]
        ch13 = [s for s in hector["snapshots"] if s["chapter_id"] == "ch13"]
        ch14 = [s for s in hector["snapshots"] if s["chapter_id"] == "ch14"]
        self.assertTrue(ch13 and ch14)
        self.assertEqual(ch13[0]["hp"], 1)
        self.assertEqual(ch14[0]["hp"], 20)
        self.assertEqual(len({s["label_zh"] for s in hector["snapshots"]}), len(hector["snapshots"]))

    # ---- events / experiences ----
    def test_events_unique_and_semantic(self):
        ids = [e["id"] for e in self.events]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(self.events), 40)
        for e in self.events:
            for k in ("chapter_id", "turn", "phase", "timeline_id", "type", "title_zh", "summary_zh", "source", "confidence"):
                self.assertIn(k, e, e.get("id"))
            self.assertIn(e["chapter_id"], self.chapter_by)
            if e.get("actor_ids"):
                for a in e["actor_ids"]:
                    self.assertIn(a, self.char_by, f"{e['id']} actor {a}")
        # exact identity of a few important semantics
        by = {e["id"]: e for e in self.events}
        self.assertEqual(by["ev-ch13-10"]["type"], "boss_counter_kill")
        self.assertEqual(by["ev-ch10-01"]["type"], "permanent_death")
        self.assertEqual(by["ev-ch14-03"]["type"], "pause")
        self.assertIn("ch14-live", by["ev-ch14-03"]["timeline_id"])

    def test_events_mention_old_timeline(self):
        timelines = {e["timeline_id"] for e in self.events}
        self.assertIn("ch08-retry-final", timelines)
        self.assertIn("ch10-final", timelines)
        self.assertIn("ch13-final", timelines)

    def test_experiences_structured(self):
        ids = [x["id"] for x in self.exps]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 15)
        cats = {"game_mechanic", "general_tactic", "map_specific", "operation", "hypothesis", "meta"}
        for x in self.exps:
            for k in ("id", "title_zh", "category", "statement_zh", "trigger_zh", "source_chapter_ids", "evidence", "confidence", "verification", "applications", "violations"):
                self.assertIn(k, x, x.get("id"))
            self.assertIn(x["category"], cats)
            for cid in x["source_chapter_ids"]:
                self.assertIn(cid, self.chapter_by)
        # application + violation loop is actually populated
        self.assertTrue(any(x.get("applications") for x in self.exps))
        self.assertTrue(any(x.get("violations") for x in self.exps))
        # high-Def Boies lesson is present and points to ch13 evidence
        exp2 = next(x for x in self.exps if x["id"] == "EXP-002")
        self.assertIn("ch13", exp2["source_chapter_ids"])
        self.assertIn("ch13_01_guy_zero_damage.png", " ".join(exp2["evidence"]))

    # ---- screenshots ----
    def test_screenshots_normalized_files_exist(self):
        ids = [s["id"] for s in self.shots]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(self.shots), 100)
        self.assertEqual({s["schema_source"] for s in self.shots}, {"items", "images"})
        for s in self.shots:
            self.assertTrue((ROOT / s["file"]).exists(), s["file"])
            self.assertIn(s["chapter_id"], self.chapter_by)
            for c in s.get("character_ids", []):
                self.assertIn(c, self.char_by, f"{s['id']} {c}")
        # both old (items) and new (images) schemas have been normalised
        self.assertTrue(any(s["highlight_set"] == "prologue" and s["schema_source"] == "items" for s in self.shots))
        self.assertTrue(any(s["highlight_set"] == "chapter13" and s["schema_source"] == "images" for s in self.shots))
        self.assertTrue(any(s["timeline_id"] == "ch08-old" for s in self.shots))
        self.assertTrue(any(s["category"] == "通关" for s in self.shots))
        self.assertTrue(any(s["category"] == "Boss击破" for s in self.shots))

    # ---- saves ----
    def test_saves_index_integrity(self):
        si = self.saves
        self.assertEqual(si["current_recovery"], self.cur["recovery_point"])
        self.assertGreaterEqual(len(si["entries"]), 900)
        for e in si["entries"]:
            self.assertEqual(len(e["sha256"]), 64)
            self.assertTrue((ROOT / e["path"]).exists(), e["path"])
            self.assertIn(e["status"], ("current", "historical", "superseded"))
            self.assertIn(e["purpose"], ("current_recovery", "preparation", "chapter_clear_or_end", "key_event", "turn_start", "checkpoint"))
            self.assertIsInstance(e["tracked"], bool)
        current = [e for e in si["entries"] if e["status"] == "current"]
        self.assertEqual(len(current), 1)
        self.assertEqual(current[0]["path"], self.cur["recovery_point"])
        self.assertGreaterEqual(len(si["duplicate_groups"]), 1)
        self.assertGreaterEqual(si["summary"]["unique_sha256"], 900)

    def test_saves_duplicate_groups_are_not_deleted(self):
        for g in self.saves["duplicate_groups"]:
            for sid in g["ids"]:
                e = next(x for x in self.saves["entries"] if x["id"] == sid)
                self.assertTrue((ROOT / e["path"]).exists())

    # ---- pages ----
    def test_generated_pages_exist_and_links_valid(self):
        pages = ["index.html", "campaign.html", "characters.html", "chronicle.html", "time-magic.html",
                 "experiences.html", "lab.html", "gallery.html", "saves.html", "lore.html", "reports/index.html"] + [f"chapters/{c['id']}.html" for c in self.chapters]
        for pn in pages:
            p = ROOT / pn
            self.assertTrue(p.exists() and p.stat().st_size > 1000, pn)
            t = p.read_text(encoding="utf-8")
            for href in re.findall(r'(?:href|src)="([^"#]+)"', t):
                if href.startswith(("http://", "https://", "mailto:", "data:", "javascript:")):
                    continue
                self.assertTrue((p.parent / href).resolve().exists(), f"broken link in {pn}: {href}")
        self.assertTrue((ROOT / "archive/handcrafted_index_through_ch13.html").exists())
        self.assertIn("<base href=\"../\">", (ROOT / "archive/handcrafted_index_through_ch13.html").read_text(encoding="utf-8"))

    def test_homepage_no_markdown_reports(self):
        idx = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r'href="reports/[^"]+\.md"', idx))
        self.assertIn("campaign.html", idx)
        self.assertIn("characters.html", idx)
        self.assertIn("time-magic.html", idx)
        self.assertIn("experiences.html", idx)
        self.assertIn("lab.html", idx)
        self.assertIn("gallery.html", idx)
        self.assertIn("saves.html", idx)
        self.assertIn("chapters/ch14.html", idx)

    def test_chapter_dossiers_contain_unified_sections(self):
        for c in self.chapters:
            t = (ROOT / f"chapters/{c['id']}.html").read_text(encoding="utf-8")
            for phrase in ("章节档案", "战前计划", "战斗经过与关键事件", "关键行动与真实截图", "失败、阵亡与时间魔法", "角色成长及资源变化", "MVP、决策与复盘", "存档与证据链接"):
                self.assertIn(phrase, t, f"{c['id']} missing {phrase}")
        # a cleared chapter with rich data includes its evidence links
        t13 = (ROOT / "chapters/ch13.html").read_text(encoding="utf-8")
        self.assertIn("reports/chapter13.html", t13)
        self.assertIn("赫克托尔", t13)
        self.assertIn("博伊斯", t13)

    # ---- privacy / old-doc preservation ----
    def test_privacy_account_path_removed(self):
        for rel in ("README.md", "memory/efficiency_report.md", "memory/session_resume.md", "tools/session_metrics.py"):
            t = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
            self.assertNotIn("C:\\Users\\78637", t, rel)
        self.assertIn("Path.home()", (ROOT / "tools/session_metrics.py").read_text(encoding="utf-8"))
        for p in list(ROOT.glob("*.md")) + list((ROOT / "memory").glob("*.md")) + list((ROOT / "tools").glob("*.py")):
            t = p.read_text(encoding="utf-8", errors="ignore")
            self.assertNotRegex(t, r"(?i)(api[_-]?key|secret|password)\s*[:=]\s*['\"][^'\"]{8,}")

    def test_legacy_docs_kept_but_marked(self):
        for rel, mark in (("memory/session_resume.md", "历史文档 · 已过期"),
                          ("memory/characters.md", "历史角色档案"),
                          ("memory/game_progress.md", "历史进度日志")):
            t = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn(mark, t)
            self.assertIn("data/", t)
        # old content is still there, not replaced/deleted
        self.assertIn("Chapter 8", (ROOT / "memory/session_resume.md").read_text(encoding="utf-8"))
        self.assertIn("Kent", (ROOT / "memory/characters.md").read_text(encoding="utf-8"))

    def test_audit_has_known_findings(self):
        ids = [a["id"] for a in self.audit]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 12)
        for a in self.audit:
            for k in ("id", "severity", "title", "evidence", "impact", "status"):
                self.assertIn(k, a)
        self.assertTrue(any("第8章" in a["title"] and a["status"] == "documented" for a in self.audit))
        self.assertTrue(any("隐私" in a["title"] or "绝对路径" in a["title"] for a in self.audit))

    def test_lore_only_observed_scope(self):
        self.assertTrue(self.lore["scope_note_zh"].startswith("仅收录"))
        place_names = {p["name_zh"] for p in self.lore["places"]}
        self.assertIn("拉乌斯", place_names)
        self.assertIn("黑之牙", place_names)
        self.assertFalse(any("第15章" in q.get("context_zh", "") for q in self.lore["quotes"]))
        self.assertTrue(all(q["chapter_id"] in self.chapter_by for q in self.lore["quotes"]))

    def test_metrics_are_truthful(self):
        gp = self.metrics["game_progress"]
        self.assertEqual(gp["chapters_cleared"], 14)
        self.assertEqual(gp["chapters_in_progress"], 1)
        self.assertEqual(gp["final_permanent_losses"], 1)
        self.assertEqual(gp["formal_time_magic_total"], 10)
        self.assertIsNone(gp["ordinary_undo_count"])
        a = self.metrics["ai_efficiency_snapshot"]
        self.assertNotIn("log", a)  # local absolute path removed
        tu = a["token_usage_provider_verbatim"]
        for k in ("inputTokens", "cacheReadTokens", "outputTokens", "totalTokens"):
            self.assertIn(k, tu)
        self.assertGreater(tu["totalTokens"], tu["inputTokens"])  # total includes cache + output
        self.assertIn("不是实时", self.metrics["ai_efficiency_snapshot"]["notes"][0] + " ".join(self.metrics["ai_efficiency_snapshot"]["notes"]))

    # ---- safety / idempotence ----
    def test_validate_cli_passes(self):
        res = subprocess.run([sys.executable, str(ROOT / "tools/archive.py"), "validate"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(res.returncode, 0, res.stdout[-2500:] + res.stderr[-1000:])
        self.assertIn("ARCHIVE VALIDATION PASSED", res.stdout)

    def test_build_does_not_touch_saves(self):
        import build_archive
        protected = [ROOT / self.cur["recovery_point"], ROOT / "saves/gba/FE7.sav"]
        before = {p.name: sha(p) for p in protected if p.exists()}
        mtimes = {p.name: p.stat().st_mtime_ns for p in protected if p.exists()}
        build_archive.main()
        after = {p.name: sha(p) for p in protected if p.exists()}
        after_m = {p.name: p.stat().st_mtime_ns for p in protected if p.exists()}
        self.assertEqual(before, after)
        self.assertEqual(mtimes, after_m)

    def test_build_idempotent_counts(self):
        import build_archive
        before = {n: load(n)["count"] for n in ("screenshots.json",)}
        build_archive.main()
        after = {n: load(n)["count"] for n in ("screenshots.json",)}
        self.assertEqual(before, after)
        # building pages should not duplicate events or alter event count
        self.assertEqual(len(self.events), 41)


if __name__ == "__main__":
    unittest.main()
