#!/usr/bin/env python3
"""Small regression/accuracy set for fe7vision's screen classifier.

Cases are real screenshots saved from this prologue session, each hand-labelled
from what was visibly on screen at capture time. It is not a held-out dataset;
it is a guard against regressions in the 240x160 UI heuristics.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import fe7vision as v

OBS = ROOT / "screenshots" / "observations"

CASES = [
    ("prologue_03", "dialogue"),
    ("prologue_04b", "dialogue"),
    ("prologue_05b", "dialogue"),
    ("prologue_map_start", "map"),
    ("prologue_after_select", "map"),
    ("prologue_select_lyn", "dialogue"),
    ("prologue_turn2_range", "dialogue"),
    ("prologue_attack_menu", "dialogue"),
    ("prologue_attack_target", "inventory"),       # weapon selection reuses item-panel layout
    ("prologue_battle_forecast", "battle_forecast"),
    ("prologue_battle_start", "battle_animation"),
    ("prologue_battle_resolve", "dialogue"),
    ("prologue_after_victory", "dialogue"),
    ("prologue_inventory", "inventory"),
    ("prologue_vuln_selected", "inventory"),
    ("prologue_vuln_used", "inventory"),
    ("prologue_item_instruction", "dialogue"),
    ("prologue_item_menu", "dialogue"),
    ("prologue_before_second_bandit", "map"),
    ("prologue_forecast_second_enemy", "battle_forecast"),
    ("prologue_healed", "phase_banner"),
    ("prologue_target_highlight", "menu"),
    ("prologue_wait_choice", "menu"),
    ("story_begins2", "chapter_title"),
    ("main_menu", "main_menu"),
    ("name_keyboard", "character_setup"),
    ("confirm_tactician", "character_setup"),
]


def main():
    ok = 0
    rows = []
    for name, expected in CASES:
        p = OBS / f"{name}.png"
        if not p.exists():
            rows.append({"case": name, "expected": expected, "got": "MISSING", "ok": False})
            continue
        st = v.analyze_screenshot(p)
        good = st["screen_type"] == expected
        ok += int(good)
        rows.append({"case": name, "expected": expected, "got": st["screen_type"], "ok": good})
    result = {"total": len(CASES), "correct": ok, "accuracy": round(ok / len(CASES), 3), "rows": rows,
              "note": "In-sample regression set of real screenshots; labels are based on visible screen type at capture."}
    out = ROOT / "memory" / "screen_classifier_benchmark.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"total": len(CASES), "correct": ok, "accuracy": result["accuracy"],
                      "failures": [r for r in rows if not r["ok"]]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
