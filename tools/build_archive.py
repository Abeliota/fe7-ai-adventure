#!/usr/bin/env python3
"""Generate the FE7-AI-Adventure archive (2.1) from data/*.json.

All game-dependent values (current chapter, mode, counts, latest clear, hero,
team, enemy numbers, formal magic totals, losses) come from data. Nothing
here assumes Chapter 14 / paused / 11 units / 16 enemies / 10 rewinds.

Writes root pages, chapters/*.html, characters/*.html, journal/*.html.
Reads only data/, highlights, avatars, journal md, assets. Never writes saves.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
JOURNAL_DIR = ROOT / "journal"
TZ = timezone(timedelta(hours=8))
SCHEMA_VERSION = "2.1.0"
GENERATED = datetime.now(TZ).replace(microsecond=0).isoformat()


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def e(v):
    return html.escape("" if v is None else str(v), quote=True)


def tag(text, cls=""):
    return f'<span class="tag {e(cls)}">{e(text)}</span>'


def fmt_unknown(v):
    return '<span class="small">未知 / 未记录</span>' if v in (None, "") else e(v)


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


# ---------------------- global data (all dynamic) ----------------------
CH = load("chapters.json")
CH_BY = {c["id"]: c for c in CH}
CUR = load("current_state.json")
CUR_CH = CH_BY.get(CUR["chapter_id"], CH[-1])
TM = load("time_magic.json")
CHARS_DOC = load("characters.json")
CHARS = CHARS_DOC["characters"]
CHAR_BY = {c["id"]: c for c in CHARS}
EXPS_DOC = load("experiences.json")
EXPS_LIST = EXPS_DOC["experiences"]
EXPS_BY = {x["id"]: x for x in EXPS_LIST}
EVENTS = [json.loads(l) for l in (DATA / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
SHOTS = load("screenshots.json")["images"]
SAVES = load("saves_index.json")
METRICS = load("metrics.json")
AUDIT = load("audit_findings.json")["findings"]
LORE = load("lore.json")
TIMELINES = load("timelines.json")["timelines"]
TL_BY = {t["id"]: t for t in TIMELINES}
AVATARS = load("avatars.json")["avatars"] if (DATA / "avatars.json").exists() else []
AVATAR_BY = {a["character_id"]: a for a in AVATARS}
USAGE_PATH = DATA / "experience_usage.jsonl"
USAGE = [json.loads(l) for l in USAGE_PATH.read_text(encoding="utf-8").splitlines() if l.strip()] if USAGE_PATH.exists() else []

CLEARED = [c for c in CH if c["status"] == "cleared"]
IN_PROGRESS = [c for c in CH if c["status"] == "in_progress"]
LATEST = CLEARED[-1] if CLEARED else (CH[-1] if CH else None)
PARTY_IDS = {p["character_id"] for p in CUR.get("party", [])}
EVENT_TYPES = {
    "time_magic_reload": "正式时间魔法", "boss_breakthrough": "关键击破", "boss_defeated": "Boss 击破",
    "boss_damage": "Boss 伤害", "boss_counter_kill": "反击收尾", "objective_complete": "目标完成",
    "side_chapter_missed": "战略失利", "permanent_death": "永久阵亡", "recruit": "角色加入",
    "level_up": "升级", "promotion": "转职", "forecast_scouted": "预测侦察", "rescue_drop": "救援/放下",
    "item_use": "道具", "item_get": "获得道具", "rescue_save": "救援保命", "chapter_start": "章节开始",
    "pause": "暂停", "enemy_defeated": "击破敌方单位", "enemy_defeated_by_counter": "反击击破",
    "feedback": "反馈", "visit_village": "访问村庄", "reward": "奖励", "note": "备注",
    "battle_exchange": "战斗经过", "npc_lost": "友方NPC失去", "reinforcements": "敌方增援",
}
STATUS_LABEL = {"cleared": "已通关", "in_progress": "进行中", "unknown": "未知", "abandoned": "已放弃", "planned": "计划中"}
CAT_LABEL = {"通关": "通关", "升级": "升级", "救援": "救援", "角色加入": "角色加入", "Boss击破": "Boss 击破", "濒死": "濒死", "战斗预测": "战斗预测", "剧情/战场": "剧情 / 战场"}
MODE_LABEL = {"paused": "已暂停", "active": "进行中", "playing": "进行中", "in_progress": "进行中", "cleared": "已通关", "unknown": "未知"}
LEGACY_PAGE = "archive/handcrafted_index_through_ch13.html"


def _readme_status_links():
    return "[冒险档案馆首页](https://abeliota.github.io/fe7-ai-adventure/) · [战役卷宗](https://abeliota.github.io/fe7-ai-adventure/campaign.html) · [英雄名册](https://abeliota.github.io/fe7-ai-adventure/characters.html) · [时间魔法](https://abeliota.github.io/fe7-ai-adventure/time-magic.html) · [经验库](https://abeliota.github.io/fe7-ai-adventure/experiences.html) · [AI 观察室](https://abeliota.github.io/fe7-ai-adventure/lab.html) · [截图画廊](https://abeliota.github.io/fe7-ai-adventure/gallery.html) · [存档档案](https://abeliota.github.io/fe7-ai-adventure/saves.html)"


# ---------------------- shared helpers ----------------------
def page(title, active, body, base="", desc=""):
    nav = [("index.html", "首页"), ("campaign.html", "战役卷宗"), ("characters.html", "英雄名册"),
           ("chronicle.html", "冒险编年史"), ("time-magic.html", "时间魔法"), ("experiences.html", "经验库"),
           ("lab.html", "观察室"), ("gallery.html", "截图画廊"), ("saves.html", "存档档案"), ("lore.html", "剧情百科")]
    links = "".join(f'<a class="{"on" if f == active else ""}" href="{base}{f}">{e(n)}</a>' for f, n in nav)
    desc = desc or "军师 Mark 的《火焰纹章：烈火之剑》冒险档案馆：真实游玩、真实失败、可追溯的战报与经验。"
    cur_label = CUR.get("status_label") or MODE_LABEL.get(CUR.get("mode"), "未知")
    ch_label = chapter_display(CUR_CH)
    legacy = f' · <a href="{base}{LEGACY_PAGE}">旧版手工长卷（历史版本）</a>' if (ROOT / LEGACY_PAGE).exists() else ""
    body = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · 军师 Mark 的战地手记</title>
<meta name="description" content="{e(desc)}">
<meta name="generator" content="tools/build_archive.py; schema {SCHEMA_VERSION}">
<link rel="stylesheet" href="{base}assets/archive.css">
<script defer src="{base}assets/archive.js"></script>
</head><body>
<div class="topline"><div class="wrap"><span><span class="dot"></span><b>FIELD LOG / {ch_label}</b> · 利基亚 · 2026.12</span><span>由 data/ 自动生成 · 非实时直播 · 最近观测 {e(CUR["observed_at"])}</span></div></div>
<div class="wrap">
<nav class="nav"><a class="brand" href="{base}index.html"><span class="seal">军师<br>手记</span><span><strong>烈火之剑 · 冒险档案馆</strong><small>Mark's Tactician Field Archive</small></span></a><div class="navlinks">{links}</div></nav>
{body}
</div>
<footer class="foot"><div class="wrap"><div>火焰纹章：烈火之剑 · 军师 Mark 的战地手记 · 冒险档案馆 2.1<br>原始截图来自真实 mGBA 运行画面；数据缺失标为“未知”，不补造历史。静态档案非实时直播。</div><div class="backtop">生成时间 {e(GENERATED)}<br><a href="{base}reports/index.html">战报档案</a> · <a href="{base}journal/index.html">战地日记</a>{(' · <a href="'+base+'README.md">README</a>') if (ROOT / "README.md").exists() else ''}{legacy}</div></div></footer>
</body></html>'''
    return body


def avatar_src(ch, base=""):
    a = AVATAR_BY.get(ch["id"])
    return f'{base}{a["file"]}' if a else None


def avatar_img(ch, base="", cls="avatar"):
    src = avatar_src(ch, base)
    if src:
        return f'<img class="{cls}" src="{e(src)}" alt="{e(ch["name_zh"])} 的真实 GBA 头像" loading="lazy">'
    return f'<span class="{cls} avatar-fallback" aria-label="暂无头像">{e(ch["name_zh"][:1])}</span>'


def snapshots_sorted(ch):
    """Sort by reliable observation time; never assume array order is newest.

    Observed-at (if recorded) wins; otherwise chapter order + turn is the
    ordering basis (clearly labelled in UI as not an exact timestamp).
    """
    def key(s):
        cid = s.get("chapter_id")
        order = CH_BY.get(cid, {}).get("order", 999)
        return (1 if s.get("observed_at") else 0, s.get("observed_at") or "", order, s.get("turn") or 0, s.get("label_zh") or "")
    return sorted(ch.get("snapshots", []), key=key, reverse=True)


def latest_snapshot(ch):
    snaps = snapshots_sorted(ch)
    return snaps[0] if snaps else None


def chapter_number(c):
    """Actual chapter number (e.g. '0', '7', '13x', '16') — independent of id and order."""
    n = c.get("number")
    return str(n) if n not in (None, "") else str(c.get("order", "?"))


def chapter_display(c):
    """Display label derived from the actual number, not from sort order or ID."""
    n = chapter_number(c)
    if c.get("kind") == "prologue" or n in ("0", "序章"):
        return "序章"
    side = c.get("kind") in ("side", "gaiden") or bool(re.search(r"[a-z]", n, re.I))
    return ("外传 · " if side else "") + f"第{n}章"


def event_type_label(t):
    return EVENT_TYPES.get(t, t)


def event_anchor(x):
    return f'time-magic.html#tl-{e(x.get("timeline_id"))}'


def quote_text(q):
    """Prefer the Chinese translation; strip outer quote marks to avoid double quotes in UI."""
    return (q.get("translation_zh") or q.get("text_zh") or "").strip().strip('“”"')


def hero_quote():
    latest_id = LATEST["id"] if LATEST else None
    quotes = sorted(LORE.get("quotes", []), key=lambda q: 0 if q.get("chapter_id") == latest_id else 1)
    if not quotes:
        return ""
    q = quotes[0]
    speaker = CHAR_BY.get(q.get("speaker"), {}).get("name_zh", q.get("speaker", ""))
    ch = CH_BY.get(q.get("chapter_id"), {})
    txt = quote_text(q)
    return f'<blockquote class="quote">“{e(txt)}”<small>{e(speaker)} · {e(ch.get("title_zh", ""))} · 中文译文（英文原句见剧情百科）</small></blockquote>'


def highlight_for(ch):
    """Pick the best real screenshot for a chapter, or None if it has none."""
    if not ch:
        return None
    shots = [s for s in SHOTS if s["chapter_id"] == ch["id"]]
    if not shots:
        return None
    # prefer screenshots of the timeline currently being played (e.g. a replay/redo)
    cur_tl = CUR.get("recovery_timeline_id") or CUR.get("timeline_id")
    if cur_tl:
        for s in reversed(shots):
            if s.get("timeline_id") == cur_tl:
                return s
    # prefer combat forecast / boss / clear shots, else first real shot
    for cat in ("战斗预测", "Boss击破", "通关", "升级", "剧情/战场"):
        for s in shots:
            if s.get("category") == cat:
                return s
    return shots[0]


def latest_highlight():
    return highlight_for(LATEST)


# ---------------------- index ----------------------
def build_index():
    cur_label = CUR.get("status_label") or MODE_LABEL.get(CUR.get("mode"), "未知")
    ev_sorted = sorted(EVENTS, key=lambda x: (CH_BY.get(x["chapter_id"], {}).get("order", 999), x.get("turn") or 0))
    recent_events = ev_sorted[-6:][::-1]
    team = "".join(
        f'<a class="chip" href="characters/{e(p["character_id"])}.html">{e(p["name_zh"])} <span class="small">{e(p.get("pos"))} · HP{p.get("hp")}/{p.get("max_hp")}</span></a>'
        for p in CUR.get("party", []))
    latest_shots = [s for s in SHOTS if LATEST and s["chapter_id"] == LATEST["id"]]
    pinned = latest_shots[:5]
    shots_html = "".join(
        f'<figure class="shot"><a href="{e(s["file"])}"><img src="{e(s["file"])}" alt="{e(s["caption_zh"][:80])}" loading="lazy"></a><figcaption>{e(s["caption_zh"])}</figcaption></figure>'
        for s in pinned)
    cur_shots = [s for s in SHOTS if CUR_CH and s["chapter_id"] == CUR_CH["id"]]
    cur_shots_html = "".join(
        f'<figure class="shot"><a href="{e(s["file"])}"><img src="{e(s["file"])}" alt="{e(s["caption_zh"][:80])}" loading="lazy"></a><figcaption>{e(s["caption_zh"])}</figcaption></figure>'
        for s in cur_shots[:4])
    cur_shots_section = ""
    if cur_shots_html:
        cur_shots_section = f'''<section class="section"><div class="section-head"><div><div class="label">05B / CURRENT CHAPTER SHOTS</div><h2><em>05B</em>当前进行中 · {e(chapter_display(CUR_CH))} {e(CUR_CH["title_zh"])}截图</h2></div><a href="chapters/{e(CUR_CH["id"])}.html">当前章节档案 →</a></div>
<div class="gallery">{cur_shots_html}</div></section>
'''
    recent_ev_html = "".join(
        f'<div class="ev"><div class="when">{e(CH_BY[x["chapter_id"]]["title_zh"])} · {("第"+str(x["turn"])+"回合") if x.get("turn") else "回合未知"} · {e(event_type_label(x["type"]))}</div><div class="what">{e(x["title_zh"])}</div><p>{e(x["summary_zh"])}</p><div class="meta"><a href="{event_anchor(x)}">时间线：{e(x.get("timeline_id"))}</a></div></div>'
        for x in recent_events)
    # The hero follows the chapter being played right now. Only when the
    # in-progress chapter has no real screenshot yet do we fall back to the
    # most recently cleared chapter.
    cur_hero_shot = highlight_for(CUR_CH)
    hero_ch = CUR_CH if cur_hero_shot else LATEST
    hero_shot = cur_hero_shot or latest_highlight()
    if hero_shot:
        hero_panel = f'<div class="hero-panel"><a href="chapters/{e(hero_ch["id"])}.html"><img src="{e(hero_shot["file"])}" alt="{e(hero_shot["caption_zh"][:100])}"></a><div class="cap"><strong>{e(chapter_display(hero_ch))} · {e(hero_ch["title_zh"])}。</strong> {e(hero_shot["caption_zh"])}</div></div>'
    else:
        hero_panel = '<div class="hero-panel"><div class="cap">暂无最新截图；等待真实游玩补充。</div></div>'

    latest_block = ""
    if LATEST:
        latest_block = f'''<div class="two-col"><div class="card"><div class="chips"><span class="chip ok">已通关</span>{(f'<span class="chip">第{LATEST["turns"]}回合 · {e(LATEST.get("objective_zh",""))}</span>') if LATEST.get("turns") is not None else ''}{(f'<span class="chip">{LATEST["survivors"]}/{LATEST["party_total"]}存活</span>') if LATEST.get("survivors") is not None else ''}{(f'<span class="chip">PLAY TIME {e(LATEST["play_time"])}</span>') if LATEST.get("play_time") else ''}{('<span class="chip hot">正式时间魔法 '+str(LATEST["formal_time_magic_used"])+'/'+str(TM.get("limit_per_chapter"))+'</span>') if LATEST.get("formal_time_magic_used") is not None else ''}</div><h3>{e(LATEST["title_zh"])} <span class="small">/ {e(LATEST["title_en"])}</span></h3><p>{fmt_unknown(LATEST.get("mvp"))}{("："+e(LATEST["mvp_basis"])) if LATEST.get("mvp_basis") else ""}</p><p>最大失误：{fmt_unknown(LATEST.get("biggest_mistake"))}</p><div class="buttons"><a class="btn primary" href="chapters/{e(LATEST["id"])}.html">阅读结构化章节档案 →</a>{('<a class="btn" href="'+e(LATEST["report_html"])+'">旧版完整战报（HTML）</a>') if LATEST.get("report_html") else ''}<a class="btn" href="time-magic.html">时间魔法档案</a></div></div>'''
    else:
        latest_block = '<div class="card">尚无已通关章节。</div>'
    latest_block += f'''<div class="side"><h3>下一次继续</h3><dl class="kv"><dt>状态</dt><dd>{e(cur_label)}</dd><dt>章节</dt><dd>{e(CUR_CH["title_zh"])} · 第{CUR["turn"]}回合 · {e(CUR.get("phase",""))}</dd><dt>恢复点</dt><dd><code>{e(CUR["recovery_point"])}</code><br><span class="small">恢复时优先加载它；不要用更早的起点重复已完成动作。</span></dd></dl><a class="btn primary" href="chapters/{e(CUR["chapter_id"])}.html">当前章节档案 →</a><div class="small" style="margin-top:8px">这是生成时保存的人工/只读确认状态；本页不会自动感知模拟器现状。非实时直播。</div></div></div>'''
    # dynamic honesty: nulls / unresolved findings
    unknown_bits = []
    null_formal = [c for c in CH if c.get("formal_time_magic_used") is None]
    if null_formal:
        unknown_bits.append(f"{len(null_formal)} 个早期章节的正式时间魔法无账本（<code>null</code>）")
    if TM.get("ordinary_undo", {}).get("count") is None:
        unknown_bits.append("普通悔棋全量为未知（只列有证据例子）")
    open_findings = [a for a in AUDIT if a.get("status") in ("open", "accepted_unknown")]
    if open_findings:
        unknown_bits.append("审计未决/接受未知项：" + "；".join(a["title"] for a in open_findings[:4]))
    honesty = "；".join(unknown_bits) if unknown_bits else "当前数据没有显式未知字段。"
    formal_cap = " · ".join(f"{c['title_zh']} {c['formal_time_magic_used']}/{TM.get('limit_per_chapter')}" for c in CH if c.get("formal_time_magic_used"))
    loss_text = "、".join(f"{CHAR_BY.get(x['character_id'],{}).get('name_zh',x['character_id'])}（{CH_BY[x['chapter_id']]['title_zh']} · 第{x['turn']}回合）" for x in TM.get("permanent_losses", [])) or "无记录"
    team_title = f'{CUR_CH["title_zh"]} · 当前队伍 {len(CUR.get("party", []))} 人'
    body = f'''
<header class="hero">
 <div>
  <div class="kicker">FE7 · 军师 Mark 的冒险档案馆 · 2.1</div>
  <h1>每一步都算过，<br><em>每一次失败也留下。</em></h1>
  <p class="lede">这里不是通关炫耀页，而是一座会随冒险自动演化的档案馆。{len(CLEARED)} 场已结束的战役、{len(TIMELINES)} 条有名字的时间线、{TM["formal_total"]} 次正式时间魔法、{len(CHARS)} 位已遇到的人物、以及 {len(SHOTS)} 张真实截图——全部由结构化数据生成。当前游戏在 <strong>{e(CUR_CH["title_zh"])}</strong> 的第 {CUR["turn"]} 回合，状态：<strong>{e(cur_label)}</strong>（非实时快照）。</p>
  {hero_quote()}
  <div class="buttons"><a class="btn primary" href="chapters/{e(CUR["chapter_id"])}.html">当前章节档案 →</a><a class="btn" href="campaign.html">战役卷宗</a>{('<a class="btn" href="chapters/'+e(LATEST["id"])+'.html">最近通关 · '+e(chapter_display(LATEST))+'</a>') if LATEST else ''}{('<a class="btn" href="'+LEGACY_PAGE+'">旧版手工长卷</a>') if (ROOT / LEGACY_PAGE).exists() else ''}</div>
  <div class="chips"><span class="chip hot">当前状态：{e(cur_label)}</span><span class="chip">恢复点 <code>{e(CUR["recovery_point"].split("/")[-1])}</code></span><span class="chip">is_live=false · 非实时</span></div>
 </div>
 {hero_panel}
</header>

<section class="section"><div class="section-head"><div><div class="label">00 / RIGHT NOW</div><h2><em>00</em>此刻的战况</h2></div><a href="saves.html">存档与技术档案 →</a></div>
<div class="alert {'red' if CUR.get('mode') == 'paused' else 'green'}"><strong>{e(cur_label)}，不是直播。</strong> 最近观测/保存时间：<b>{e(CUR["observed_at"])}</b>。{e(CUR.get("progress_zh", ""))}</div>
<div class="grid g4">
 <div class="stat green"><span class="num">{len(CLEARED)}</span><span class="cap">已通关章节<br>含序章</span></div>
 <div class="stat"><span class="num">{len(IN_PROGRESS)}</span><span class="cap">进行中章节<br>{e(CUR_CH["title_zh"])}</span></div>
 <div class="stat red"><span class="num">{len(TM.get("permanent_losses", []))}</span><span class="cap">最终线永久损失<br>{e(loss_text)}</span></div>
 <div class="stat"><span class="num">{TM["formal_total"]}</span><span class="cap">正式时间魔法累计<br>{e(formal_cap or "暂无")}</span></div>
 <div class="stat"><span class="num">{TM.get("ordinary_undo",{}).get("count") if TM.get("ordinary_undo",{}).get("count") is not None else "?"}</span><span class="cap">普通悔棋全量<br>未知时不填 0</span></div>
 <div class="stat"><span class="num">{len(EXPS_LIST)}</span><span class="cap">结构化经验<br>含应用/违反记录</span></div>
 <div class="stat"><span class="num">{len(SHOTS)}</span><span class="cap">精选真实截图<br>来自 highlights.json</span></div>
 <div class="stat"><span class="num">{len(CHARS)}</span><span class="cap">已遇到/已记录角色<br>不把未加入当阵亡</span></div>
</div></section>

<section class="section"><div class="section-head"><div><div class="label">01 / THE ARCHIVE</div><h2><em>01</em>档案馆入口</h2></div><span class="small">所有页面由同一份 data/ 生成</span></div>
<div class="grid g3">
 <a class="card" href="campaign.html"><div class="label">CAMPAIGN DOSSIERS</div><h3>战役卷宗</h3><p>{len(CH)} 个章节条目（{e(CH[0]["title_zh"])} 至 {e(CH[-1]["title_zh"])}）。筛选状态，看目标、回合、存活、永久损失与正式时间魔法；每章有统一结构化档案与旧战报全文。</p></a>
 <a class="card" href="characters.html"><div class="label">ROSTER &amp; GROWTH</div><h3>英雄名册</h3><p>当前 {len(CUR.get("party", []))} 人队伍、琳篇同伴与已遇敌方/NPC；点击进入独立角色详情页：真实头像、HP、属性、装备、成长曲线、贡献与评价历史。</p></a>
 <a class="card" href="chronicle.html"><div class="label">CHRONICLE</div><h3>冒险编年史</h3><p>{len(EVENTS)} 条语义事件：Boss/敌兵击破、角色加入、升级、救援、正式时间魔法、暂停与反馈。原始按键日志不混在这里。</p></a>
 <a class="card" href="time-magic.html"><div class="label">TIME MAGIC &amp; BRANCHES</div><h3>时间魔法与平行时间线</h3><p>{TM["formal_total"]} 次正式时间魔法逐条列出：谁阵亡、原因、回档点、新方案、结果与额度；时间线分支记录父线、触发、回溯点与状态；普通悔棋另列。</p></a>
 <a class="card" href="experiences.html"><div class="label">PROCEDURAL MEMORY</div><h3>军师的战术经验库</h3><p>{len(EXPS_LIST)} 条可追溯经验：先看预测、高防Boss破防、Rescue组合、低命中赌局、记账规则……支持场景检索，记录检索/适用/采用/结果。</p></a>
 <a class="card" href="lab.html"><div class="label">AI OBSERVATORY</div><h3>AI 成长与观察室</h3><p>回合、正式时间魔法、普通悔棋原因、经验应用/违反、等级与 EXP、Token/工具/运行时间——轻量离线图表，明确口径。</p></a>
 <a class="card" href="gallery.html"><div class="label">GALLERY</div><h3>精彩截图画廊</h3><p>{len(SHOTS)} 张真实 mGBA 截图；可按章节、类型、角色检索，保留旧线旧图。</p></a>
 <a class="card" href="saves.html"><div class="label">SAVES &amp; EVIDENCE</div><h3>存档与技术档案</h3><p>{SAVES["summary"]["total_files"]} 个状态/游戏内存档的 SHA-256 清单、用途与时间线；标注当前恢复点与重复组。只列清单，不搬移、不删除。</p></a>
 <a class="card" href="lore.html"><div class="label">LORE SO FAR</div><h3>剧情百科</h3><p>只收录已遇到/已读到的内容：地名、势力、术语、对白与人物关系；未来剧情与未确认信息不提前写入。</p></a>
</div></section>

<section class="section"><div class="section-head"><div><div class="label">02 / LAST CLEAR &amp; NEXT STEP</div><h2><em>02</em>最近通关与恢复点</h2></div>{('<a href="chapters/'+e(LATEST["id"])+'.html">'+e(chapter_display(LATEST))+'统一档案 →</a>') if LATEST else ''}</div>
{latest_block}</section>

<section class="section"><div class="section-head"><div><div class="label">03 / CURRENT PARTY</div><h2><em>03</em>{e(team_title)}</h2></div><a href="characters.html">英雄名册 →</a></div>
<div class="chips">{team}</div><p class="small">来自 <code>data/current_state.json</code>（当前快照）。HP 与等级/EXP 为真实记录；行动状态未知时保留未知，不强行写“已行动/未行动”。</p></section>

<section class="section"><div class="section-head"><div><div class="label">04 / RECENT EVENTS</div><h2><em>04</em>最近发生</h2></div><a href="chronicle.html">全部编年史 →</a></div>
<div class="timeline">{recent_ev_html}</div></section>

<section class="section"><div class="section-head"><div><div class="label">05 / PINNED SHOTS</div><h2><em>05</em>钉在战术板上的{e("最近通关 · " + chapter_display(LATEST) if LATEST else "最近截图")}</h2></div><a href="gallery.html">画廊 →</a></div>
<div class="gallery">{shots_html}</div></section>
{cur_shots_section}

<section class="section"><div class="section-head"><div><div class="label">06 / DATA HONESTY</div><h2><em>06</em>数据诚实声明</h2></div><a href="lab.html">观察室 →</a></div>
<div class="grid g3">
 <div class="card"><div class="label">WHAT IS KNOWN</div><h3>已确认</h3><p>通关章节的回合、PLAY TIME、最终存活、正式时间魔法、关键事件、真实截图与存档路径；当前队伍来自保存时快照。</p></div>
 <div class="card"><div class="label">WHAT IS UNKNOWN</div><h3>未知 / 缺失 · 不写成零</h3><p>{honesty}。这些字段在数据里为 <code>null</code> 或“未知”，不追溯补造。</p></div>
 <div class="card"><div class="label">HOW TO REBUILD</div><h3>数据校验与生成分离</h3><p><code>python tools/archive.py validate-data</code> → <code>python tools/build_archive.py</code> → <code>python tools/archive.py validate-site</code>。数据源：<code>data/*.json</code>；构建不改变存档。</p></div>
</div></section>

<section class="section"><div class="section-head"><div><div class="label">07 / JOURNAL &amp; WORKFLOW</div><h2><em>07</em>Mark 的日记与恢复入口</h2></div><a href="journal/index.html">战地日记索引 →</a></div>
<div class="grid g2"><a class="card" href="journal/index.html"><div class="label">FIRST-PERSON JOURNAL</div><h3>军师手记：故事与人物</h3><p>不是战报的复读机。这里写下 Mark 在战场边看到的人、犹豫和决定；每篇日记有独立网页，可离线阅读。</p></a><div class="card"><div class="label">ONE ENTRY POINT</div><h3>恢复与发布</h3><p>恢复只走 <code>python tools/resume.py --check</code> →（用户允许后续玩）<code>python tools/resume.py --load</code>。发布顺序：更新数据 → 采集索引 → validate-data → build → validate-site → tests → push。详见 <a href="README.md">README</a> 与 <a href="docs/AGENT_WORKFLOW.md">长期规范</a>。</p></div></div></section>
'''
    write("index.html", page("冒险档案馆", "index.html", body))


# ---------------------- campaign ----------------------
def build_campaign():
    cards = []
    for c in CH:
        cur = '<span class="chip hot">当前</span>' if c["id"] == CUR["chapter_id"] else ""
        cards.append(f'''<article class="card js-item" data-g-status="{e(c["status"])}" data-q="{e(c["title_zh"]+" "+c["title_en"]+" "+c["story"]+" "+c["objective_zh"])}">
<div class="chips">{tag(STATUS_LABEL.get(c["status"], c["status"]), c["status"])}{cur}<span class="chip ghost">{e(c["story"])}</span><span class="chip ghost">{e(chapter_display(c))}</span></div>
<h3>{e(c["title_zh"])}</h3><div class="small mono" style="margin-top:-4px">{e(c["title_en"])}</div>
<p>{e(c["objective_zh"])}</p><p class="small">{e(chapter_stats_line(c))}</p>
<div class="buttons"><a class="btn small primary" href="chapters/{e(c["id"])}.html">结构化章节档案 →</a>{('<a class="btn small" href="'+e(c["report_html"])+'">旧版战报</a>') if c.get("report_html") else ''}</div>
</article>''')
    body = f'''
<header class="hero" style="padding-bottom:18px"><div><div class="kicker">01 / CAMPAIGN DOSSIERS</div><h1>战役卷宗</h1><p class="lede">从 <b>{e(CH[0]["title_zh"])}</b> 到 <b>{e(CH[-1]["title_zh"])}</b>。共 <b>{len(CLEARED)}</b> 场已通关（含序章）、<b>{len(IN_PROGRESS)}</b> 场进行中；每章都有可检索的结构化档案，旧战报全文保留。</p><div class="alert">统计口径：<b>最终线</b> 的回合/存活/损失与 <b>正式时间魔法</b> 分开；部分早期章节没有正式账本，显示“未记录”，不是 0。已放弃时间线只在时间魔法页与旧战报中保留。</div></div></header>
<div class="filter-scope">
<div class="filters"><button class="btn js-filter on" data-group="status" data-val="">全部 {len(CH)}</button><button class="btn js-filter" data-group="status" data-val="cleared">已通关 {len(CLEARED)}</button><button class="btn js-filter" data-group="status" data-val="in_progress">进行中 {len(IN_PROGRESS)}</button><input class="js-search" type="search" placeholder="搜索章节名 / 英文名 / 目标…" aria-label="搜索章节"><span class="small js-count"></span></div>
<div class="grid g3">{''.join(cards)}</div></div>
'''
    write("campaign.html", page("战役卷宗", "campaign.html", body))


# ---------------------- chapter dossiers ----------------------
def _list_or_unknown(v, prefix=""):
    if v in (None, "", []):
        return '<span class="small">未记录（历史版本不追溯；第14章起新增字段）</span>'
    if isinstance(v, list):
        return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in v) + "</ul>"
    return f"<p>{e(v)}</p>"


def build_chapters():
    for idx, c in enumerate(CH):
        cid = c["id"]; evs = [x for x in EVENTS if x["chapter_id"] == cid]
        evs.sort(key=lambda x: (x.get("turn") or 0, x["id"]))
        shots = [s for s in SHOTS if s["chapter_id"] == cid]
        tme = [x for x in TM["formal_events"] if x["chapter_id"] == cid]
        losses = [x for x in TM["permanent_losses"] if x["chapter_id"] == cid]
        branches = [b for b in TM["branches"] if b["chapter_id"] == cid]
        related_exps = [x for x in EXPS_LIST if cid in x["source_chapter_ids"] or any(a["chapter_id"] == cid for a in x.get("applications", [])) or any(v["chapter_id"] == cid for v in x.get("violations", []))]
        tls = [t for t in TIMELINES if t["chapter_id"] == cid]
        snapchars = [(ch, s) for ch in CHARS for s in snapshots_sorted(ch) if s.get("chapter_id") == cid]
        c_saves = [s for s in SAVES["entries"] if s.get("chapter_id") == cid]
        if evs:
            evhtml = '<div class="timeline">' + "".join(
                f'<div class="ev"><div class="when">第{e(x.get("turn") or "?")}回合 · {e(x.get("phase") or "阶段未知")} · {e(x.get("timeline_id") or "时间线未知")} · {e(event_type_label(x["type"]))}</div><div class="what">{e(x["title_zh"])}</div><p>{e(x["summary_zh"])}</p><div class="meta">可信度：{e(x.get("confidence") or "未知")} · {e(x.get("verified") or "未标注")} · 时间线：<a href="../time-magic.html#tl-{e(x.get("timeline_id"))}">{e(x.get("timeline_id"))}</a></div></div>' for x in evs) + '</div>'
        else:
            evhtml = '<div class="alert">本章尚无结构化关键事件记录；请以统一章节档案与原始存档为准；旧版战报如有会另附链接。不凭空补写。</div>'
        if shots:
            shtml = '<div class="gallery">' + ''.join(f'<figure class="shot"><a href="../{e(s["file"])}"><img src="../{e(s["file"])}" alt="{e(s["caption_zh"][:90])}" loading="lazy"></a><figcaption>{e(s["caption_zh"])}</figcaption></figure>' for s in shots) + '</div>'
        else:
            shtml = '<div class="alert">本章暂无精选截图；原始观察帧只在本地 <code>screenshots/observations/</code>，未纳入仓库。</div>'
        tmhtml = ''
        if tme:
            tmhtml += ''.join(f'<div class="card"><div class="label">正式时间魔法 · {e(x["id"])}</div><h3>{e(x["cause_zh"])}</h3><p>回档点：<code>{e(x["checkpoint"])}</code></p><p>重排：{e(x["replan_zh"])}</p><p>结果：{e(x["outcome_zh"])}</p><p class="small">时间线：<a href="../time-magic.html#tl-{e(x.get("timeline_id"))}">{e(x.get("timeline_id"))}</a> · 置信度 {e(x["confidence"])} · {e(x["note_zh"] or "")}</p></div>' for x in tme)
        if losses:
            tmhtml += ''.join(f'<div class="card"><div class="label">永久损失 · {e(x["id"])}</div><h3>{e(CHAR_BY.get(x["character_id"],{}).get("name_zh", x["character_id"]))} · 第{x["turn"]}回合</h3><p>{e(x["cause_zh"])}</p><p class="small">{e(x.get("later_note_zh") or "")}</p></div>' for x in losses)
        if branches:
            tmhtml += ''.join(f'<div class="card"><div class="label">时间线 · {e(b["status"])}</div><h3>{e(b["label_zh"])}</h3><p>{e(b["summary_zh"])}</p></div>' for b in branches)
        if not tmhtml:
            tmhtml = '<div class="alert">本章没有正式时间魔法记录，也没有废弃时间线。</div>' if c["status"] == "cleared" and c.get("formal_time_magic_used") == 0 else '<div class="alert">本章的时间魔法尚未发生或未结构化记录。</div>'
        tlhtml = ''
        if tls:
            tlhtml = '<table><thead><tr><th>时间线 ID</th><th>状态</th><th>父线</th><th>触发事件</th><th>回溯回合</th><th>回溯检查点</th></tr></thead><tbody>' + ''.join(f'<tr id="tl-{e(t["id"])}"><td><code>{e(t["id"])}</code></td><td>{e(t["status"])}</td><td>{e(t.get("parent_id") or "—")}</td><td>{e(t.get("trigger_event_id") or "—")}</td><td>{e(t.get("rollback_turn") if t.get("rollback_turn") is not None else "—")}</td><td><code>{e(t.get("rollback_checkpoint") or "—")}</code></td></tr>' for t in tls) + '</tbody></table>'
        else:
            tlhtml = '<div class="alert">本章暂无登记的时间线记录。</div>'
        if snapchars:
            snhtml = '<div class="grid g3">' + ''.join(f'<div class="card"><div class="label">{e(s.get("label_zh") or "历史快照")}</div><h3>{e(ch["name_zh"])} <span class="small">{e(ch.get("class_zh"))}</span></h3><p>{e(s.get("hp"))}/{e(s.get("max_hp") or "?")} HP' + (f' · Lv.{e(s["level"])} EXP{e(s["exp"])}' if s.get("level") is not None else '') + (f' · 位置 ({e(s["pos"][0])},{e(s["pos"][1])})' if s.get("pos") else '') + f'</p><p class="small">{e(s.get("note_zh") or "")}</p></div>' for ch, s in snapchars) + '</div>'
        else:
            snhtml = '<div class="alert">本章没有结构化逐项属性快照。等级/HP等历史值可在英雄名册和旧战报中查看；缺失不等于零。</div>'
        exhtml = ''
        if related_exps:
            exhtml = '<ul>' + ''.join(f'<li><a href="../experiences.html#{e(x["id"])}">{e(x["id"])} · {e(x["title_zh"])}</a><br><span class="small">{e(x["statement_zh"])}</span></li>' for x in related_exps) + '</ul>'
        else:
            exhtml = '<div class="alert">本章尚未关联结构化经验；可在战报中阅读当时的教训。</div>'
        save_list = sorted(c_saves, key=lambda s: (0 if s["status"] == "current" else 1, s.get("turn") or 0, s["path"]))
        if save_list:
            sh = '<details open><summary>本章相关存档（' + str(len(save_list)) + ' 个，详见存档档案）</summary><table><thead><tr><th>路径</th><th>回合</th><th>用途</th><th>状态</th></tr></thead><tbody>' + ''.join(f'<tr><td><code>{e(s["path"].split("/")[-1])}</code></td><td>{e(s.get("turn") or "?")}</td><td>{e(s.get("purpose"))}</td><td>{e(s.get("status"))}</td></tr>' for s in save_list[:16]) + '</tbody></table>' + (f'<p class="small">另有 {len(save_list)-16} 个；完整索引见 <a href="../saves.html">存档档案</a>。</p>' if len(save_list) > 16 else '') + '</details>'
        else:
            sh = '<div class="alert">本章尚无已索引存档。</div>'
        prev = CH[idx-1] if idx > 0 else None; nxt = CH[idx+1] if idx + 1 < len(CH) else None
        pn = ''
        if prev: pn += f'<a href="{e(prev["id"])}.html">← 上一章：{e(prev["title_zh"])}</a> '
        if nxt: pn += f'<a href="{e(nxt["id"])}.html">下一章：{e(nxt["title_zh"])} →</a>'
        links = f'<div class="pathlinks">{pn}</div>'
        reportlink = f'<a class="btn primary" href="../{e(c["report_html"])}">旧版完整战报（HTML）→</a>' if c.get("report_html") else ''
        formal_note = '' if c.get("report_html") else '<div class="alert green"><strong>正式战报：</strong>本章以本页的自动生成「统一章节档案」作为正式战报；无旧式 HTML 全文，无需重复编写。若日后补写旧式叙事，可在 <code>chapters.json</code> 填 <code>report_html</code>，页面会自动出现链接。</div>'
        # new plan / review fields (from ch14 onward; historical unknown stays unknown)
        plan_html = _list_or_unknown(c.get("prebattle_plan_zh"))
        deploy_html = _list_or_unknown(c.get("deployment_zh"))
        compare_html = _list_or_unknown(c.get("plan_vs_result_zh"))
        decisions_html = ''
        kd = c.get("key_decisions") or []
        if kd:
            decisions_html = ''.join(f'<div class="card"><div class="label">第{e(x.get("turn","?"))}回合 · 事前记录</div><h3>{e(x.get("decision_zh",""))}</h3><p><b>当时依据：</b>{e(x.get("rationale_zh",""))}</p><p><b>预期：</b>{e(x.get("expected_zh",""))}</p><p class="small"><b>实际（事后）：</b>{e(x.get("outcome_zh") or "未记录")}</p></div>' for x in kd)
        else:
            decisions_html = '<div class="alert">尚未记录“战中关键决策”。从第14章起，在重要决策发生时写：当时依据 / 预期 / 事后实际；不与事后分析混写。</div>'
        post_html = _list_or_unknown(c.get("postbattle_review_zh"))
        growth_html = _list_or_unknown(c.get("growth_and_resources_zh"))
        story_html = _list_or_unknown(c.get("story_summary_zh"))
        nextplan_html = _list_or_unknown(c.get("next_chapter_plan_zh"))
        best_support = c.get("best_support") or "未记录"
        body = f'''
{links}
<header class="hero" style="padding-bottom:16px"><div>
<div class="kicker">CHAPTER DOSSIER · {e(chapter_display(c))} · {e(c["story"])}</div>
<h1>{e(c["title_zh"])}</h1><div class="mono small">{e(c["title_en"])}</div>
<div class="chips" style="margin-top:12px">{tag(STATUS_LABEL.get(c["status"], c["status"]), c["status"])}<span class="chip">{e(c["objective_zh"])}</span><span class="chip">统一模板 v2.1</span></div>
<p class="lede">{e(c.get("summary_zh") or "")}</p>
<div class="buttons">{reportlink}<a class="btn" href="../gallery.html">画廊（可筛选本章）</a><a class="btn" href="../campaign.html">返回战役卷宗</a><a class="btn" href="../experiences.html">经验库</a></div>
</div>
<div class="side"><div class="label">核心统计 / FINAL LINE</div><dl class="kv">
<dt>回合</dt><dd>{e(c.get("turns") if c.get("turns") is not None else "未知")}</dd>
<dt>PLAY TIME</dt><dd>{e(c.get("play_time") or "未知 / 未记录")}</dd>
<dt>存活</dt><dd>{(str(c["survivors"])+"/"+str(c["party_total"])) if c.get("survivors") is not None else "未知 / 未记录"}</dd>
<dt>永久损失</dt><dd>{e("、".join(CHAR_BY[x]["name_zh"] for x in c["permanent_losses"])) or "无"}</dd>
<dt>正式时间魔法</dt><dd>{fmt_formal(c.get("formal_time_magic_used"))}</dd>
<dt>记录时间</dt><dd>{e(GENERATED)} 生成</dd>
</dl></div></header>

<div class="toc"><a href="#sec1">① 章节档案</a><a href="#sec2">② 战前部署与计划</a><a href="#sec3">③ 战斗经过与决策</a><a href="#sec4">④ 真实截图</a><a href="#sec5">⑤ 失败与时间魔法</a><a href="#sec6">⑥ 成长与资源</a><a href="#sec7">⑦ 复盘与下一章</a><a href="#sec8">⑧ 证据与存档</a></div>

<section class="section" id="sec1"><div class="section-head"><div><div class="label">01 / DOSSIER</div><h2><em>①</em>章节档案</h2></div></div>
<table><tbody>
<tr><th>章节</th><td>{chapter_display(c)} · {e(c["title_zh"])} / {e(c["title_en"])}</td></tr>
<tr><th>篇章</th><td>{e(c["story"])}</td></tr>
<tr><th>胜利条件</th><td>{e(c["objective_zh"])}</td></tr>
<tr><th>通关结果</th><td>{e(chapter_stats_line(c))}</td></tr>
<tr><th>已知战场信息 / 记录注记</th><td>{fmt_unknown(c.get("notes"))}</td></tr>
<tr><th>剧情总结（已发生）</th><td>{story_html}</td></tr>
</tbody></table></section>

<section class="section" id="sec2"><div class="section-head"><div><div class="label">02 / BEFORE THE BATTLE</div><h2><em>②</em>战前部署与计划</h2></div><span class="small">事前记录，不用战后结果倒填</span></div>
<div class="grid g2"><div class="card"><div class="label">PRE-BATTLE PLAN</div><h3>战前计划</h3>{plan_html}</div><div class="card"><div class="label">DEPLOYMENT</div><h3>战前部署</h3>{deploy_html}</div></div>
<div class="card" style="margin-top:14px"><div class="label">PLAN vs RESULT</div><h3>计划与实际结果对照</h3>{compare_html}</div>
<p class="small">以上字段从第14章起在游玩中记录；旧章节没有可靠事前记录，保持“未记录”，不追溯补造。不能把事后分析伪装成战前计划。</p></section>

<section class="section" id="sec3"><div class="section-head"><div><div class="label">03 / WHAT HAPPENED</div><h2><em>③</em>战斗经过与战中关键决策</h2></div><span class="small">语义事件；原始按键日志不在此</span></div>
<div class="grid g2" style="margin-bottom:18px">{decisions_html}</div>{evhtml}</section>

<section class="section" id="sec4"><div class="section-head"><div><div class="label">04 / EVIDENCE IN PIXELS</div><h2><em>④</em>关键行动与真实截图</h2></div></div>{shtml}</section>

<section class="section" id="sec5"><div class="section-head"><div><div class="label">05 / DEATH, REWIND &amp; BRANCHES</div><h2><em>⑤</em>失败、阵亡与时间魔法</h2></div><a href="../time-magic.html">时间魔法档案 →</a></div>{tlhtml}<div class="grid g2" style="margin-top:14px">{tmhtml}</div></section>

<section class="section" id="sec6"><div class="section-head"><div><div class="label">06 / GROWTH &amp; RESOURCES</div><h2><em>⑥</em>角色成长及资源变化</h2></div><a href="../characters.html">英雄名册 →</a></div>{snhtml}
<div class="card" style="margin-top:14px"><div class="label">GROWTH &amp; RESOURCE NOTES</div><h3>成长与资源变化记录</h3>{growth_html}</div>
<div class="alert">逐项成长加点、道具消耗、装备耐久只有部分被记录；缺失即“未知”，本页不补造。新章节战前/战后通过正常界面采集。</div></section>

<section class="section" id="sec7"><div class="section-head"><div><div class="label">07 / REVIEW</div><h2><em>⑦</em>MVP、最佳辅助、失误与下一章</h2></div></div>
<div class="grid g2">
<div class="card"><div class="label">MVP · 主观评选</div><h3>{fmt_unknown(c.get("mvp"))}</h3><p>{fmt_unknown(c.get("mvp_basis"))}</p></div>
<div class="card"><div class="label">最佳辅助 · 主观评选</div><h3>{e(best_support)}</h3><p>{fmt_unknown(c.get("best_support_basis_zh"))}</p></div>
<div class="card"><div class="label">最佳决策</div><h3>—</h3><p>{fmt_unknown(c.get("best_decision"))}</p></div>
<div class="card"><div class="label">最大失误</div><h3>—</h3><p>{fmt_unknown(c.get("biggest_mistake"))}</p></div>
<div class="card"><div class="label">最幸运的瞬间</div><h3>—</h3><p>{fmt_unknown(c.get("luckiest"))}</p></div>
<div class="card"><div class="label">下一章计划</div><h3>—</h3>{nextplan_html}</div>
</div>
<h4>本章经验关联</h4>{exhtml}
<h4>战后复盘（事后分析）</h4>{post_html}
<p class="small">MVP/最佳辅助/最佳决策/最大失误/最幸运均由 AI 玩家主观评选，理由字段即评选依据；无记录时保留“未记录”。</p></section>

<section class="section" id="sec8"><div class="section-head"><div><div class="label">08 / EVIDENCE &amp; SAVES</div><h2><em>⑧</em>存档与证据链接</h2></div><a href="../saves.html">全部存档清单 →</a></div>
{formal_note}<div class="buttons">{reportlink}{('<a class="btn" href="../'+e(c["highlights"])+'">高亮元数据</a>') if c.get("highlights") else ''}</div>{sh}
<p class="small">证据链：<a href="../data/chapters.json">章节数据</a> · <a href="../data/events.jsonl">语义事件日志</a> · <a href="../chronicle.html">编年史</a> · <a href="../lab.html">AI 观察室</a></p></section>
{links}
'''
        write(f"chapters/{cid}.html", page(f"{chapter_display(c)} · {c['title_zh']} · 章节档案", "campaign.html", body, base="../"))


def chapter_stats_line(c):
    parts = []
    if c["status"] == "cleared":
        parts.append("通关")
        if c.get("turns") is not None:
            parts.append(f"{c['turns']} 回合")
        if c.get("survivors") is not None and c.get("party_total") is not None:
            parts.append(f"{c['survivors']}/{c['party_total']} 存活")
        if c.get("formal_time_magic_used") is not None:
            parts.append(f"正式时间魔法 {c['formal_time_magic_used']}/{TM.get('limit_per_chapter')}")
    else:
        parts.append(STATUS_LABEL.get(c["status"], c["status"]))
        parts.append(f"第 {c.get('turns') or '?'} 回合")
    return " · ".join(parts)


def fmt_formal(v):
    if v is None:
        return '<span class="small">未记录（旧规则）</span>'
    return f"{v}/{TM.get('limit_per_chapter')}"


# ---------------------- characters ----------------------
def char_group(ch):
    if ch["id"] in PARTY_IDS: return "current"
    if ch["role"] == "boss": return "boss"
    if ch["role"] in ("lord", "playable"): return "ally"
    return "npc"


def build_characters():
    cards = []
    for ch in CHARS:
        g = char_group(ch); cid = ch["id"]
        st = ch.get("current_status", "unknown")
        if st == "active":
            stat = '<span class="chip ok">当前在队</span>'
        elif st == "standby":
            stat = '<span class="chip">同伴 · 当前未在本章队伍</span>'
        elif st == "enemy":
            stat = '<span class="chip hot">敌方 · 当前战斗</span>'
        elif st == "defeated":
            stat = '<span class="chip">已击破（历史）</span>'
        else:
            stat = f'<span class="chip warn">{e(st)}</span>'
        snaps = snapshots_sorted(ch); latest = snaps[0] if snaps else None
        sn = ''
        if latest:
            bits = []
            if latest.get("hp") is not None:
                bits.append(f"HP {e(latest['hp'])}/{e(latest.get('max_hp') or '?')}")
            if latest.get("level") is not None:
                bits.append(f"Lv.{e(latest['level'])} EXP{e(latest.get('exp'))}")
            if latest.get("pos"): bits.append(f"({latest['pos'][0]},{latest['pos'][1]})")
            sn = '<p class="small">' + ' · '.join(bits) + f" <span class='mono'>[{e(latest.get('label_zh') or latest.get('chapter_id'))}]</span></p>"
        cards.append(f'''<article class="card js-item" id="{e(cid)}" data-g-rolegroup="{e(g)}" data-q="{e(ch['name_zh']+' '+ch['name_en']+' '+ch['class_zh']+' '+ch.get('biography_zh',''))}">
<div style="display:flex;gap:12px;align-items:flex-start"><div style="flex:0 0 auto">{avatar_img(ch, '', 'avatar avatar-sm')}</div><div style="min-width:0;flex:1"><div class="chips" style="margin-top:0">{stat}<span class="chip ghost">{e(ch['class_zh'])}</span></div><h3 style="margin-top:4px"><a href="characters/{e(cid)}.html">{e(ch['name_zh'])}</a> <span class="small">/ {e(ch['name_en'])}</span></h3><div class="small mono">{e('/'.join(ch['stories']))}</div></div></div>{sn}
<p>{e(ch.get('biography_zh'))}</p>
<div class="buttons"><a class="btn small primary" href="characters/{e(cid)}.html">角色详情 / 属性 / 成长 →</a></div>
</article>''')
    multi = [c for c in CHARS if len(c.get("stories", [])) > 1]
    multi_note = ""
    if multi:
        z = "；".join(f"{e(c['name_zh'])}（{' / '.join(c['stories'])}）" for c in multi[:4])
        multi_note = f'<div class="alert">跨篇章示例：{z}。同一角色在不同篇章的状态、快照与评价分开记录；暂未加入不等于阵亡。</div>'
    body = f'''
<header class="hero" style="padding-bottom:14px"><div><div class="kicker">02 / ROSTER &amp; GROWTH</div><h1>英雄名册</h1><p class="lede">已记录 <b>{len(CHARS)}</b> 位角色：当前队伍 <b>{len(CUR.get("party", []))}</b> 人、琳篇同伴、已遇敌方 Boss 与剧情 NPC。点击任意角色进入独立详情页：真实 GBA 头像、HP 条、属性、装备、成长曲线、加入经历、贡献、阵亡/救援记录与历次 AI 评价。</p>{multi_note}<div class="alert">属性与装备快照按可靠观测时间排序（observed_at 优先；否则按章节/回合），不假设数组第一项最新。未记录字段显示“未知”，从第14章及后续游玩中按正常界面采集。</div></div></header>
<div class="filter-scope">
<div class="filters"><button class="btn js-filter on" data-group="rolegroup" data-val="">全部 {len(CHARS)}</button><button class="btn js-filter" data-group="rolegroup" data-val="current">当前队伍 {len(PARTY_IDS)}</button><button class="btn js-filter" data-group="rolegroup" data-val="ally">我方同伴</button><button class="btn js-filter" data-group="rolegroup" data-val="boss">Boss</button><button class="btn js-filter" data-group="rolegroup" data-val="npc">NPC / 其他</button><input class="js-search" type="search" placeholder="搜索角色名 / 职业 / 简介…" aria-label="搜索角色"><span class="small js-count"></span></div>
<div class="grid g3">{''.join(cards)}</div></div>
<p class="small">头像来源：{e((load("avatars.json").get("source") if (DATA / "avatars.json").exists() else "部分角色暂无头像"))}；素材仅用于非商业游玩档案。字段为空的角色不伪造头像/属性。</p>'''
    write("characters.html", page("英雄名册", "characters.html", body))


def build_character_pages():
    for ch in CHARS:
        cid = ch["id"]; snaps = snapshots_sorted(ch); latest = snaps[0] if snaps else None
        # contributions from events
        cons = [x for x in EVENTS if cid in x.get("actor_ids", [])]
        rescues = [x for x in cons if x.get("type") in ("rescue_save", "rescue_drop")]
        deaths = [x for x in EVENTS if x.get("type") == "permanent_death" and cid in x.get("actor_ids", [])]
        recoveries = [x for x in TM.get("formal_events", []) if x.get("character_id") == cid]
        perm = [x for x in TM.get("permanent_losses", []) if x.get("character_id") == cid]
        # evaluations and plans (new arrays; legacy fallback shown as history)
        evals = ch.get("evaluations") or []
        plans = ch.get("development_plans") or []
        evals_sorted = sorted(evals, key=lambda x: (CH_BY.get(x.get("chapter_id"), {}).get("order", 999), x.get("turn") or 0))
        plans_sorted = sorted(plans, key=lambda x: (CH_BY.get(x.get("chapter_id"), {}).get("order", 999), x.get("turn") or 0))
        eval_html = ''.join(f'<div class="card"><div class="label">{e(chapter_display(CH_BY[x["chapter_id"]])) if x.get("chapter_id") in CH_BY else "历史评价"} · AI Mark · 主观</div><p>{e(x.get("summary_zh",""))}</p><p class="small">{e(x.get("basis_zh") or "")} {e(x.get("date_zh") or "")}</p></div>' for x in evals_sorted)
        if not eval_html:
            eval_html = '<div class="alert">尚无结构化 AI 评价。</div>'
        plan_html = ''.join(f'<div class="card"><div class="label">{e(chapter_display(CH_BY[x["chapter_id"]])) if x.get("chapter_id") in CH_BY else "培养计划"} · {e(x.get("status",""))}</div><p>{e(x.get("plan_zh",""))}</p><p class="small">{e(x.get("note_zh") or "")}</p></div>' for x in plans_sorted)
        if not plan_html:
            plan_html = '<div class="alert">尚无结构化培养计划。</div>'
        # snapshots table + growth SVG
        st_key = ["hp", "max_hp", "level", "exp", "pos", "equipment", "stats", "items", "weapon_ranks", "source", "confidence", "note_zh"]
        snap_rows = ''
        for s in snaps:
            attrs = []
            stats = s.get("stats") or {}
            if stats:
                attrs.append("属性 " + " / ".join(f"{k}{v}" for k, v in stats.items()))
            if s.get("equipment"):
                attrs.append("装备 " + "、".join(s["equipment"]))
            if s.get("items"):
                attrs.append("道具 " + "、".join(f"{i.get('name_zh')} {i.get('uses')}/{i.get('max_uses')}" if isinstance(i, dict) else str(i) for i in s["items"]))
            if s.get("weapon_ranks"):
                attrs.append("熟练度 " + " / ".join(f"{k}:{v}" for k, v in s["weapon_ranks"].items()))
            snap_rows += f'<tr><td><b>{e(s.get("label_zh") or s.get("chapter_id"))}</b><br><span class="mono small">{e(s.get("observed_at") or "观测时刻未精确记录")}</span></td><td>{e(s.get("hp"))}/{e(s.get("max_hp") or "?")}</td><td>{e(s.get("level") if s.get("level") is not None else "未知")} / {e(s.get("exp") if s.get("exp") is not None else "未知")}</td><td>{" / ".join(str(v) for v in s.get("pos", [])) if s.get("pos") else "未知"}</td><td>{"；".join(attrs) if attrs else "未知"}</td><td class="small">{e(s.get("source") or "未知")}<br>置信度 {e(s.get("confidence") or "未知")} {e(s.get("note_zh") or "")}</td></tr>'
        if not snap_rows:
            snap_rows = '<tr><td colspan="6">尚无快照。</td></tr>'
        # growth chart: level + HP (%); values maybe unknown
        pts = [s for s in snaps][::-1]  # chronological for chart
        def svg_growth():
            if len(pts) < 1:
                return '<div class="alert">暂无成长曲线数据。</div>'
            W, H, PAD = 520, 170, 28
            valid = [s for s in pts if s.get("level") is not None]
            hpvalid = [s for s in pts if s.get("hp") is not None and s.get("max_hp")]
            parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="等级与HP成长曲线" class="spark">']
            parts.append(f'<line x1="{PAD}" y1="{H-PAD}" x2="{W-10}" y2="{H-PAD}" stroke="#5b513b"/>')
            parts.append(f'<line x1="{PAD}" y1="12" x2="{PAD}" y2="{H-PAD}" stroke="#5b513b"/>')
            n = max(1, len(pts))
            def X(i): return PAD + (W - PAD - 24) * (i / max(1, n - 1))
            if valid:
                maxlv = max(10, max(s["level"] for s in valid) + 1)
                coords = []
                for i, s in enumerate(pts):
                    if s.get("level") is not None:
                        y = H - PAD - (H - PAD - 24) * (s["level"] / maxlv)
                        coords.append((X(i), y))
                if len(coords) > 1: parts.append('<polyline fill="none" stroke="#f1d28c" stroke-width="2" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in coords) + '"/>')
                for (x, y), s in zip(coords, valid):
                    parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#d6ad62"/><text x="{x:.1f}" y="{y-9:.1f}" fill="#f1d28c" font-size="10" text-anchor="middle">Lv{s["level"]}</text>')
            if hpvalid:
                for i, s in enumerate(pts):
                    if s.get("hp") is not None and s.get("max_hp"):
                        x = X(i); y = H - PAD - (H - PAD - 24) * (s["hp"] / max(1, s["max_hp"]))
                        parts.append(f'<rect x="{x-6:.1f}" y="{y:.1f}" width="12" height="{H-PAD-y:.1f}" fill="rgba(197,86,57,.35)" stroke="#e07a56"/>')
            parts.append('</svg>')
            return ''.join(parts) + '<p class="small">金色折线：等级（左轴自适应）；红色柱：当前 HP 相对该次最大 HP 的比例。横轴按快照排序（旧→新）。</p>'
        # avatar and hero
        base = "../"
        av = avatar_img(ch, base, "avatar avatar-lg")
        hpbar = ''
        if latest and latest.get("hp") is not None and latest.get("max_hp"):
            pct = max(0, min(100, round(100 * latest["hp"] / latest["max_hp"])))
            hpbar = f'<div class="hpbar"><span style="width:{pct}%"></span></div><div class="small">HP {latest["hp"]}/{latest["max_hp"]} · {pct}%</div>'
        # Base stats/equipment are shown from the newest snapshot that actually
        # recorded them (the newest HP snapshot may be a battle-map snapshot
        # without a status-screen read). Label the source instead of pretending
        # the newest snapshot has every field.
        stats_snap = next((s for s in snaps if s.get("stats")), None)
        equip_snap = next((s for s in snaps if s.get("equipment")), None)
        items_snap = next((s for s in snaps if s.get("items")), None)
        ranks_snap = next((s for s in snaps if s.get("weapon_ranks")), None)
        stats = (stats_snap or {}).get("stats") or {}
        stats_html = ('<div class="statgrid">' + ''.join(f'<div><span class="k">{e(k)}</span><b>{e(v)}</b></div>' for k, v in stats.items()) + f'</div><p class="small">属性来源：{e(stats_snap.get("label_zh") or stats_snap.get("chapter_id"))}（{e(stats_snap.get("source") or "真实画面")}）；仅展示已观察值，其余字段未知。</p>') if stats else '<div class="alert">基础属性（Str/Skill/Spd/Luck/Def/Res 等）尚未采集；未记录显示未知，不根据等级补造。从第14章起通过游戏内状态界面记录。</div>'
        equip = (equip_snap or {}).get("equipment") or []
        items = (items_snap or {}).get("items") or []
        ranks = (ranks_snap or {}).get("weapon_ranks") or {}
        equip_html = ''
        if equip:
            equip_html += '<p><b>装备：</b>' + e("、".join(equip)) + f' <span class="small">（来源：{e(equip_snap.get("label_zh") or equip_snap.get("chapter_id"))}；耐久未记录的保持未知）</span></p>'
        if items:
            equip_html += '<p><b>道具：</b>' + e("、".join(f"{i.get('name_zh')}（耐久 {i.get('uses')}/{i.get('max_uses')}）" if isinstance(i, dict) else str(i) for i in items)) + f' <span class="small">（来源：{e(items_snap.get("label_zh") or items_snap.get("chapter_id"))}）</span></p>'
        if not equip and not items:
            equip_html = '<p class="small">装备/道具未记录。</p>'
        ranks_html = ('<p><b>武器熟练度：</b>' + e(" / ".join(f"{k}:{v}" for k, v in ranks.items())) + f' <span class="small">（来源：{e(ranks_snap.get("label_zh") or ranks_snap.get("chapter_id"))}）</span></p>') if ranks else '<p class="small">武器熟练度：未记录。</p>'
        # contributions
        con_html = ''.join(f'<li><a href="../chapters/{e(x["chapter_id"])}.html">{e(chapter_display(CH_BY[x["chapter_id"]]))} · 第{x.get("turn","?")}回合</a> · {e(event_type_label(x["type"]))}：{e(x["title_zh"])} <span class="small">— {e(x["summary_zh"][:120])}</span></li>' for x in cons[-8:][::-1]) or '<li>暂无已记录的关键事件贡献。</li>'
        rescue_html = ''.join(f'<li><a href="../chapters/{e(x["chapter_id"])}.html">{e(chapter_display(CH_BY[x["chapter_id"]]))} · 第{x.get("turn","?")}回合</a>：{e(x["title_zh"])} — {e(x["summary_zh"])}</li>' for x in rescues) or '<li>暂无救援记录。</li>'
        death_html = ''
        if perm:
            death_html = ''.join(f'<div class="alert red"><strong>永久损失：</strong>{e(chapter_display(CH_BY[x["chapter_id"]]))} · 第{x["turn"]}回合 — {e(x["cause_zh"])} {e(x.get("later_note_zh") or "")}</div>' for x in perm)
        if recoveries:
            death_html += ''.join(f'<div class="alert"><strong>正式时间魔法回档：</strong>{e(chapter_display(CH_BY[x["chapter_id"]]))} · 第{x["turn"]}回合（{e(x["cause_zh"])}）→ 重排：{e(x["replan_zh"])}；结果：{e(x["outcome_zh"])}</div>' for x in recoveries)
        if deaths:
            death_html += ''.join(f'<div class="alert red"><strong>阵亡事件：</strong>{e(x["title_zh"])} — {e(x["summary_zh"])}</div>' for x in deaths)
        if not death_html:
            death_html = '<p class="small">无永久损失、正式回档或阵亡事件记录。未发生不等于未记录；见时间魔法账本。</p>'
        prev_next = ''
        # siblings sorted
        ci = next((i for i, c in enumerate(CHARS) if c["id"] == cid), 0)
        if ci > 0: prev_next += f'<a href="{e(CHARS[ci-1]["id"])}.html">← {e(CHARS[ci-1]["name_zh"])}</a> '
        if ci + 1 < len(CHARS): prev_next += f'<a href="{e(CHARS[ci+1]["id"])}.html">{e(CHARS[ci+1]["name_zh"])} →</a>'
        body = f'''
<div class="pathlinks"><a href="../characters.html">← 返回英雄名册</a> {prev_next}</div>
<header class="hero" style="padding-bottom:16px"><div>
<div class="kicker">CHARACTER FILE · {e(ch["id"])} · {e("/".join(ch["stories"]))}</div>
<h1>{e(ch["name_zh"])}</h1><div class="mono small">{e(ch["name_en"])} · {e(ch["class_zh"])}</div>
<div class="chips" style="margin-top:10px"><span class="chip">{e(STATUS_LABEL.get(ch.get("current_status"), ch.get("current_status","未知")))}</span><span class="chip">{e(ch.get("role",""))}</span>{('<span class="chip ghost">加入：'+e(ch.get("join_chapter") or "未知")+'</span>') if ch.get("join_chapter") else ''}</div>
<p class="lede">{e(ch.get("biography_zh"))}</p>
<p><b>当前状态注记：</b>{fmt_unknown(ch.get("status_note_zh"))}</p>
</div><div class="side" style="display:flex;gap:16px;align-items:flex-start"><div>{av}</div><div style="flex:1"><div class="label">LATEST SNAPSHOT</div>{hpbar}<div class="small" style="margin-top:6px">最新可靠快照：{e((latest or {}).get("label_zh") or "暂无")}<br>排序依据：observed_at（若有）；否则章节顺序/回合。</div></div></div></header>

<section class="section"><div class="section-head"><div><div class="label">01 / BASE STATS</div><h2><em>①</em>基础属性与装备</h2></div></div>
<div class="two-col"><div><h3>基础属性</h3>{stats_html}<h3>装备 / 道具 / 熟练度</h3>{equip_html}{ranks_html}</div>
<div class="card"><h3>HP 与等级</h3>{hpbar}<p class="small">HP 条来自最新快照（无 HP 数据时不绘制）。</p><div class="small">最新快照：{e((latest or {}).get("label_zh") or "暂无")}<br>{e((latest or {}).get("source") or "")}</div></div></div>
<p class="small">属性快照为真实游戏画面/只读观察；未记录的属性、耐久、熟练度显示“未知”，不根据职业猜测补全。新快照从第14章起在战前/战后通过正常界面采集。</p></section>

<section class="section"><div class="section-head"><div><div class="label">02 / GROWTH</div><h2><em>②</em>成长曲线与快照历史</h2></div><span class="small">旧→新排序；不假设数组第一项最新</span></div>
{svg_growth()}
<div style="overflow-x:auto"><table><thead><tr><th>观察点</th><th>HP</th><th>等级 / EXP</th><th>位置</th><th>属性 / 装备</th><th>来源</th></tr></thead><tbody>{snap_rows}</tbody></table></div>
<p class="small">排序：observed_at 非空优先（降序）；缺失 observed_at 时按章节 order + 回合排序。快照仅追加，不覆盖旧观察。</p></section>

<section class="section"><div class="section-head"><div><div class="label">03 / JOIN &amp; CONTRIBUTIONS</div><h2><em>③</em>加入经历、贡献、救援与阵亡</h2></div></div>
<div class="grid g2"><div class="card"><div class="label">JOIN</div><h3>加入经历</h3><div class="tag-line"><span class="chip">{e(" / ".join(ch["stories"]))}</span><span class="chip">加入：{e(ch.get("join_chapter") or "未知")}</span><span class="chip">初遇：{e(ch.get("first_met_chapter") or "未知")}</span></div><p>{e(ch.get("biography_zh"))}</p></div>
<div class="card"><div class="label">AI VIEW</div><h3>AI 评价</h3><p>{fmt_unknown(ch.get("ai_evaluation_zh"))}</p><p class="small"><b>培养方向：</b>{fmt_unknown(ch.get("development_zh"))}</p></div></div>
<h3>重要贡献事件</h3><ul>{con_html}</ul>
<h3>救援记录</h3><ul>{rescue_html}</ul>
<h3>阵亡 / 回档记录</h3>{death_html}</section>

<section class="section"><div class="section-head"><div><div class="label">04 / REVIEW HISTORY</div><h2><em>④</em>历次 AI 评价与培养计划</h2></div><span class="small">只追加，不覆盖旧评价</span></div>
<h3>AI 评价历史</h3><div class="grid g2">{eval_html}</div>
<h3>培养计划历史</h3><div class="grid g2">{plan_html}</div>
<p class="small">新评价从第14章起按章节追加到 <code>data/characters.json → evaluations / development_plans</code>；旧版单条 <code>ai_evaluation_zh</code>/<code>development_zh</code> 保留为历史汇总，不再被覆盖。</p></section>

<section class="section"><div class="section-head"><div><div class="label">05 / EVIDENCE</div><h2><em>⑤</em>相关战报、截图与来源</h2></div></div>
<p class="small"><a href="../characters.html">英雄名册</a> · <a href="../gallery.html">截图画廊</a> · <a href="../experiences.html">经验库</a> · <a href="../time-magic.html">时间魔法与时间线</a></p>
<p class="small">头像：{'真实 GBA 原版角色头像（FE-Repo / Vanilla FE07），见 <code>assets/portraits/SOURCE.md</code>。' if AVATAR_BY.get(cid) else '暂无可用的真实角色头像（未用替代图冒充）。'}</p></section>'''
        write(f"characters/{cid}.html", page(f"{ch['name_zh']} · 角色档案", "characters.html", body, base="../"))


# ---------------------- chronicle ----------------------
def build_chronicle():
    chapters_opts = "".join(f'<option value="{e(c["id"])}">{e(chapter_display(c))} · {e(c["title_zh"])}</option>' for c in CH)
    items = []
    for x in sorted(EVENTS, key=lambda x: (CH_BY[x["chapter_id"]]["order"], x.get("turn") or 0, x["id"])):
        ch = CH_BY[x["chapter_id"]]
        evd = ", ".join(v for v in (x.get("evidence") or {}).values() if isinstance(v, str))
        tli = x.get("timeline_id")
        items.append(f'''<div class="ev js-item" data-g-chapter="{e(x["chapter_id"])}" data-q="{e(x["title_zh"]+' '+x["summary_zh"]+' '+ch["title_zh"])}">
<div class="when">{e(chapter_display(ch))} · {e(ch["title_zh"])} · {("第"+str(x["turn"])+"回合") if x.get("turn") else "回合未知"} · {e(x["phase"])} · {e(tli)} · {e(event_type_label(x["type"]))}</div>
<div class="what">{e(x["title_zh"])}</div><p>{e(x["summary_zh"])}</p>
<div class="meta">行动者：{e("、".join(CHAR_BY.get(a,{}).get("name_zh",a) for a in x.get("actor_ids",[])) or "—")} · 置信度 {e(x.get("confidence"))} · {e(x.get("verified"))} · <a href="chapters/{e(x["chapter_id"])}.html">章节档案</a> · <a href="time-magic.html#tl-{e(tli)}">时间线 {e(tli)}</a>{(" · 证据 "+e(evd)) if evd else ""}</div></div>''')
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">03 / THE CHRONICLE</div><h1>冒险编年史</h1><p class="lede">{len(EVENTS)} 条<b>语义事件</b>：不是原始按键流水，而是“发生了什么、涉及谁、结果如何、当时依据是什么”。原始按键日志仍留在本地 <code>logs/actions.jsonl</code>，不混入叙事层。</p><div class="alert">事件证据来自战报、截图、存档名与人工确认状态；无法核实者标置信度与“未知”。旧失败线事件以时间线 ID 区分，不覆盖。新事件的类型、敌人数量与行动结果分开记录（例：普通枪兵击破 = <code>enemy_defeated</code>，不是 <code>boss_damage</code>）。</div></div></header>
<div class="filter-scope"><div class="filters"><select class="js-select" data-group="chapter" aria-label="按章节筛选"><option value="">全部章节</option>{chapters_opts}</select><input class="js-search" type="search" placeholder="搜索事件、人物、关键词…" aria-label="搜索事件"><span class="small js-count"></span></div>
<div class="timeline">{''.join(items)}</div></div>'''
    write("chronicle.html", page("冒险编年史", "chronicle.html", body))


# ---------------------- time magic & timelines ----------------------
def build_time_magic():
    per = ''.join(f'<tr><td><a href="chapters/{e(x["chapter_id"])}.html">{e(CH_BY[x["chapter_id"]]["title_zh"])}</a></td><td>{x["used"]}</td><td>{x["limit"]}</td><td>{x["remaining"]}</td><td>{"已结算" if x["closed"] else "进行中"}</td></tr>' for x in TM["chapters_summary"])
    evs = ''
    for x in TM["formal_events"]:
        ch = CH_BY[x["chapter_id"]]; name = CHAR_BY.get(x["character_id"], {}).get("name_zh", x["character_id"])
        evs += f'''<div class="card" id="{e(x["id"])}"><div class="chips"><span class="chip hot">正式 · 计入</span><span class="chip">{e(ch["title_zh"])} · 第{x["turn"]}回合 · {e(x["phase"])}</span><span class="chip">置信度 {e(x["confidence"])}</span></div><h3>{e(name)}：{e(x["cause_zh"])}</h3><dl class="kv"><dt>回档点</dt><dd><code>{e(x["checkpoint"])}</code></dd><dt>新方案</dt><dd>{e(x["replan_zh"])}</dd><dt>结果</dt><dd>{e(x["outcome_zh"])}</dd><dt>时间线</dt><dd><a href="#tl-{e(x.get("timeline_id"))}">{e(x.get("timeline_id"))}</a></dd></dl><p class="small">{e(x["note_zh"] or "")} · 来源：{e(x["source"])} · <a href="chapters/{e(x["chapter_id"])}.html">章节档案</a></p></div>'''
    losses = ''.join(f'<div class="card"><div class="chips"><span class="chip hot">永久损失 · 不可回档</span><span class="chip">{e(CH_BY[x["chapter_id"]]["title_zh"])} · 第{x["turn"]}回合</span></div><h3>{e(CHAR_BY.get(x["character_id"],{}).get("name_zh",x["character_id"]))}</h3><p>{e(x["cause_zh"])}</p><p class="small">{e(x.get("later_note_zh") or "")}</p></div>' for x in TM["permanent_losses"])
    cats = ''
    for c in TM["ordinary_undo"]["categories"]:
        ex = ''.join(f'<li><b>{e(CH_BY[x["chapter_id"]]["title_zh"])}</b>：{e(x["description_zh"])} <span class="small">（{e(x["evidence"][0] if x.get("evidence") else "证据未记录")}；置信度 {e(x["confidence"])}）</span></li>' for x in c["examples"])
        cats += f'<div class="card"><div class="label">{e(c["id"])} · 普通悔棋</div><h3>{e(c["label_zh"])}</h3>{("<ul>"+ex+"</ul>") if ex else "<p>暂无已记录例子。</p>"}{("<p class=small>"+e(c.get("note_zh"))+"</p>") if c.get("note_zh") else ""}</div>'
    branches = ''.join(f'<div class="card"><div class="chips"><span class="tag {e(b["status"])}">{e(b["status"])}</span><span class="chip">{e(CH_BY[b["chapter_id"]]["title_zh"])}</span></div><h3>{e(b["label_zh"])}</h3><p>{e(b["summary_zh"])}</p><p class="small">证据：{e(", ".join(b["evidence"]))}{(" · 时间线 ID "+e(b["timeline_id"])) if b.get("timeline_id") else ""}</p></div>' for b in TM["branches"])
    tlrows = ''
    for t in TIMELINES:
        ch = CH_BY.get(t.get("chapter_id"), {})
        tlrows += f'<tr id="tl-{e(t["id"])}"><td><code>{e(t["id"])}</code></td><td><a href="chapters/{e(t["chapter_id"])}.html">{e(ch.get("title_zh", t["chapter_id"]))}</a></td><td>{e(t.get("label_zh",""))}</td><td>{e(t["status"])}</td><td>{e(t.get("parent_id") or "—")}</td><td>{e(t.get("trigger_event_id") or "—")}</td><td>{e(t.get("rollback_turn") if t.get("rollback_turn") is not None else "—")}<br><span class="mono small">{e(t.get("rollback_checkpoint") or "")}</span></td></tr>'
    open_ch = [x for x in TM["chapters_summary"] if not x["closed"]]
    open_note = "；".join(f"{CH_BY[x['chapter_id']]['title_zh']} 进行中：{x['used']}/{x['limit']}" for x in open_ch) or "当前没有进行中的章节额度。"
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">04 / TIME MAGIC &amp; PARALLEL TIMELINES</div><h1>时间魔法与平行时间线</h1><p class="lede">“天意的大手发动了时间魔法”——但账本必须分清：<b>正式时间魔法</b>只计算发现角色已阵亡后的回档；每章上限 {TM.get("limit_per_chapter")} 次。攻击落空后的读回、菜单纠错、侦察、刻意的随机数尝试与崩溃恢复都只是<b>普通悔棋/其他回溯</b>，另列。累计正式 <b>{TM["formal_total"]}</b> 次。</p></div></header>
<div class="alert"><strong>规则版本：</strong>{e(TM["rule_zh"])}<br><strong>旧规则：</strong>{e(TM["legacy_rule_note_zh"])}</div>
<div class="grid g4"><div class="stat red"><span class="num">{TM["formal_total"]}</span><span class="cap">正式时间魔法累计</span></div><div class="stat"><span class="num">{TM.get("limit_per_chapter")}</span><span class="cap">每章额度上限</span></div><div class="stat"><span class="num">{len(TM["formal_events"])}</span><span class="cap">逐条正式事件</span></div><div class="stat"><span class="num">{len(TM["permanent_losses"])}</span><span class="cap">最终线永久损失</span></div></div>
<section class="section"><div class="section-head"><div><div class="label">01 / LEDGER</div><h2><em>①</em>章节额度表</h2></div></div><table><thead><tr><th>章节</th><th>已用正式</th><th>上限</th><th>剩余</th><th>状态</th></tr></thead><tbody>{per}</tbody></table><p class="small">没有正式账本的早期章节显示“未记录”，不把旧规则的数字强行折算进本表。{e(open_note)}。</p></section>
<section class="section"><div class="section-head"><div><div class="label">02 / TIMELINE BRANCHES</div><h2><em>②</em>时间线分支登记</h2></div><span class="small">唯一 ID · 父线 · 触发 · 回溯检查点/回合 · 状态</span></div>
<div style="overflow-x:auto"><table><thead><tr><th>时间线 ID</th><th>章节</th><th>标签</th><th>状态</th><th>父线</th><th>触发事件</th><th>回溯回合 / 检查点</th></tr></thead><tbody>{tlrows}</tbody></table></div>
<div class="alert">新规则（从第14章及后续读档开始）：每次读档先创建独立时间线 ID，并登记父线、触发事件、回溯检查点与回合、状态；事件/截图/存档/经验通过稳定 ID 引用该时间线，不仅靠存档文件名推断。</div></section>
<section class="section"><div class="section-head"><div><div class="label">03 / FORMAL REWINDS</div><h2><em>③</em>正式回档逐条</h2></div><span class="small">角色阵亡 → 回档 → 新方案 → 结果</span></div><div class="grid g2">{evs}</div></section>
<section class="section"><div class="section-head"><div><div class="label">04 / PERMANENT LOSSES</div><h2><em>④</em>最终线永久损失</h2></div></div><div class="grid g2">{losses}</div><p class="small">永久损失按最终线角色与章节记录；跨篇章状态请到英雄名册与角色详情页查看。</p></section>
<section class="section"><div class="section-head"><div><div class="label">05 / ORDINARY UNDO</div><h2><em>⑤</em>普通悔棋 / 其他回溯（不计正式）</h2></div></div><div class="alert">全量次数<b>{e(TM["ordinary_undo"].get("count") if TM["ordinary_undo"].get("count") is not None else "未知")}</b>：原始操作日志未逐条标注读档原因；`metrics.json` 中为 <code>null</code>（未知），不用 0 冒充。以下为有证据的类别。<br>明确区分：正式时间魔法（阵亡回档）/ 普通悔棋（菜单、侦察、风险预防、RNG 尝试）/ 模拟器故障恢复。故障恢复单列，不混入正式。</div><div class="grid g2">{cats}</div></section>
<section class="section"><div class="section-head"><div><div class="label">06 / BRANCHES</div><h2><em>⑥</em>保留的平行时间线</h2></div></div><div class="grid g2">{branches}</div></section>'''
    write("time-magic.html", page("时间魔法与平行时间线", "time-magic.html", body))


# ---------------------- experiences ----------------------
def build_experiences():
    cats = EXPS_DOC["categories"]
    cards = []
    for x in EXPS_LIST:
        apps = ''.join(f'<li><b>{e(CH_BY[a["chapter_id"]]["title_zh"])}</b>：{e(a["description_zh"])} <span class="small">→ {e(a["outcome"])}</span></li>' for a in x.get("applications", []))
        viol = ''.join(f'<li><b>{e(CH_BY[a["chapter_id"]]["title_zh"])}</b>：{e(a["description_zh"])} <span class="small">→ {e(a["outcome"])}</span></li>' for a in x.get("violations", []))
        exc = ''.join(f'<li>{e(a)}</li>' for a in x.get("exceptions_zh", []))
        cards.append(f'''<article class="card js-item" id="{e(x["id"])}" data-g-cat="{e(x["category"])}" data-q="{e(x['id']+' '+x['title_zh']+' '+x['statement_zh']+' '+x['trigger_zh']+' '+x.get('tags',[]).__str__())}">
<div class="chips"><span class="chip">{e(x["id"])}</span><span class="chip">{e(cats.get(x["category"], x["category"]))}</span><span class="chip ghost">可信度 {e(x["confidence"])}</span><span class="chip ghost">{e(x["verification"])}</span></div>
<h3>{e(x["title_zh"])}</h3><p><b>经验：</b>{e(x["statement_zh"])}</p><p><b>触发情境：</b>{e(x["trigger_zh"])}</p>
{('<div class="chips">'+''.join('<span class="chip">#'+e(t)+'</span>' for t in x.get('tags',[]))+'</div>') if x.get('tags') else ''}
<p class="small"><b>来源章节：</b>{e("、".join(CH_BY[c]["title_zh"] for c in x["source_chapter_ids"]))} · <b>证据：</b>{e(", ".join(x["evidence"]))}</p>
{("<p class=small><b>已知例外/反例：</b></p><ul>"+exc+"</ul>") if exc else ""}
{("<p class=small><b>应用记录："+str(len(x.get("applications",[])))+"</b></p><ul>"+apps+"</ul>") if apps else ""}
{("<p class=small><b>违反/失误记录："+str(len(x.get("violations",[])))+"</b></p><ul>"+viol+"</ul>") if viol else ""}
</article>''')
    usage_rows = ''.join(f'<tr><td><span class="mono small">{e(u.get("id",""))}</span><br>{e(u.get("timestamp",""))}</td><td><code>{e(u.get("scene",""))}</code></td><td>{e(", ".join(u.get("returned_ids",[])))}</td><td>{e(", ".join(u.get("applicable_ids",[])))}</td><td>{e(", ".join(u.get("adopted_ids",[])))}</td><td>{e(u.get("adopted",""))}</td><td>{e(u.get("result_zh",""))}</td><td>{e(u.get("error_category") or "—")}</td><td><span class="mono small">{e(u.get("timeline_id") or "—")}</span><br><span class="small">{e(u.get("trigger_event_id") or "")}{(" · " if u.get("trigger_event_id") and u.get("save_id") else "")}{e(u.get("save_id") or "")}</span></td><td><a href="chapters/{e(u.get("chapter_id") or "")}.html">{e(u.get("chapter_id") or "")}</a></td></tr>' for u in USAGE[-20:][::-1])
    usage_html = '<div style="overflow-x:auto"><table><thead><tr><th>使用记录</th><th>场景</th><th>检索返回</th><th>适用经验</th><th>采用经验</th><th>是否采用</th><th>结果</th><th>错误归因</th><th>引用（时间线 / 事件 / 存档）</th><th>章节</th></tr></thead><tbody>' + (usage_rows or '<tr><td colspan="10">尚无游戏内使用时记录。升级测试不计入正式使用日志。</td></tr>') + '</tbody></table></div>'
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">05 / PROCEDURAL MEMORY</div><h1>军师的战术经验库</h1><p class="lede">{len(EXPS_LIST)} 条结构化经验，按“客观机制 / 一般战术 / 特定地图 / 操作经验 / 假设 / 元规则”分类。每条带来源、证据、已知例外、应用与违反记录；<b>单次成功不等于普遍规律</b>。</p></div></header>
<div class="alert"><strong>闭环：</strong>战前计划（检索经验）→ 回合检查（触发情境）→ 行动后核对（预测 vs 实际）→ 战后复盘（应用/违反/错误归因）→ 经验更新（新条目/反例）。检索工具只返回相关经验与提示，<b>不代替 AI 决策</b>。<br>命令：<code>python tools/experience_lookup.py --scene end_turn --chapter ch14</code>；记录：<code>--log</code>。</div>
<div class="filter-scope"><div class="filters"><button class="btn js-filter on" data-group="cat" data-val="">全部 {len(EXPS_LIST)}</button>''' + ''.join(f'<button class="btn js-filter" data-group="cat" data-val="{e(k)}">{e(v)} {sum(1 for x in EXPS_LIST if x["category"]==k)}</button>' for k,v in cats.items()) + '''<input class="js-search" type="search" placeholder="搜索经验 / 情境 / 证据 / 标签…" aria-label="搜索经验"><span class="small js-count"></span></div><div class="grid g2">''' + ''.join(cards) + f'''</div></div>
<section class="section"><div class="section-head"><div><div class="label">USAGE LOG</div><h2><em>检索 / 适用 / 采用 / 结果</em></h2></div><span class="small">记录经验是否被检索、是否适用、是否采用、最终结果与错误归因</span></div>{usage_html}
<div class="alert">错误归因分类：<code>knowledge_gap</code>（知识缺失）、<code>retrieval_failure</code>（经验检索失败）、<code>judgment_error</code>（判断失误）、<code>observation_error</code>（观察错误）、<code>execution_error</code>（操作错误）、<code>uncontrollable_random</code>（不可控随机）、<code>none</code>（无错误）。场景：turn_start / end_turn / boss_high_def / low_hp / rescue / recruit / objective / promotion / item_use / planning。</div></section>'''
    write("experiences.html", page("军师的战术经验库", "experiences.html", body))
    # simple lookup usage helper page (reads query params client-side from static index? offline friendly)
    lookup = '''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">05B / EXPERIENCE LOOKUP</div><h1>经验检索台</h1><p class="lede">给军师用的轻量检索入口。输入场景/标签/章节/行动类型，或直接看下方常用场景；工具只列相关经验与提示，不替 AI 下决策。完整检索请运行 <code>python tools/experience_lookup.py --scene end_turn --chapter ch14</code>。</p></div></header>
<div class="card"><h3>命令行示例</h3><pre>python tools/experience_lookup.py --scene boss_high_def --chapter ch14 --action attack
python tools/experience_lookup.py --scene end_turn --chapter ch14
python tools/experience_lookup.py --tag rescue --chapter ch14
python tools/experience_lookup.py --scene low_hp --log --returned EXP-005,EXP-011 --applicable EXP-005 --adopted EXP-005 --result "安全结束回合" --error-category none --chapter ch14 --turn 2</pre></div>
<div class="grid g2"><div class="card"><h3>场景 → 触发经验</h3><ul><li><b>回合开始 / 战前计划</b>：EXP-014, EXP-013, EXP-001</li><li><b>结束回合前</b>：EXP-005, EXP-006, EXP-007</li><li><b>攻击高防 Boss</b>：EXP-002, EXP-003, EXP-012</li><li><b>角色残血</b>：EXP-005, EXP-008, EXP-011</li><li><b>使用 Rescue / Drop</b>：EXP-004, EXP-015, EXP-009</li><li><b>招募（Talk）</b>：EXP-010, EXP-014</li><li><b>重要任务决策</b>：EXP-013, EXP-001, EXP-016</li></ul></div><div class="card"><h3>怎么记录闭环</h3><ol><li>检索：工具返回相关经验 ID；</li><li>适用：AI 判断哪条适用（可空）；</li><li>采用：记录是否按它行动（adopted / rejected / partial）；</li><li>结果：行动实际结果；</li><li>归因：若失败，选 knowledge_gap / retrieval_failure / judgment_error / observation_error / execution_error / uncontrollable_random；</li><li>写入 <code>data/experience_usage.jsonl</code>；用 violations/applications 更新经验本身。</li></ol></div></div>
<p class="small">本页静态内容只是速查；完整场景映射与标签数据在 <code>data/experience_scenes.json</code> 与 <code>data/experiences.json</code>。检索工具不会自动移动角色、攻击或替 AI 做决定。</p>'''
    write("experience-lookup.html", page("经验检索台", "experiences.html", lookup))


# ---------------------- lab ----------------------
def bar_chart(rows, unit="", note="", max_value=None):
    rows = [(str(r[0]), r[1], r[2] if len(r) > 2 else "") for r in rows]
    vals = [v for _, v, _ in rows if isinstance(v, (int, float))]
    mx = max_value if max_value else (max(vals) if vals else 0)
    if not mx: mx = 1
    out = '<div class="bars">'
    for lbl, val, extra in rows:
        if isinstance(val, (int, float)):
            w = max(0, min(100, 100 * val / mx))
            out += f'<div class="barrow"><span class="barlbl">{e(lbl)}</span><span class="barval">{e(val)}{e(unit)}</span><div class="bartrack"><span class="barfill" style="width:{w:.1f}%"></span></div>' + (f'<span class="barnote">{e(extra)}</span>' if extra else '') + '</div>'
        else:
            out += f'<div class="barrow"><span class="barlbl">{e(lbl)}</span><span class="barval">未知</span><div class="bartrack"><span class="barfill unknown"></span></div><span class="barnote">{e(extra)}</span></div>'
    out += '</div>'
    if note: out += f'<p class="small">{e(note)}</p>'
    return out


def build_lab():
    m = METRICS; a = m["ai_efficiency_snapshot"]; tu = a.get("token_usage_provider_verbatim", {})
    chapters_metrics = m.get("chapters", [])
    # per chapter turns and formal magic
    turn_rows = [(c["chapter_id"], c.get("turns"), "") for c in chapters_metrics if c.get("turns") is not None]
    formal_rows = []
    for s in TM["chapters_summary"]:
        ch = CH_BY.get(s["chapter_id"], {})
        formal_rows.append((ch.get("title_zh", s["chapter_id"]), s.get("used", 0), f"上限 {s.get('limit')}"))
    # ordinary undo examples per category (explicitly not exhaustive)
    undo_rows = [(c["label_zh"], len(c.get("examples", [])), f"有记录例子；{c.get('id')}") for c in TM["ordinary_undo"]["categories"]]
    # exp app/violation
    exp_rows = [(x["id"], len(x.get("applications", [])), f"违反 {len(x.get('violations', []))} · {x['title_zh'][:18]}") for x in EXPS_LIST]
    # levels & exp from current party snapshots (sorted)
    lvl_rows = []
    for p in CUR.get("party", []):
        lvl_rows.append((p["name_zh"], p.get("level"), f"EXP {p.get('exp')} · {p.get('class_zh','')}"))
    # token
    token_rows = [("非缓存输入 inputTokens", tu.get("inputTokens")), ("缓存读取 cacheReadTokens", tu.get("cacheReadTokens")), ("输出 outputTokens", tu.get("outputTokens")), ("合计 totalTokens（含缓存）", tu.get("totalTokens"))]
    tools_rows = [(k, v, "次") for k, v in sorted((a.get("tool_calls_by_name") or {}).items(), key=lambda kv: -kv[1])]
    img_rows = [("图片结果块", (a.get("tool_result_blocks") or {}).get("image")), ("图片自动卸载事件", a.get("image_offload_events")), ("工具调用总数", a.get("tool_calls_total"))]
    timeline_rows = [("最终保留/Final 线", sum(1 for t in TIMELINES if t.get("status") == "final"), ""), ("进行中/Active 线", sum(1 for t in TIMELINES if t.get("status") == "active"), ""), ("废弃/失败旧线", sum(1 for t in TIMELINES if t.get("status") in ("abandoned", "failed", "superseded")), ""), ("正式回档事件", len(TM["formal_events"]), "仅阵亡回档"), ("有记录的普通悔棋例子", sum(len(c.get("examples", [])) for c in TM["ordinary_undo"]["categories"]), "非全量；全量未知")]
    rows = ''
    for c in CH:
        rows += f'<tr><td><a href="chapters/{e(c["id"])}.html">{e(chapter_display(c))} · {e(c["title_zh"])}</a></td><td>{e(STATUS_LABEL.get(c["status"]))}</td><td>{e(c.get("turns")) if c.get("turns") is not None else "未知"}</td><td>{e(c.get("play_time") or "未知")}</td><td>{(str(c["survivors"])+"/"+str(c["party_total"])) if c.get("survivors") is not None else "未知"}</td><td>{e(len(c["permanent_losses"]))}</td><td>{fmt_formal(c.get("formal_time_magic_used"))}</td></tr>'
    ongoing = [c for c in CH if c["status"] == "in_progress"]
    ongoing_note = "；".join(f"{c['title_zh']} 进行中：回合 {c.get('turns') or '?'}，存活 {str(c['survivors'])+'/'+str(c['party_total']) if c.get('survivors') is not None else '未知'}" for c in ongoing) or "当前没有进行中的章节。"
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">06 / AI OBSERVATORY</div><h1>AI 成长与统计</h1><p class="lede">这里区分：<b>最终线</b> 与全部尝试、<b>游戏内 PLAY TIME</b> 与 AI 实际运行时间、<b>非缓存输入</b> / 缓存读取 / 输出。不会只用“回合数变少”就宣称变强。</p><div class="alert">AI 效率数据是历史快照：<code>memory/efficiency_latest.json</code>（已移除本机路径），不是实时统计，也不含本次升级工作；总 Token 包含缓存读取，不能直接当费用。</div></div></header>
<div class="grid g4"><div class="stat green"><span class="num">{m["game_progress"]["chapters_cleared"]}</span><span class="cap">已通关（含序章）</span></div><div class="stat"><span class="num">{m["game_progress"]["chapters_in_progress"]}</span><span class="cap">当前进行中</span></div><div class="stat red"><span class="num">{m["game_progress"]["final_permanent_losses"]}</span><span class="cap">最终线永久损失</span></div><div class="stat"><span class="num">{m["game_progress"]["formal_time_magic_total"]}</span><span class="cap">正式时间魔法</span></div><div class="stat"><span class="num">{m["game_progress"]["ordinary_undo_count"] if m["game_progress"]["ordinary_undo_count"] is not None else "?"}</span><span class="cap">普通悔棋全量（未知）</span></div></div>

<section class="section"><div class="section-head"><div><div class="label">01 / CHAPTERS &amp; REWINDS</div><h2><em>①</em>各章最终线指标</h2></div></div>
<p class="small">回合数为操作/HUD追踪值；“未知”不是0。{e(ongoing_note)}。回合数受地图、路线、资源与随机性影响，<b>不能单凭回合减少判断 AI 能力提升</b>。</p>
<table><thead><tr><th>章节</th><th>状态</th><th>回合</th><th>PLAY TIME<br>累计</th><th>存活</th><th>永久损失</th><th>正式时间魔法</th></tr></thead><tbody>{rows}</tbody></table></section>

<section class="section"><div class="section-head"><div><div class="label">02 / VISUAL STATS</div><h2><em>②</em>离线统计图表</h2></div><span class="small">全部来自真实记录；null 不画成 0</span></div>
<div class="two-col"><div class="card"><h3>各章节回合数</h3>{bar_chart(turn_rows, " 回合", "仅已有回合记录的章节；数值高代表更长，不等于更强。")}</div><div class="card"><h3>正式时间魔法（每章已用）</h3>{bar_chart(formal_rows, " 次", "每章上限见额度表；只计阵亡回档。")}</div></div>
<div class="two-col" style="margin-top:14px"><div class="card"><h3>普通悔棋原因分布（有记录例子，非全量）</h3>{bar_chart(undo_rows, " 条", "全量次数未知；只统计有证据的例子，不能当作频率分布。")}</div><div class="card"><h3>经验应用与违反次数</h3>{bar_chart(exp_rows, " 次", "每条经验的 applications/violations 记录数。")}</div></div>
<div class="two-col" style="margin-top:14px"><div class="card"><h3>当前队伍等级（最新快照）</h3>{bar_chart(lvl_rows, " 级", "最高等级设为满条参照；仅展示当前队伍。")}</div><div class="card"><h3>当前队伍 EXP</h3>{bar_chart([(p['name_zh'], p.get('exp'), f"Lv.{p.get('level')}") for p in CUR.get('party', [])], " EXP", "来自停手时快照；缺失值不绘为0。")}</div></div>
<div class="two-col" style="margin-top:14px"><div class="card"><h3>Token 口径（提供方原值）</h3>{bar_chart(token_rows, "", "totalTokens 包含缓存读取与输出，不等于费用；没有非缓存/缓存拆分作为费用。", max_value=max([v for _, v in token_rows if isinstance(v,(int,float))] or [1]))}</div><div class="card"><h3>工具调用分布</h3>{bar_chart(tools_rows, " 次", "来自历史效率快照；非实时。")}</div></div>
<div class="two-col" style="margin-top:14px"><div class="card"><h3>图片读取与卸载</h3>{bar_chart(img_rows, "", "历史快照中的结果块/卸载事件计数。")}</div><div class="card"><h3>最终有效时间线 vs 全部尝试</h3>{bar_chart(timeline_rows, "", "废弃旧线保留在档案中；正式回档与普通悔棋分开。")}</div></div>
</section>

<section class="section"><div class="section-head"><div><div class="label">03 / AI EFFICIENCY SNAPSHOT</div><h2><em>③</em>AI 运行效率快照</h2></div><span class="small">来源：memory/efficiency_latest.json · 非实时</span></div>
<div class="grid g4"><div class="stat"><span class="num">{a.get("assistant_messages")}</span><span class="cap">助手消息</span></div><div class="stat"><span class="num">{a.get("tool_calls_total")}</span><span class="cap">工具调用</span></div><div class="stat"><span class="num">{(a.get("tool_result_blocks") or {}).get("image")}</span><span class="cap">图片结果块</span></div><div class="stat"><span class="num">{a.get("image_offload_events")}</span><span class="cap">图片自动卸载事件</span></div><div class="stat"><span class="num">{a.get("elapsed_first_to_last_assistant_min")}</span><span class="cap">首末助手消息间隔（分钟）</span></div></div>
<h4>Token（提供方原值口径）</h4><table><tbody><tr><th>非缓存输入 inputTokens</th><td>{e(tu.get("inputTokens"))}</td></tr><tr><th>缓存读取 cacheReadTokens</th><td>{e(tu.get("cacheReadTokens"))}</td></tr><tr><th>输出 outputTokens</th><td>{e(tu.get("outputTokens"))}</td></tr><tr><th>totalTokens</th><td>{e(tu.get("totalTokens"))}（含缓存读取）</td></tr></tbody></table>
<h4>工具调用分布</h4><table><thead><tr><th>工具</th><th>次数</th></tr></thead><tbody>{''.join(f'<tr><td><code>{e(k)}</code></td><td>{e(v)}</td></tr>' for k, v in sorted((a.get("tool_calls_by_name") or {}).items(), key=lambda kv: -kv[1]))}</tbody></table>
<h4>口径声明</h4><ul>{''.join(f'<li>{e(n)}</li>' for n in a.get("notes", []))}<li>AI 运行效率的 measured_at_unix = {e(a.get("measured_at_unix"))}；与当前升级工作无关。</li><li>AI 实际运行时间只来自历史快照；未记录的实时耗时未知，不补造。</li><li>“最终线”只保留最终结果；“全部尝试”包括废弃旧线与正式回档；两者不可混为同一分母。</li></ul></section>

<section class="section"><div class="section-head"><div><div class="label">04 / HOW TO JUDGE PROGRESS</div><h2><em>④</em>我们怎样判断“变好了”</h2></div></div>
<div class="grid g3"><div class="card"><h3>看重复错误</h3><p>同类错误是否减少：无保护的残血角色、低命中赌局、菜单盲按、忘记时间魔法口径。经验库中每条应用的 outcome 与 violation 用来追踪；使用日志记录错误归因。</p></div><div class="card"><h3>看经验是否被检索与应用</h3><p>不是“记过就等于会用”；若错误再次发生，要判断是知识缺失、检索失败、判断错误、观察错误、操作失误还是不可控随机。</p></div><div class="card"><h3>不看单一指标</h3><p>回合数受地图、路线、资源与随机性影响。章节长度本身不能证明能力提升。</p></div></div></section>'''
    write("lab.html", page("AI 成长与观察室", "lab.html", body))


# ---------------------- gallery ----------------------
def build_gallery():
    cids = [c["id"] for c in CH if any(s["chapter_id"] == c["id"] for s in SHOTS)]
    opts = "".join(f'<option value="{e(cid)}">{e(chapter_display(CH_BY[cid]))} · {e(CH_BY[cid]["title_zh"])}</option>' for cid in cids)
    cats = sorted(set(s["category"] for s in SHOTS), key=lambda x: list(CAT_LABEL).index(x) if x in CAT_LABEL else 99)
    items = []
    for s in SHOTS:
        ch = CH_BY.get(s["chapter_id"], {})
        names = "、".join(CHAR_BY[c]["name_zh"] for c in s.get("character_ids", []) if c in CHAR_BY)
        cap = s.get("caption_zh") or ""
        tl = TL_BY.get(s.get("timeline_id"))
        old_chip = '<span class="chip ghost">旧时间线</span>' if (tl and tl.get("status") in ("abandoned", "failed", "superseded")) else ''
        items.append(f'''<figure class="shot js-item" data-g-gallerychapter="{e(s["chapter_id"])}" data-g-gallerycat="{e(s["category"])}" data-q="{e(cap+' '+ch.get('title_zh','')+' '+names+' '+s['highlight_set'])}"><a href="{e(s["file"])}"><img src="{e(s["file"])}" alt="{e(cap[:100])}" loading="lazy"></a><figcaption>{e(cap)}<div class="tags"><span class="chip ghost">{e(chapter_display(ch))} · {e(ch.get("title_zh",""))}</span><span class="chip">{e(CAT_LABEL.get(s["category"],s["category"]))}</span>{old_chip}{('<span class="chip ghost">'+e(names)+'</span>') if names else ''}</div></figcaption></figure>''')
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">07 / SCREENSHOT GALLERY</div><h1>精彩截图画廊</h1><p class="lede">{len(SHOTS)} 张真实 mGBA 原生截图，来自 <code>screenshots/highlights/*/highlights.json</code>。按章节、类型、角色或关键词筛选；旧线图（如第8章旧高亮）保留不删。</p><div class="alert">类型标签按文件/图注关键词动态推断，属于检索辅助；原始图注（旧 items 的 event/why，新 images 的 caption）完整保留。截图本身未经修改。</div></div></header>
<div class="filter-scope"><div class="filters"><select class="js-select" data-group="gallerychapter" aria-label="按章节筛选"><option value="">全部章节</option>{opts}</select>''' + ''.join(f'<button class="btn js-filter" data-group="gallerycat" data-val="{e(c)}">{e(CAT_LABEL.get(c,c))} {sum(1 for s in SHOTS if s["category"]==c)}</button>' for c in cats) + '''<input class="js-search" type="search" placeholder="搜索图注 / 角色 / 事件…" aria-label="搜索截图"><span class="small js-count"></span></div>
<div class="gallery">''' + ''.join(items) + '</div></div>'
    write("gallery.html", page("精彩截图画廊", "gallery.html", body))


# ---------------------- saves ----------------------
def build_saves():
    s = SAVES["summary"]; cur = CUR["recovery_point"]
    groups = ''.join(f'<tr><td>{g["count"]}</td><td><code>{e(g["sha256"][:16])}…</code></td><td>{e(", ".join((next(x["path"] for x in SAVES["entries"] if x["id"] == i).split("/")[-1] for i in g["ids"][:4])))}…</td></tr>' for g in SAVES["duplicate_groups"])
    rows = []
    for x in sorted(SAVES["entries"], key=lambda z: z["path"]):
        rows.append(f'<tr data-q="{e((x["path"]+" "+(x["chapter_id"] or "")+" "+x["purpose"]+" "+x["status"]).lower())}"><td><code>{e(x["path"].split("/")[-1])}</code></td><td>{e(x.get("chapter_id") or "?")}</td><td>{e(x.get("turn") or "?")}</td><td>{e(x["purpose"])}</td><td>{e(x["status"])}</td><td>{x["bytes"]} B</td><td class="mono small">{e(x["sha256"][:16])}…</td></tr>')
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">08 / SAVES &amp; TECHNICAL EVIDENCE</div><h1>存档与技术档案</h1><p class="lede">共 <b>{s["total_files"]}</b> 个状态/游戏内存档，合计 <b>{s["total_bytes"]/1048576:.1f} MiB</b>；其中 Git 跟踪 <b>{s["tracked_files"]}</b> 个。每个都记录 SHA-256、章节/回合推断、用途、时间线与是否当前恢复点。</p><div class="alert green"><strong>当前恢复点：</strong><code>{e(cur)}</code> · {e(CUR["status_label"])} · {chapter_display(CUR_CH)}第{CUR["turn"]}回合。恢复时优先加载它，<b>不要用更早的起点重复已完成动作</b>。统一恢复入口：<code>python tools/resume.py --check</code>（需用户允许才 --load）。</div><div class="alert">本清单只读生成，未删除、未搬移、未修改任何存档；存档仍由原有 mGBA 工具管理。新时间线不再仅靠文件名推断：登记表见 <a href="time-magic.html">时间魔法页</a> 与 <code>data/timelines.json</code>。</div></div></header>
<div class="grid g4"><div class="stat"><span class="num">{s["total_files"]}</span><span class="cap">清单内文件</span></div><div class="stat"><span class="num">{s["unique_sha256"]}</span><span class="cap">唯一 SHA-256</span></div><div class="stat"><span class="num">{s["duplicate_groups"]}</span><span class="cap">重复组（勿删，待确认）</span></div><div class="stat"><span class="num">{s["duplicate_wasted_bytes"]/1048576:.2f} MiB</span><span class="cap">清单内重复浪费</span></div><div class="stat"><span class="num">{s["local_backups_untracked"]["files"]}</span><span class="cap">本机 backups（未跟踪）</span></div><div class="stat"><span class="num">{s["local_backups_untracked"]["bytes"]/1048576:.1f} MiB</span><span class="cap">本机 backups 体积</span></div></div>
<p class="small">长期策略：不删除历史；若要增量归档，先按 SHA-256 去重并保留一份内容+路径清单，再经用户确认后只移除重复副本，且不改写 Git 历史。</p>
<section class="section"><div class="section-head"><div><div class="label">01 / CURRENT</div><h2><em>①</em>当前恢复点与游戏内存档</h2></div></div>
<table><thead><tr><th>路径</th><th>章节</th><th>回合</th><th>用途</th><th>状态</th></tr></thead><tbody>{''.join(f'<tr><td><code>{e(x["path"])}</code></td><td>{e(x.get("chapter_id") or "?")}</td><td>{e(x.get("turn") or "?")}</td><td>{e(x["purpose"])}</td><td>{e(x["status"])}</td></tr>' for x in SAVES["entries"] if x["status"]=="current" or x["kind"]=="gba_save")}</tbody></table></section>
<section class="section"><div class="section-head"><div><div class="label">02 / DUPLICATES</div><h2><em>②</em>重复内容组（不删除）</h2></div></div>{'<table><thead><tr><th>相同内容份数</th><th>SHA-256 前缀</th><th>示例文件</th></tr></thead><tbody>'+groups+'</tbody></table>' if groups else '<div class="alert">当前索引无重复内容组。</div>'}</section>
<section class="section"><div class="section-head"><div><div class="label">03 / FULL INDEX</div><h2><em>③</em>全部存档索引</h2></div><span class="small">可搜索文件路径/章节/用途/状态</span></div>
<div class="filter-scope"><div class="filters"><input class="js-search" type="search" placeholder="搜索保存文件名、章节、用途…" aria-label="搜索存档"><span class="small js-count"></span></div>
<details><summary>展开 {len(rows)} 行存档索引（来自 data/saves_index.json）</summary><table id="savetable"><thead><tr><th>文件</th><th>章节</th><th>回合</th><th>用途</th><th>状态</th><th>大小</th><th>SHA-256</th></tr></thead><tbody>{''.join(rows)}</tbody></table></details></div>
<p class="small">推断规则：文件名前缀 <code>chNN</code>/<code>FE7_chNN</code> → 章节；<code>_tN</code>/<code>turnN</code> → 回合；用途/状态是启发式，不确定处写 ?；历史分支前缀来自 <code>data/timelines.json</code>。当前恢复点来自 <code>data/current_state.json</code>；校验值同时记录在 current_state 与 saves_index。完整 JSON：<a href="data/saves_index.json">data/saves_index.json</a>。</p></section>'''
    write("saves.html", page("存档与技术档案", "saves.html", body))


# ---------------------- lore ----------------------
def build_lore():
    pl = ''.join(f'<div class="card"><div class="label">{e(p["id"])} · 首次已知 {e(CH_BY[p["first_known_chapter"]]["title_zh"])}</div><h3>{e(p["name_zh"])}</h3><p>{e(p["summary_zh"])}</p></div>' for p in LORE["places"])
    terms = ''.join(f'<div class="card"><div class="label">{e(t["id"])}</div><h3>{e(t["name_zh"])}</h3><p>{e(t["definition_zh"])}</p>{("<p class=small>"+e(t["note_zh"])+"</p>") if t.get("note_zh") else ""}</div>' for t in LORE["terms"])
    quotes = ''.join(f'<blockquote>“{e(quote_text(q))}”<br><span class="small">— {e(CHAR_BY.get(q["speaker"],{}).get("name_zh", q["speaker"]))} · {e(CH_BY[q["chapter_id"]]["title_zh"])}<br>{e(q["context_zh"])}<br><span class="mono">原句：{e(q["text_zh"])}</span></span></blockquote>' for q in LORE["quotes"])
    rels = ''.join(f'<li><a href="characters.html#{e(r["from"])}">{e(CHAR_BY.get(r["from"],{}).get("name_zh",r["from"]))}</a> ↔ <a href="characters.html#{e(r["to"])}">{e(CHAR_BY.get(r["to"],{}).get("name_zh",r["to"]))}</a> · {e(r["type_zh"])} · {e(r["note_zh"])}</li>' for r in LORE["relationships"])
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">09 / LORE SO FAR</div><h1>剧情百科</h1><p class="lede">只收录本局已经遇到、读到或确认的内容。<b>不提前引入未来剧情、未发现的人物与机制</b>；未确认的信息不写成事实。</p></div></header>
<div class="alert">版本：{e(LORE["schema_version"])} · 更新：{e(LORE["updated_at"])} · {e(LORE["scope_note_zh"])}</div>
<section class="section"><div class="section-head"><div><div class="label">01 / PLACES &amp; FACTIONS</div><h2><em>①</em>地名与势力</h2></div></div><div class="grid g3">{pl}</div></section>
<section class="section"><div class="section-head"><div><div class="label">02 / TERMS</div><h2><em>②</em>术语与机制</h2></div></div><div class="grid g3">{terms}</div></section>
<section class="section"><div class="section-head"><div><div class="label">03 / QUOTES</div><h2><em>③</em>记得住的台词</h2></div></div>{quotes}<p class="small">以上为中文译文，英文原句与上下文见各章旧战报；不冒充官方译文。</p></section>
<section class="section"><div class="section-head"><div><div class="label">04 / RELATIONSHIPS</div><h2><em>④</em>人物关系</h2></div></div><ul>{rels}</ul></section>'''
    write("lore.html", page("剧情百科", "lore.html", body))


# ---------------------- journal (Markdown -> HTML) ----------------------
def md_inline(text):
    t = html.escape(text)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    return t


def md_to_html(md, base=""):
    lines = md.splitlines()
    out = []; para = []; in_ul = False; in_ol = False; in_code = False; code = []
    def flush_para():
        nonlocal para
        if para:
            out.append('<p>' + md_inline(' '.join(para)) + '</p>'); para = []
    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul: out.append('</ul>'); in_ul = False
        if in_ol: out.append('</ol>'); in_ol = False
    for line in lines:
        if line.strip().startswith('```'):
            if in_code:
                out.append('<pre>' + html.escape('\n'.join(code)) + '</pre>'); code = []; in_code = False
            else:
                flush_para(); close_lists(); in_code = True
            continue
        if in_code:
            code.append(line); continue
        if not line.strip():
            flush_para(); close_lists(); continue
        if line.startswith('#'):
            flush_para(); close_lists()
            m = re.match(r'^(#{1,6})\s+(.*)$', line)
            if m:
                n = len(m.group(1)); out.append(f'<h{min(n,4)}>{md_inline(m.group(2))}</h{min(n,4)}>')
            continue
        if line.strip() in ('---', '***'):
            flush_para(); close_lists(); out.append('<hr>'); continue
        if line.lstrip().startswith('> '):
            flush_para(); close_lists(); out.append('<blockquote>' + md_inline(line.lstrip()[2:]) + '</blockquote>'); continue
        m = re.match(r'^\s*[-*]\s+(.*)$', line)
        if m:
            flush_para()
            if in_ol: out.append('</ol>'); in_ol = False
            if not in_ul: out.append('<ul>'); in_ul = True
            out.append('<li>' + md_inline(m.group(1)) + '</li>'); continue
        m = re.match(r'^\s*\d+[.)]\s+(.*)$', line)
        if m:
            flush_para()
            if in_ul: out.append('</ul>'); in_ul = False
            if not in_ol: out.append('<ol>'); in_ol = True
            out.append('<li>' + md_inline(m.group(1)) + '</li>'); continue
        if line.startswith('|') and '|' in line[1:]:
            flush_para(); close_lists(); out.append('<p class="mono small">' + md_inline(line) + '</p>'); continue
        para.append(line.strip())
    flush_para(); close_lists()
    return '\n'.join(out)


def build_journal():
    files = sorted(JOURNAL_DIR.glob("*.md"), reverse=True) if JOURNAL_DIR.exists() else []
    entries = []
    for f in files:
        md = f.read_text(encoding="utf-8")
        title = next((re.sub(r'^#\s*', '', l).strip() for l in md.splitlines() if l.startswith('# ')), f.stem)
        first = next((re.sub(r'^[#>\-*\s]+', '', l).strip() for l in md.splitlines() if l.strip() and not l.startswith('#') and not l.startswith('>')), "")
        body = f'''<div class="pathlinks"><a href="index.html">← 日记索引</a></div><div class="kicker">JOURNAL · {e(f.stem)}</div><article class="journal">{md_to_html(md)}</article><div class="pathlinks"><a href="index.html">← 返回日记索引</a></div>'''
        write(f"journal/{f.stem}.html", page(f"战地日记 · {f.stem}", "", body, base="../"))
        entries.append((f, title, first))
    rows = ''
    for f, title, first in entries:
        rows += f'<a class="card" href="{e(f.stem)}.html"><div class="label">JOURNAL · {e(f.stem)}</div><h3>{e(title)}</h3><p class="small">{e(first[:140])}</p><span class="small">阅读全文 →</span></a>'
    if not rows:
        rows = '<div class="alert">暂无日记。</div>'
    # 2.1 diary index explaining voice + new entry conventions
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">JOURNAL INDEX</div><h1>Mark 的战地日记</h1><p class="lede">第一人称的军师手记：不是战报的数字复读，而是 Mark 看到的人、心里的犹豫、战后的感受与对下一章的念想。每篇都有可直接在网页阅读的独立页面与离线目录。</p><div class="alert">记录规范（从第14章及后续）：客观过程/数字/证据放 <a href="../chapters/ch14.html">章节档案</a> 与战报；日记只写第一人称视角与人物感受，不重复整份战报。新增 <code>journal/YYYY-MM-DD.md</code> 后重建即可生成网页。</div></div></header>
<div class="grid g2">{rows}</div>
<p class="small">原始 Markdown 保留在 <code>journal/</code>；网页由 <code>tools/build_archive.py</code> 生成。旧日记中的英文人名属于历史原文，新日记按中文译名表写作。</p>'''
    write("journal/index.html", page("Mark 的战地日记", "", body, base="../"))


# ---------------------- reports index ----------------------
def build_reports_index():
    rows = ""
    for c in CH:
        hl = f'<a href="../{e(c["highlights"])}">高亮元数据</a>' if c.get("highlights") else "—"
        if c.get("report_html"):
            legacy = f'<a href="../{e(c["report_html"])}">旧版完整战报（HTML，历史原文）</a>'
        elif c.get("status") == "cleared":
            legacy = '<span class="small">以统一章节档案为正式战报（无旧式 HTML）</span>'
        else:
            legacy = '<span class="small">尚未通关 / 尚未生成</span>'
        rows += f'<tr><td>{e(chapter_display(c))}</td><td><a href="../chapters/{e(c["id"])}.html">{e(c["title_zh"])}</a></td><td>{legacy}</td><td>{hl}</td></tr>'
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">REPORTS INDEX</div><h1>战报档案</h1><p class="lede">每章的<b>自动生成「统一章节档案」</b>就是正式战报（章节档案 → 复盘 → 证据/存档），不要求为未来新章重复写旧式 HTML。已有旧战报全文作为<b>历史原文</b>保留，不删改。</p></div></header>
<div class="alert"><strong>正式战报规则：</strong>新章节只需维护 <code>data/</code>、真实截图与日记，统一章节档案即正式战报；<code>report_html</code> 是可选的旧式/额外叙事链接，不再强制。已通关但无 <code>report_html</code> 的章节显示“以统一章节档案为正式战报”，不会误标为未通关。旧战报原文保留写作当时的口径与失败线。</div>
<table><thead><tr><th>章节编号</th><th>章节档案（统一模板 · 正式战报）</th><th>旧式完整战报（可选历史原文）</th><th>高亮元数据</th></tr></thead><tbody>{rows}</tbody></table>
<p class="small">日记网页：<a href="../journal/index.html">Mark 的战地日记索引</a>（第一人称全文，不带原始 Markdown 入口）。</p>'''
    write("reports/index.html", page("战报档案", "campaign.html", body, base="../"))


# ---------------------- manifest / README ----------------------
def build_manifest(pages):
    src = {}
    for p in sorted(DATA.glob("*.json")):
        if p.name == "manifest.json": continue
        src[p.name] = {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size}
    evp = DATA / "events.jsonl"
    src["events.jsonl"] = {"sha256": hashlib.sha256(evp.read_bytes()).hexdigest(), "bytes": evp.stat().st_size}
    if USAGE_PATH.exists():
        src["experience_usage.jsonl"] = {"sha256": hashlib.sha256(USAGE_PATH.read_bytes()).hexdigest(), "bytes": USAGE_PATH.stat().st_size}
    man = {
        "schema_version": SCHEMA_VERSION, "generated_at": GENERATED, "current_state_updated_at": CUR.get("updated_at"),
        "generator": "tools/build_archive.py", "source_data": src,
        "counts": {"chapters": len(CH), "cleared": len(CLEARED), "in_progress": len(IN_PROGRESS), "characters": len(CHARS),
                   "events": len(EVENTS), "experiences": len(EXPS_LIST), "screenshots": len(SHOTS), "saves": len(SAVES["entries"]),
                   "saves_unique_sha256": SAVES["summary"]["unique_sha256"], "audit_findings": len(AUDIT),
                   "timelines": len(TIMELINES), "avatars": len(AVATARS), "experience_usage": len(USAGE), "journal_entries": len(list(JOURNAL_DIR.glob("*.md"))) if JOURNAL_DIR.exists() else 0,
                   "pages": len(pages)},
        "pages": pages,
        "notes_zh": ["data/ 是网站与统计的单一事实源；markdown 原文保留为历史叙述。",
                      "current_state.json 是人工/只读确认的快照，不是实时传感数据；网页显示 is_live=false。",
                      "构建只读 data/、highlights、journal、avatars 与 assets，不触碰 saves/、roms/、logs/。",
                      "页面/角色/统计均动态生成；测试不依赖当前章节编号或具体数量。"],
    }
    (DATA / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_readme_status():
    rp = ROOT / "README.md"
    if not rp.exists(): return
    text = rp.read_text(encoding="utf-8")
    start = "<!-- ARCHIVE_STATUS_START -->"; end = "<!-- ARCHIVE_STATUS_END -->"
    if start not in text or end not in text: return
    losses = "、".join(f"{CHAR_BY.get(x['character_id'],{}).get('name_zh',x['character_id'])}（{CH_BY[x['chapter_id']]['title_zh']} · 第{x['turn']}回合）" for x in TM.get("permanent_losses", [])) or "无"
    cur_label = CUR.get("status_label") or MODE_LABEL.get(CUR.get("mode"), "未知")
    block = "\n".join([
        start,
        "## 冒险档案馆 2.1 · 自动状态",
        "",
        f"> 此块由 `tools/build_archive.py` 从 `data/` 自动生成；生成时间 **{GENERATED}**。数据源：[data/current_state.json](data/current_state.json) · [data/chapters.json](data/chapters.json) · [data/manifest.json](data/manifest.json)。**这不是实时直播**；游戏状态为快照 `{cur_label}`。",
        "",
        f"- **当前**：{CUR_CH['title_zh']} · 第 {CUR['turn']} 回合 · `{CUR.get('phase','')}`；恢复点 `{CUR['recovery_point']}`。",
        f"- **已通关**：{len(CLEARED)} 章（含序章）；进行中 {len(IN_PROGRESS)} 章；最终线永久损失 **{len(TM.get('permanent_losses', []))}**（{losses}）；正式时间魔法累计 **{TM['formal_total']}** 次（每章上限 {TM.get('limit_per_chapter')}）。",
        f"- **数据规模**：{len(CHARS)} 位角色 · {len(EVENTS)} 条语义事件 · {len(EXPS_LIST)} 条经验 · {len(SHOTS)} 张精选截图 · {len(SAVES['entries'])} 个存档索引 · {len(TIMELINES)} 条时间线。",
        f"- **在线入口**：{_readme_status_links()} · [角色名册](https://abeliota.github.io/fe7-ai-adventure/characters.html) · [战地日记](https://abeliota.github.io/fe7-ai-adventure/journal/index.html)。",
        "- **文档**：[审计报告](docs/audit_report.md) · [2.1 升级计划](docs/upgrade_plan_2.1.md) · [2.1.1 修复补丁](docs/patch_2.1.1.md) · [数据字典](docs/data_schema.md) · [长期工作规范](docs/AGENT_WORKFLOW.md) · [中文译名表](memory/translation_glossary.md)。",
        "- **历史/恢复**：旧版手工长卷保留在 [archive/handcrafted_index_through_ch13.html](archive/handcrafted_index_through_ch13.html)；旧恢复手册归档在 [archive/session_resume_through_ch13.md](archive/session_resume_through_ch13.md)（旧命令勿执行）；现行恢复入口为 `tools/resume.py --check` 与 [memory/session_resume.md](memory/session_resume.md)；`memory/characters.md`、`game_progress.md` 为历史原文。",
        end,
    ])
    text = re.sub(re.escape(start) + r".*?" + re.escape(end), block, text, flags=re.S)
    rp.write_text(text, encoding="utf-8")


def main():
    build_index(); build_campaign(); build_chapters(); build_characters(); build_character_pages()
    build_chronicle(); build_time_magic(); build_experiences(); build_lab(); build_gallery(); build_saves(); build_lore()
    build_journal(); build_reports_index()
    pages = ["index.html", "campaign.html", "characters.html", "chronicle.html", "time-magic.html", "experiences.html",
             "experience-lookup.html", "lab.html", "gallery.html", "saves.html", "lore.html", "reports/index.html",
             "journal/index.html"] + [f"chapters/{c['id']}.html" for c in CH] + [f"characters/{c['id']}.html" for c in CHARS]
    if JOURNAL_DIR.exists():
        pages += [f"journal/{f.stem}.html" for f in sorted(JOURNAL_DIR.glob("*.md"))]
    build_manifest(pages)
    update_readme_status()
    print("built", len(pages), "pages + assets/archive.css, assets/archive.js; manifest updated")


if __name__ == "__main__":
    main()
