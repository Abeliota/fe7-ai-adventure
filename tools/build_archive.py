#!/usr/bin/env python3
"""Generate the FE7-AI-Adventure archive website from data/*.json.

Reads only data/ and highlights; writes root pages and chapters/*.html.
Never touches saves, emulator state, ROMs or logs.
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
TZ = timezone(timedelta(hours=8))
SCHEMA_VERSION = "2.0.0"
GENERATED = datetime.now(TZ).replace(microsecond=0).isoformat()


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def e(v):
    return html.escape("" if v is None else str(v), quote=True)


def tag(text, cls=""):
    return f'<span class="tag {e(cls)}">{e(text)}</span>'


def extras(*args):
    return "".join(args)


# ---------- global data ----------
CH = load("chapters.json")
CH_BY = {c["id"]: c for c in CH}
CUR = load("current_state.json")
TM = load("time_magic.json")
CHARS = load("characters.json")["characters"]
CHAR_BY = {c["id"]: c for c in CHARS}
EXPS = load("experiences.json")
EXPS_LIST = EXPS["experiences"]
EVENTS = [json.loads(l) for l in (DATA / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
SHOTS = load("screenshots.json")["images"]
SAVES = load("saves_index.json")
METRICS = load("metrics.json")
AUDIT = load("audit_findings.json")["findings"]
LORE = load("lore.json")

CLEARED = [c for c in CH if c["status"] == "cleared"]
IN_PROGRESS = [c for c in CH if c["status"] == "in_progress"]
LATEST = CLEARED[-1]
CUR_CH = CH_BY[CUR["chapter_id"]]
PARTY_IDS = {p["character_id"] for p in CUR["party"]}
EVENT_TYPES = {
    "time_magic_reload": "时间魔法", "boss_breakthrough": "关键击破", "boss_defeated": "Boss 击破",
    "objective_complete": "目标完成", "side_chapter_missed": "战略失利", "permanent_death": "永久阵亡",
    "recruit": "角色加入", "level_up": "升级", "forecast_scouted": "预测侦察", "rescue_drop": "救援/放下",
    "item_use": "道具", "boss_damage": "Boss 伤害", "rescue_save": "救援保命", "boss_counter_kill": "反击收尾",
    "chapter_start": "章节开始", "pause": "暂停", "boss_breakthrough": "关键击破",
}
STATUS_LABEL = {"cleared": "已通关", "in_progress": "进行中", "unknown": "未知", "abandoned": "已放弃"}
CAT_LABEL = {"通关": "通关", "升级": "升级", "救援": "救援", "角色加入": "角色加入", "Boss击破": "Boss 击破", "濒死": "濒死", "战斗预测": "战斗预测", "剧情/战场": "剧情 / 战场"}


def page(title, active, body, base="", desc=""):
    nav = [("index.html", "首页"), ("campaign.html", "战役卷宗"), ("characters.html", "英雄名册"),
           ("chronicle.html", "冒险编年史"), ("time-magic.html", "时间魔法"), ("experiences.html", "经验库"),
           ("lab.html", "观察室"), ("gallery.html", "截图画廊"), ("saves.html", "存档档案"), ("lore.html", "剧情百科")]
    links = "".join(f'<a class="{"on" if f == active else ""}" href="{base}{f}">{e(n)}</a>' for f, n in nav)
    desc = desc or "军师 Mark 的《火焰纹章：烈火之剑》冒险档案馆：真实游玩、真实失败、可追溯的战报与经验。"
    html_txt = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · 军师 Mark 的战地手记</title>
<meta name="description" content="{e(desc)}">
<meta name="generator" content="tools/build_archive.py; schema {SCHEMA_VERSION}">
<link rel="stylesheet" href="{base}assets/archive.css">
<script defer src="{base}assets/archive.js"></script>
</head><body>
<div class="topline"><div class="wrap"><span><span class="dot"></span><b>FIELD LOG / 第14章</b> · 利基亚 · 2026.12</span><span>由 data/ 自动生成 · 非实时直播 · 最近观测 {e(CUR["observed_at"])}</span></div></div>
<div class="wrap">
<nav class="nav"><a class="brand" href="{base}index.html"><span class="seal">军师<br>手记</span><span><strong>烈火之剑 · 冒险档案馆</strong><small>Mark's Tactician Field Archive</small></span></a><div class="navlinks">{links}</div></nav>
{body}
</div>
<footer class="foot"><div class="wrap"><div>火焰纹章：烈火之剑 · 军师 Mark 的战地手记 · 冒险档案馆 2.0<br>原始截图来自真实 mGBA 运行画面；数据缺失标为“未知”，不补造历史。</div><div class="backtop">生成时间 {e(GENERATED)}<br><a href="{base}archive/handcrafted_index_through_ch13.html">旧版手工长卷（截至第13章）</a> · <a href="{base}reports/index.html">战报档案</a> · <a href="{base}README.md">README</a></div></div></footer>
</body></html>'''
    return html_txt


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def status_chip(ch):
    lab = STATUS_LABEL.get(ch["status"], ch["status"])
    return tag(lab, ch["status"])


def chapter_stats_line(c):
    parts = []
    if c["status"] == "cleared":
        parts.append("通关")
        if c.get("turns") is not None:
            parts.append(f"{c['turns']} 回合")
        if c.get("survivors") is not None and c.get("party_total") is not None:
            parts.append(f"{c['survivors']}/{c['party_total']} 存活")
        if c.get("formal_time_magic_used") is not None:
            parts.append(f"正式时间魔法 {c['formal_time_magic_used']}/5")
    else:
        parts.append("进行中")
        parts.append(f"第 {c.get('turns') or '?'} 回合")
    return " · ".join(parts)


def fmt_formal(v):
    if v is None:
        return '<span class="small">未记录（旧规则）</span>'
    return f"{v}/5"


def fmt_unknown(v):
    return '<span class="small">未知 / 未记录</span>' if v in (None, "") else e(v)


# ---------- build: index ----------
def build_index():
    ev_sorted = sorted(EVENTS, key=lambda x: (CH_BY[x["chapter_id"]]["order"], x.get("turn") or 0))
    recent_events = ev_sorted[-6:][::-1]
    team = "".join(
        f'<a class="chip" href="characters.html#{e(p["character_id"])}">{e(p["name_zh"])} <span class="small">{e(p["pos"])} · HP{p["hp"]}/{p["max_hp"]}</span></a>'
        for p in CUR["party"])
    recent_shots = [s for s in SHOTS if s["highlight_set"] == "chapter13"][:5]
    shots_html = "".join(
        f'<figure class="shot"><a href="{e(s["file"])}"><img src="{e(s["file"])}" alt="{e(s["caption_zh"][:80])}" loading="lazy"></a><figcaption>{e(s["caption_zh"])}</figcaption></figure>'
        for s in recent_shots)
    recent_ev_html = "".join(
        f'<div class="ev"><div class="when">{e(CH_BY[x["chapter_id"]]["title_zh"])} · {("第"+str(x["turn"])+"回合") if x.get("turn") else "回合未知"} · {e(EVENT_TYPES.get(x["type"], x["type"]))}</div><div class="what">{e(x["title_zh"])}</div><p>{e(x["summary_zh"])}</p></div>'
        for x in recent_events)
    body = f'''
<header class="hero">
 <div>
  <div class="kicker">FE7 · 军师 Mark 的冒险档案馆 · 2.0</div>
  <h1>每一步都算过，<br><em>每一次失败也留下。</em></h1>
  <p class="lede">这里不是通关炫耀页，而是一座持续更新的冒险档案馆。十四场已结束的战役、五个有名字的时间线、十次正式时间魔法、三十八个已遇到的人物、以及一百三十八张真实截图——按章节、角色与事件记录。当前游戏在 <strong>{e(CUR_CH["title_zh"])}</strong> 的第 {CUR["turn"]} 回合<strong>暂停</strong>，等军师回去继续。</p>
  <blockquote class="quote">“去拉乌斯吧。达兰……拉乌斯侯爵知道一切。”<small>海尔曼 · 第13章 寻求真实 · 中文译文</small></blockquote>
  <div class="buttons"><a class="btn primary" href="chapters/{e(CUR["chapter_id"])}.html">当前章节档案 →</a><a class="btn" href="campaign.html">战役卷宗</a><a class="btn" href="chapters/{e(LATEST["id"])}.html">最近通关 · 第13章</a><a class="btn" href="archive/handcrafted_index_through_ch13.html">旧版手工长卷</a></div>
  <div class="chips"><span class="chip hot">当前状态：{e(CUR["status_label"])}</span><span class="chip">恢复点 <code>{e(CUR["recovery_point"].split("/")[-1])}</code></span><span class="chip">is_live=false · 非实时</span></div>
 </div>
 <div class="hero-panel"><a href="chapters/ch13.html"><img src="screenshots/highlights/chapter13/ch13_03_hector_wolf_beil_forecast.png" alt="第13章：赫克托尔用沃夫拜尔对博伊斯的预测，Mt14 / Hit71。"></a><div class="cap"><strong>第13章 · 寻求真实。</strong> 第36回合，赫克托尔用沃夫拜尔对高防 Boss 博伊斯打出 <b>Mt14 / Hit71</b>。数据来自真实预测面板。</div></div>
</header>

<section class="section"><div class="section-head"><div><div class="label">00 / RIGHT NOW</div><h2><em>00</em>此刻的战况</h2></div><a href="saves.html">存档与技术档案 →</a></div>
<div class="alert red"><strong>已暂停，不是直播。</strong> 最近观测/保存时间：<b>{e(CUR["observed_at"])}</b>。{e(CUR["progress_zh"])}</div>
<div class="grid g4">
 <div class="stat green"><span class="num">{len(CLEARED)}</span><span class="cap">已通关章节<br>含序章</span></div>
 <div class="stat"><span class="num">{len(IN_PROGRESS)}</span><span class="cap">进行中章节<br>{e(CUR_CH["title_zh"])}</span></div>
 <div class="stat red"><span class="num">1</span><span class="cap">最终线永久损失<br>塞拉 · 琳篇 T79</span></div>
 <div class="stat"><span class="num">10</span><span class="cap">正式时间魔法累计<br>Ch8 2 · Ch9 2 · Ch10 4 · Ch12 1 · Ch13 1</span></div>
 <div class="stat"><span class="num">?</span><span class="cap">普通悔棋全量<br>未逐条标记 · 仅列有证据的例子</span></div>
 <div class="stat"><span class="num">{len(EXPS_LIST)}</span><span class="cap">结构化经验<br>含应用/违反记录</span></div>
 <div class="stat"><span class="num">{len(SHOTS)}</span><span class="cap">精选真实截图<br>来自 highlights.json</span></div>
 <div class="stat"><span class="num">{len(CHARS)}</span><span class="cap">已遇到/已记录角色<br>不把未加入当阵亡</span></div>
</div></section>

<section class="section"><div class="section-head"><div><div class="label">01 / THE ARCHIVE</div><h2><em>01</em>档案馆入口</h2></div><span class="small">所有页面由同一份 data/ 生成</span></div>
<div class="grid g3">
 <a class="card" href="campaign.html"><div class="label">CAMPAIGN DOSSIERS</div><h3>战役卷宗</h3><p>15个章节条目（序章–第14章）。筛选“已通关/进行中”，看目标、回合、存活、永久损失与正式时间魔法。每章有统一结构化档案与旧战报全文。</p></a>
 <a class="card" href="characters.html"><div class="label">ROSTER &amp; GROWTH</div><h3>英雄名册</h3><p>当前11人队伍、琳篇同伴与已遇敌方/NPC；等级/HP/EXP快照按章节保存，旧快照不会被覆盖。塞拉的琳篇阵亡与艾利乌德篇状态分开记录。</p></a>
 <a class="card" href="chronicle.html"><div class="label">CHRONICLE</div><h3>冒险编年史</h3><p>{len(EVENTS)}条语义事件：Boss击破、角色加入、升级、救援、正式时间魔法、暂停与反馈。原始按键日志不混在这里。</p></a>
 <a class="card" href="time-magic.html"><div class="label">TIME MAGIC &amp; BRANCHES</div><h3>时间魔法与平行时间线</h3><p>10次正式时间魔法逐条列出：谁阵亡、原因、回档点、新方案、结果与额度。普通悔棋另列五类，不混算。</p></a>
 <a class="card" href="experiences.html"><div class="label">PROCEDURAL MEMORY</div><h3>军师的战术经验库</h3><p>{len(EXPS_LIST)}条可追溯经验：先看预测、高防Boss破防、Rescue组合、低命中赌局、记账规则……每条带来源、反例、应用/违反。</p></a>
 <a class="card" href="lab.html"><div class="label">AI OBSERVATORY</div><h3>AI 成长与观察室</h3><p>关卡回合、存活、损失、正式时间魔法与效率快照。明确区分最终线/全部尝试、游戏内PLAY TIME/AI运行时间、非缓存输入/缓存/输出。</p></a>
 <a class="card" href="gallery.html"><div class="label">GALLERY</div><h3>精彩截图画廊</h3><p>{len(SHOTS)}张真实 mGBA 截图；可按章节、类型、角色检索，保留旧线旧图（如第8章旧时间线高亮）。</p></a>
 <a class="card" href="saves.html"><div class="label">SAVES &amp; EVIDENCE</div><h3>存档与技术档案</h3><p>{SAVES["summary"]["total_files"]}个状态/游戏内存档的 SHA-256 清单、用途与时间线；标注当前恢复点与重复组。只列清单，不搬移、不删除。</p></a>
 <a class="card" href="lore.html"><div class="label">LORE SO FAR</div><h3>剧情百科</h3><p>只收录已遇到/已读到的内容：地名、势力、术语、对白与人物关系；未来剧情与未确认信息不提前写入。</p></a>
</div></section>

<section class="section"><div class="section-head"><div><div class="label">02 / LAST CLEAR &amp; NEXT STEP</div><h2><em>02</em>最近通关与恢复点</h2></div><a href="chapters/ch13.html">第13章统一档案 →</a></div>
<div class="two-col"><div class="card"><div class="chips"><span class="chip ok">已通关</span><span class="chip">第50回合 · 压制城门(2,10)</span><span class="chip">11/11存活</span><span class="chip">PLAY TIME 46:14.22</span><span class="chip hot">正式时间魔法 1/5</span></div><h3>{e(LATEST["title_zh"])} <span class="small">/ {e(LATEST["title_en"])}</span></h3><p>{e(LATEST["mvp"])}：{e(LATEST["mvp_basis"])}</p><p>最大失误：{e(LATEST["biggest_mistake"])}</p><div class="buttons"><a class="btn primary" href="chapters/ch13.html">阅读结构化章节档案 →</a><a class="btn" href="reports/chapter13.html">完整历史战报（HTML）</a><a class="btn" href="time-magic.html#ch13">本章时间魔法</a></div></div>
<div class="side"><h3>下一次继续</h3><dl class="kv"><dt>状态</dt><dd>{e(CUR["status_label"])}</dd><dt>章节</dt><dd>{e(CUR["chapter_title_zh"])} · 第{CUR["turn"]}回合 · {e(CUR["phase"])}</dd><dt>恢复点</dt><dd><code>{e(CUR["recovery_point"])}</code><br><span class="small">恢复时优先加载它，不要从 Turn1 起点重来。</span></dd></dl><a class="btn primary" href="chapters/ch14.html">当前章节档案 →</a><div class="small" style="margin-top:8px">这是生成时保存的人工确认状态；本页不会自动感知模拟器现状。</div></div></div></section>

<section class="section"><div class="section-head"><div><div class="label">03 / CURRENT PARTY</div><h2><em>03</em>当前队伍 · 第14章出击11人</h2></div><a href="characters.html">英雄名册 →</a></div>
<div class="chips">{team}</div><p class="small">来自 <code>data/current_state.json</code>（停手时快照）。HP 与等级/EXP 是真实状态；多尔克斯的行动状态未知，不强行写“已行动/未行动”。</p></section>

<section class="section"><div class="section-head"><div><div class="label">04 / RECENT EVENTS</div><h2><em>04</em>最近发生</h2></div><a href="chronicle.html">全部编年史 →</a></div>
<div class="timeline">{recent_ev_html}</div></section>

<section class="section"><div class="section-head"><div><div class="label">05 / PINNED SHOTS</div><h2><em>05</em>钉在战术板上的第13章</h2></div><a href="gallery.html">画廊 →</a></div>
<div class="gallery">{shots_html}</div></section>

<section class="section"><div class="section-head"><div><div class="label">06 / DATA HONESTY</div><h2><em>06</em>数据诚实声明</h2></div><a href="saves.html">审计与检查 →</a></div>
<div class="grid g3">
 <div class="card"><div class="label">WHAT IS KNOWN</div><h3>已确认</h3><p>通关章节的回合、PLAY TIME、最终存活、正式时间魔法、关键事件、真实截图与存档路径；当前队伍来自停手时内存读取。</p></div>
 <div class="card"><div class="label">WHAT IS UNKNOWN</div><h3>未知 / 缺失 · 不写成零</h3><p>普通悔棋全量次数、序章–第7章正式时间魔法、第14章总敌数（HUD OCR 21 vs 扫描16）、第13章部分回合标签、未采集的逐项成长加点。这些字段在数据里为 <code>null</code> 或“未知”。</p></div>
 <div class="card"><div class="label">HOW TO REBUILD</div><h3>可重复构建</h3><p><code>python tools/archive.py validate</code> → <code>python tools/build_archive.py</code>。数据源：<code>data/*.json</code>；原始事件/日志与存档不被网站构建修改。</p></div>
</div></section>
'''
    write("index.html", page("冒险档案馆", "index.html", body))


# ---------- campaign ----------
def build_campaign():
    cards = []
    for c in CH:
        cur = '<span class="chip hot">当前</span>' if c["status"] == "in_progress" else ""
        cards.append(f'''<article class="card js-item" data-g-status="{e(c["status_str"] if "status_str" in c else c["status"])}" data-q="{e(c["title_zh"]+" "+c["title_en"]+" "+c["story"]+" "+c["objective_zh"])}">
<div class="chips">{status_chip(c)}{cur}<span class="chip ghost">{e(c["story"])}</span><span class="chip ghost">#{c["order"]:02d}</span></div>
<h3>{e(c["title_zh"])}</h3><div class="small mono" style="margin-top:-4px">{e(c["title_en"])}</div>
<p>{e(c["objective_zh"])}</p><p class="small">{e(chapter_stats_line(c))}</p>
<div class="buttons"><a class="btn small primary" href="chapters/{e(c["id"])}.html">结构化章节档案 →</a>{'<a class="btn small" href="'+e(c["report_html"])+'">完整历史战报</a>' if c.get("report_html") else ''}</div>
</article>''')
    body = f'''
<header class="hero" style="padding-bottom:18px"><div><div class="kicker">01 / CAMPAIGN DOSSIERS</div><h1>战役卷宗</h1><p class="lede">从萨卡草原的序章，到拉乌斯城郊的第14章。共 <b>{len(CLEARED)}</b> 场已通关（含序章）、<b>{len(IN_PROGRESS)}</b> 场进行中；每章都有可检索的结构化档案，旧战报全文保留。</p><div class="alert">统计口径：<b>最终线</b> 的回合/存活/损失与 <b>正式时间魔法</b> 分开；旧规则章节（序章–第7章）的正式时间魔法未建立完整账本，显示“未记录”，不是 0。已放弃时间线只在时间魔法页与旧战报中保留。</div></div></header>
<div class="filter-scope">
<div class="filters"><button class="btn js-filter on" data-group="status" data-val="">全部 {len(CH)}</button><button class="btn js-filter" data-group="status" data-val="cleared">已通关 {len(CLEARED)}</button><button class="btn js-filter" data-group="status" data-val="in_progress">进行中 {len(IN_PROGRESS)}</button><input class="js-search" type="search" placeholder="搜索章节名 / 英文名 / 目标…" aria-label="搜索章节"><span class="small js-count"></span></div>
<div class="grid g3">{''.join(cards)}</div></div>
'''
    write("campaign.html", page("战役卷宗", "campaign.html", body))


# ---------- chapter dossiers ----------
def build_chapters():
    for idx, c in enumerate(CH):
        cid = c["id"]; evs = [x for x in EVENTS if x["chapter_id"] == cid]
        evs.sort(key=lambda x: (x.get("turn") or 0, x["id"]))
        shots = [s for s in SHOTS if s["chapter_id"] == cid]
        tme = [x for x in TM["formal_events"] if x["chapter_id"] == cid]
        losses = [x for x in TM["permanent_losses"] if x["chapter_id"] == cid]
        branches = [b for b in TM["branches"] if b["chapter_id"] == cid]
        related_exps = [x for x in EXPS_LIST if cid in x["source_chapter_ids"] or any(a["chapter_id"] == cid for a in x.get("applications", [])) or any(v["chapter_id"] == cid for v in x.get("violations", []))]
        snapchars = [(ch, s) for ch in CHARS for s in ch.get("snapshots", []) if s.get("chapter_id") == cid]
        c_saves = [s for s in SAVES["entries"] if s.get("chapter_id") == cid]
        # Events timeline
        if evs:
            evhtml = '<div class="timeline">' + "".join(
                f'<div class="ev"><div class="when">第{e(x.get("turn") or "?")}回合 · {e(x.get("phase") or "阶段未知")} · {e(x.get("timeline_id") or "时间线未知")} · {e(EVENT_TYPES.get(x["type"], x["type"]))}</div><div class="what">{e(x["title_zh"])}</div><p>{e(x["summary_zh"])}</p><div class="meta">可信度：{e(x.get("confidence") or "未知")} · {e(x.get("verified") or "未标注")} · 证据：{e(", ".join(v for v in (x.get("evidence") or {}).values() if isinstance(v,str)) or "见数据")}</div></div>' for x in evs) + '</div>'
        else:
            evhtml = '<div class="alert">本章尚无结构化关键事件记录；请以“完整历史战报”与原始存档为准。不凭空补写。</div>'
        # Screenshots
        if shots:
            shtml = ''.join(f'<figure class="shot"><a href="../{e(s["file"])}"><img src="../{e(s["file"])}" alt="{e(s["caption_zh"][:90])}" loading="lazy"></a><figcaption>{e(s["caption_zh"])}</figcaption></figure>' for s in shots)
            shtml = f'<div class="gallery">{shtml}</div>'
        else:
            shtml = '<div class="alert">本章暂无精选截图；原始观察帧只在本地 <code>screenshots/observations/</code>，未纳入仓库。</div>'
        # Time magic
        tmhtml = ''
        if tme:
            tmhtml += ''.join(f'<div class="card"><div class="label">正式时间魔法 · {e(x["id"])}</div><h3>{e(x["cause_zh"])}</h3><p>回档点：<code>{e(x["checkpoint"])}</code></p><p>重排：{e(x["replan_zh"])}</p><p>结果：{e(x["outcome_zh"])}</p><p class="small">置信度 {e(x["confidence"])} · {e(x["note_zh"] or "")}</p></div>' for x in tme)
        if losses:
            tmhtml += ''.join(f'<div class="card"><div class="label">永久损失 · {e(x["id"])}</div><h3>{e(CHAR_BY.get(x["character_id"],{}).get("name_zh", x["character_id"]))} · 第{x["turn"]}回合</h3><p>{e(x["cause_zh"])}</p><p class="small">{e(x.get("later_note_zh") or "")}</p></div>' for x in losses)
        if branches:
            tmhtml += ''.join(f'<div class="card"><div class="label">时间线 · {e(b["status"])}</div><h3>{e(b["label_zh"])}</h3><p>{e(b["summary_zh"])}</p></div>' for b in branches)
        if not tmhtml:
            tmhtml = '<div class="alert">本章没有正式时间魔法记录，也没有废弃时间线。</div>' if c["status"] == "cleared" and c.get("formal_time_magic_used") == 0 else '<div class="alert">本章的时间魔法尚未发生或未结构化记录。</div>'
        # snapshots
        snhtml = ''
        if snapchars:
            snhtml = '<div class="grid g3">' + ''.join(f'<div class="card"><div class="label">{e(s.get("label_zh") or "历史快照")}</div><h3>{e(ch["name_zh"])} <span class="small">{e(ch.get("class_zh"))}</span></h3><p>{e(s.get("hp"))}/{e(s.get("max_hp") or "?")} HP' + (f' · Lv.{e(s["level"])} EXP{e(s["exp"])}' if s.get("level") is not None else '') + (f' · 位置 ({e(s["pos"][0])},{e(s["pos"][1])})' if s.get("pos") else '') + f'</p><p class="small">{e(s.get("note_zh") or "")}</p></div>' for ch, s in snapchars) + '</div>'
        else:
            snhtml = '<div class="alert">本章没有结构化逐项属性快照。等级/HP等历史值可在英雄名册和旧战报中查看；缺失不等于零。</div>'
        # experiences
        exhtml = ''
        if related_exps:
            exhtml = '<ul>' + ''.join(f'<li><a href="experiences.html#{e(x["id"])}">{e(x["id"])} · {e(x["title_zh"])}</a><br><span class="small">{e(x["statement_zh"])}</span></li>' for x in related_exps) + '</ul>'
        else:
            exhtml = '<div class="alert">本章尚未关联结构化经验；可在战报中阅读当时的教训。</div>'
        # saves
        save_list = sorted(c_saves, key=lambda s: (0 if s["status"] == "current" else 1, s.get("turn") or 0, s["path"]), reverse=False)
        if save_list:
            sh = '<details open><summary>本章相关存档（' + str(len(save_list)) + ' 个，详见存档档案）</summary><table><thead><tr><th>路径</th><th>回合</th><th>用途</th><th>状态</th></tr></thead><tbody>' + ''.join(f'<tr><td><code>{e(s["path"].split("/")[-1])}</code></td><td>{e(s.get("turn") or "?")}</td><td>{e(s.get("purpose"))}</td><td>{e(s.get("status"))}</td></tr>' for s in save_list[:16]) + '</tbody></table>' + (f'<p class="small">另有 {len(save_list)-16} 个；完整索引见 <a href="../saves.html">存档档案</a>。</p>' if len(save_list) > 16 else '') + '</details>'
        else:
            sh = '<div class="alert">本章尚无已索引存档。</div>'
        prev = CH[idx-1] if idx > 0 else None; nxt = CH[idx+1] if idx + 1 < len(CH) else None
        pn = ''
        if prev: pn += f'<a href="{e(prev["id"])}.html">← 上一章：{e(prev["title_zh"])}</a> '
        if nxt: pn += f'<a href="{e(nxt["id"])}.html">下一章：{e(nxt["title_zh"])} →</a>'
        links = f'<div class="pathlinks">{pn}</div>'
        reportlink = f'<a class="btn primary" href="../{e(c["report_html"])}">完整历史战报（HTML）→</a>' if c.get("report_html") else ''
        body = f'''
{links}
<header class="hero" style="padding-bottom:16px"><div>
<div class="kicker">CHAPTER DOSSIER · #{c["order"]:02d} · {e(c["story"])}</div>
<h1>{e(c["title_zh"])}</h1><div class="mono small">{e(c["title_en"])}</div>
<div class="chips" style="margin-top:12px">{status_chip(c)}<span class="chip">{e(c["objective_zh"])}</span><span class="chip">统一模板 v2.0</span></div>
<p class="lede">{e(c["summary_zh"] if c.get("summary_zh") else "")}</p>
<div class="buttons">{reportlink}<a class="btn" href="../gallery.html">画廊（可筛选本章）</a><a class="btn" href="../campaign.html">返回战役卷宗</a></div>
</div>
<div class="side"><div class="label">核心统计 / FINAL LINE</div><dl class="kv">
<dt>回合</dt><dd>{e(c.get("turns") if c.get("turns") is not None else "未知")}</dd>
<dt>PLAY TIME</dt><dd>{e(c.get("play_time") or "未知 / 未记录")}</dd>
<dt>存活</dt><dd>{(str(c["survivors"])+"/"+str(c["party_total"])) if c.get("survivors") is not None else "未知 / 未记录"}</dd>
<dt>永久损失</dt><dd>{e("、".join(CHAR_BY[x]["name_zh"] for x in c["permanent_losses"])) or "无"}</dd>
<dt>正式时间魔法</dt><dd>{fmt_formal(c.get("formal_time_magic_used"))}</dd>
<dt>记录时间</dt><dd>{e(GENERATED)} 生成</dd>
</dl></div></header>

<div class="toc"><a href="#sec1">① 章节档案</a><a href="#sec2">② 战前计划</a><a href="#sec3">③ 战斗经过</a><a href="#sec4">④ 真实截图</a><a href="#sec5">⑤ 失败与时间魔法</a><a href="#sec6">⑥ 成长与资源</a><a href="#sec7">⑦ MVP 与复盘</a><a href="#sec8">⑧ 证据与存档</a></div>

<section class="section" id="sec1"><div class="section-head"><div><div class="label">01 / DOSSIER</div><h2><em>①</em>章节档案</h2></div></div>
<table><tbody>
<tr><th>章节</th><td>第{c["order"]:02d}章 · {e(c["title_zh"])} / {e(c["title_en"])}</td></tr>
<tr><th>篇章</th><td>{e(c["story"])}</td></tr>
<tr><th>胜利条件</th><td>{e(c["objective_zh"])}</td></tr>
<tr><th>通关结果</th><td>{e(chapter_stats_line(c))}</td></tr>
<tr><th>已知战场信息 / 记录注记</th><td>{fmt_unknown(c.get("notes"))}</td></tr>
</tbody></table></section>

<section class="section" id="sec2"><div class="section-head"><div><div class="label">02 / BEFORE THE BATTLE</div><h2><em>②</em>战前计划</h2></div></div>
<div class="alert">本章的“战前计划”没有独立结构化字段；不以战后结果冒充事前计划。可从<a href="../experiences.html">经验库</a>、<a href="../time-magic.html">时间魔法档案</a>与旧战报原文对照阅读。</div></section>

<section class="section" id="sec3"><div class="section-head"><div><div class="label">03 / WHAT HAPPENED</div><h2><em>③</em>战斗经过与关键事件</h2></div><span class="small">语义事件；原始按键日志不在此</span></div>{evhtml}</section>

<section class="section" id="sec4"><div class="section-head"><div><div class="label">04 / EVIDENCE IN PIXELS</div><h2><em>④</em>关键行动与真实截图</h2></div></div>{shtml}</section>

<section class="section" id="sec5"><div class="section-head"><div><div class="label">05 / DEATH, REWIND &amp; BRANCHES</div><h2><em>⑤</em>失败、阵亡与时间魔法</h2></div><a href="../time-magic.html">时间魔法档案 →</a></div><div class="grid g2">{tmhtml}</div></section>

<section class="section" id="sec6"><div class="section-head"><div><div class="label">06 / GROWTH &amp; RESOURCES</div><h2><em>⑥</em>角色成长及资源变化</h2></div><a href="../characters.html">英雄名册 →</a></div>{snhtml}
<div class="alert">道具消耗、装备耐久与逐项成长加点只有部分被记录；缺失即“未知”，本页不补造。</div></section>

<section class="section" id="sec7"><div class="section-head"><div><div class="label">07 / REVIEW</div><h2><em>⑦</em>MVP、决策与复盘</h2></div></div>
<div class="grid g2">
<div class="card"><div class="label">MVP · 主观评选</div><h3>{fmt_unknown(c.get("mvp"))}</h3><p>{fmt_unknown(c.get("mvp_basis"))}</p></div>
<div class="card"><div class="label">最佳决策</div><h3>—</h3><p>{fmt_unknown(c.get("best_decision"))}</p></div>
<div class="card"><div class="label">最大失误</div><h3>—</h3><p>{fmt_unknown(c.get("biggest_mistake"))}</p></div>
<div class="card"><div class="label">最幸运的瞬间</div><h3>—</h3><p>{fmt_unknown(c.get("luckiest"))}</p></div>
</div><h4>本章经验关联</h4>{exhtml}
<p class="small">MVP/最佳决策/最大失误/最幸运均由 AI 玩家主观评选，理由字段即评选依据；无记录时保留“未记录”。</p></section>

<section class="section" id="sec8"><div class="section-head"><div><div class="label">08 / EVIDENCE &amp; SAVES</div><h2><em>⑧</em>存档与证据链接</h2></div><a href="../saves.html">全部存档清单 →</a></div>
<div class="buttons">{reportlink}{('<a class="btn" href="../'+e(c["highlights"])+'">高亮元数据</a>') if c.get("highlights") else ''}</div>{sh}
<p class="small">证据链：<a href="../data/chapters.json">章节数据</a> · <a href="../data/events.jsonl">语义事件日志</a>（由 <code>data/*.json</code> 生成） · <a href="../chronicle.html">编年史</a> · <a href="../lab.html">AI 观察室</a></p></section>
{links}
'''
        write(f"chapters/{cid}.html", page(f"第{c['order']:02d}章 · {c['title_zh']} · 章节档案", "campaign.html", body, base="../"))


# ---------- characters ----------
def char_group(ch):
    if ch["id"] in PARTY_IDS: return "current"
    if ch["role"] == "boss": return "boss"
    if ch["role"] in ("lord", "playable"): return "ally"
    return "npc"


def build_characters():
    cards = []
    for ch in CHARS:
        g = char_group(ch); cid = ch["id"]
        st = ch["current_status"]
        if st == "active":
            stat = '<span class="chip ok">当前在队</span>'
        elif st == "standby":
            stat = '<span class="chip">琳篇同伴 · 当前未在本章队伍</span>'
        elif st == "enemy":
            stat = '<span class="chip hot">敌方 · 当前战斗</span>'
        elif st == "defeated":
            stat = '<span class="chip">已击破（历史）</span>'
        else:
            stat = f'<span class="chip warn">{e(st)}</span>'
        snaps = ch.get("snapshots", [])
        sn = ''
        if snaps:
            latest = snaps[0]
            bits = []
            if latest.get("hp") is not None:
                bits.append(f"HP {e(latest['hp'])}/{e(latest.get('max_hp') or '?')}")
            if latest.get("level") is not None:
                bits.append(f"Lv.{e(latest['level'])} EXP{e(latest.get('exp'))}")
            if latest.get("pos"): bits.append(f"({latest['pos'][0]},{latest['pos'][1]})")
            sn = '<p class="small">' + ' · '.join(bits) + f" <span class='mono'>[{e(latest.get('label_zh') or latest.get('chapter_id'))}]</span></p>"
            if len(snaps) > 1:
                sn += '<details><summary>历史快照 (' + str(len(snaps)) + ')</summary>' + ''.join(f'<div class="small">[{e(s.get("label_zh") or s.get("chapter_id"))}] HP {e(s.get("hp"))}/{e(s.get("max_hp") or "?")}' + (f' · Lv.{e(s["level"])} EXP{e(s.get("exp"))}' if s.get("level") is not None else '') + f' · 来源 {e(s.get("source") or "未知")} · 置信度 {e(s.get("confidence") or "未知")}</div>' for s in snaps) + '</details>'
        cards.append(f'''<article class="card js-item" id="{e(cid)}" data-g-rolegroup="{e(g)}" data-q="{e(ch['name_zh']+' '+ch['name_en']+' '+ch['class_zh']+' '+ch.get('biography_zh',''))}">
<div class="chips">{stat}<span class="chip ghost">{e(ch['class_zh'])}</span><span class="chip ghost">{e('/'.join(ch['stories']))}</span></div>
<h3>{e(ch['name_zh'])} <span class="small">/ {e(ch['name_en'])}</span></h3>{sn}
<p>{e(ch.get('biography_zh'))}</p>{('<p><b>状态注记：</b>'+e(ch['status_note_zh'])+'</p>') if ch.get('status_note_zh') else ''}
{('<p><b>AI 评价：</b>'+e(ch['ai_evaluation_zh'])+'</p>') if ch.get('ai_evaluation_zh') else ''}
{('<p class="small">'+e(ch['development_zh'])+'</p>') if ch.get('development_zh') else ''}
</article>''')
    body = f'''
<header class="hero" style="padding-bottom:14px"><div><div class="kicker">02 / ROSTER &amp; GROWTH</div><h1>英雄名册</h1><p class="lede">已记录 <b>{len(CHARS)}</b> 位角色：当前艾利乌德篇队伍 11 人、琳篇同伴、已遇敌方 Boss 与剧情 NPC。同一角色在不同篇章的状态分开记录；<b>暂未加入不等于阵亡</b>。</p><div class="alert">特殊例：塞拉在琳篇最终线 Turn79 永久阵亡（已记录为永久损失）；艾利乌德篇的塞拉以 Lv1 / HP17 再度可操作，存放于同一角色记录的“篇章状态”中，不视为复活或覆盖历史。</div></div></header>
<div class="filter-scope">
<div class="filters"><button class="btn js-filter on" data-group="rolegroup" data-val="">全部 {len(CHARS)}</button><button class="btn js-filter" data-group="rolegroup" data-val="current">当前队伍 11</button><button class="btn js-filter" data-group="rolegroup" data-val="ally">琳篇同伴</button><button class="btn js-filter" data-group="rolegroup" data-val="boss">Boss</button><button class="btn js-filter" data-group="rolegroup" data-val="npc">NPC / 其他</button><input class="js-search" type="search" placeholder="搜索角色名 / 职业 / 简介…" aria-label="搜索角色"><span class="small js-count"></span></div>
<div class="grid g3">{''.join(cards)}</div></div>'''
    write("characters.html", page("英雄名册", "characters.html", body))


# ---------- chronicle ----------
def build_chronicle():
    chapters_opts = "".join(f'<option value="{e(c["id"])}">{c["order"]:02d} · {e(c["title_zh"])}</option>' for c in CH)
    items = []
    for x in sorted(EVENTS, key=lambda x: (CH_BY[x["chapter_id"]]["order"], x.get("turn") or 0, x["id"])):
        ch = CH_BY[x["chapter_id"]]
        evd = ", ".join(v for v in (x.get("evidence") or {}).values() if isinstance(v, str))
        items.append(f'''<div class="ev js-item" data-g-chapter="{e(x["chapter_id"])}" data-q="{e(x["title_zh"]+' '+x["summary_zh"]+' '+ch["title_zh"])}">
<div class="when">{ch["order"]:02d} · {e(ch["title_zh"])} · {("第"+str(x["turn"])+"回合") if x.get("turn") else "回合未知"} · {e(x["phase"])} · {e(x.get("timeline_id"))} · {e(EVENT_TYPES.get(x["type"], x["type"]))}</div>
<div class="what">{e(x["title_zh"])}</div><p>{e(x["summary_zh"])}</p>
<div class="meta">行动者：{e("、".join(CHAR_BY.get(a,{}).get("name_zh",a) for a in x.get("actor_ids",[])) or "—")} · 置信度 {e(x.get("confidence"))} · {e(x.get("verified"))} · <a href="chapters/{e(x["chapter_id"])}.html">章节档案</a>{(" · 证据 "+e(evd)) if evd else ""}</div></div>''')
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">03 / THE CHRONICLE</div><h1>冒险编年史</h1><p class="lede">{len(EVENTS)} 条<b>语义事件</b>：不是原始按键流水，而是“发生了什么、涉及谁、结果如何、当时依据是什么”。原始按键日志仍留在本地 <code>logs/actions.jsonl</code>，不混入叙事层。</p><div class="alert">事件证据来自战报、截图、存档名与人工确认状态；无法核实者标置信度与“未知”。旧失败线事件以时间线 ID 区分，不覆盖。</div></div></header>
<div class="filter-scope"><div class="filters"><select class="js-select" data-group="chapter" aria-label="按章节筛选"><option value="">全部章节</option>{chapters_opts}</select><input class="js-search" type="search" placeholder="搜索事件、人物、关键词…" aria-label="搜索事件"><span class="small js-count"></span></div>
<div class="timeline">{''.join(items)}</div></div>'''
    write("chronicle.html", page("冒险编年史", "chronicle.html", body))


# ---------- time magic ----------
def build_time_magic():
    per = ''.join(f'<tr><td><a href="chapters/{e(x["chapter_id"])}.html">{e(CH_BY[x["chapter_id"]]["title_zh"])}</a></td><td>{x["used"]}</td><td>{x["limit"]}</td><td>{x["remaining"]}</td><td>{"已结算" if x["closed"] else "进行中"}</td></tr>' for x in TM["chapters_summary"])
    evs = ''
    for x in TM["formal_events"]:
        ch = CH_BY[x["chapter_id"]]; name = CHAR_BY.get(x["character_id"], {}).get("name_zh", x["character_id"])
        evs += f'''<div class="card" id="{e(x["id"])}"><div class="chips"><span class="chip hot">正式 · 计入</span><span class="chip">{e(ch["title_zh"])} · 第{x["turn"]}回合 · {e(x["phase"])}</span><span class="chip">置信度 {e(x["confidence"])}</span></div><h3>{e(name)}：{e(x["cause_zh"])}</h3><dl class="kv"><dt>回档点</dt><dd><code>{e(x["checkpoint"])}</code></dd><dt>新方案</dt><dd>{e(x["replan_zh"])}</dd><dt>结果</dt><dd>{e(x["outcome_zh"])}</dd></dl><p class="small">{e(x["note_zh"] or "")} · 来源：{e(x["source"])} · <a href="chapters/{e(x["chapter_id"])}.html">章节档案</a></p></div>'''
    losses = ''.join(f'<div class="card"><div class="chips"><span class="chip hot">永久损失 · 不可回档</span><span class="chip">{e(CH_BY[x["chapter_id"]]["title_zh"])} · 第{x["turn"]}回合</span></div><h3>{e(CHAR_BY.get(x["character_id"],{}).get("name_zh",x["character_id"]))}</h3><p>{e(x["cause_zh"])}</p><p class="small">{e(x.get("later_note_zh") or "")}</p></div>' for x in TM["permanent_losses"])
    cats = ''
    for c in TM["ordinary_undo"]["categories"]:
        ex = ''.join(f'<li><b>{e(CH_BY[x["chapter_id"]]["title_zh"])}</b>：{e(x["description_zh"])} <span class="small">（{e(x["evidence"][0] if x.get("evidence") else "证据未记录")}；置信度 {e(x["confidence"])}）</span></li>' for x in c["examples"])
        cats += f'<div class="card"><div class="label">{e(c["id"])} · 普通悔棋</div><h3>{e(c["label_zh"])}</h3>{("<ul>"+ex+"</ul>") if ex else "<p>暂无已记录例子。</p>"}{("<p class=small>"+e(c.get("note_zh"))+"</p>") if c.get("note_zh") else ""}</div>'
    branches = ''.join(f'<div class="card"><div class="chips"><span class="tag {e(b["status"])}">{e(b["status"])}</span><span class="chip">{e(CH_BY[b["chapter_id"]]["title_zh"])}</span></div><h3>{e(b["label_zh"])}</h3><p>{e(b["summary_zh"])}</p><p class="small">证据：{e(", ".join(b["evidence"]))}</p></div>' for b in TM["branches"])
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">04 / TIME MAGIC &amp; PARALLEL TIMELINES</div><h1>时间魔法与平行时间线</h1><p class="lede">“天意的大手发动了时间魔法”——但账本必须分清：<b>正式时间魔法</b>只计算发现角色已阵亡后的回档；每章上限5次。攻击落空后的读回、菜单纠错、侦察与崩溃恢复都只是<b>普通悔棋</b>，另列。累计正式 <b>10</b> 次。</p></div></header>
<div class="alert"><strong>规则版本：</strong>{e(TM["rule_zh"])}<br><strong>旧规则：</strong>{e(TM["legacy_rule_note_zh"])}</div>
<div class="grid g4"><div class="stat red"><span class="num">{TM["formal_total"]}</span><span class="cap">正式时间魔法累计</span></div><div class="stat"><span class="num">5</span><span class="cap">每章额度上限</span></div><div class="stat"><span class="num">{len(TM["formal_events"])}</span><span class="cap">逐条正式事件</span></div><div class="stat"><span class="num">{len(TM["permanent_losses"])}</span><span class="cap">最终线永久损失</span></div></div>
<section class="section"><div class="section-head"><div><div class="label">01 / LEDGER</div><h2><em>①</em>章节额度表</h2></div></div><table><thead><tr><th>章节</th><th>已用正式</th><th>上限</th><th>剩余</th><th>状态</th></tr></thead><tbody>{per}</tbody></table><p class="small">序章–第7章没有正式账本；不把旧规则的数字强行折算进本表。第14章进行中：0/5。</p></section>
<section class="section"><div class="section-head"><div><div class="label">02 / FORMAL REWINDS</div><h2><em>②</em>正式回档逐条</h2></div><span class="small">角色阵亡 → 回档 → 新方案 → 结果</span></div><div class="grid g2">{evs}</div></section>
<section class="section"><div class="section-head"><div><div class="label">03 / PERMANENT LOSSES</div><h2><em>③</em>最终线永久损失</h2></div></div><div class="grid g2">{losses}</div><p class="small">琳篇塞拉在 Turn79 阵亡后选择不回档，因此是最终损失；其后艾利乌德篇的塞拉另见英雄名册的篇章状态。</p></section>
<section class="section"><div class="section-head"><div><div class="label">04 / ORDINARY UNDO</div><h2><em>④</em>普通悔棋（不计正式）</h2></div></div><div class="alert">全量次数<b>未知</b>：原始操作日志 3000+ 条，未逐条标注读档原因。<a href="lab.html">AI 观察室</a>中该字段为 null，不用 0 冒充。</div><div class="grid g2">{cats}</div></section>
<section class="section"><div class="section-head"><div><div class="label">05 / BRANCHES</div><h2><em>⑤</em>保留的平行时间线</h2></div></div><div class="grid g2">{branches}</div></section>'''
    write("time-magic.html", page("时间魔法与平行时间线", "time-magic.html", body))


# ---------- experiences ----------
def build_experiences():
    cats = EXPS["categories"]
    cards = []
    for x in EXPS_LIST:
        apps = ''.join(f'<li><b>{e(CH_BY[a["chapter_id"]]["title_zh"])}</b>：{e(a["description_zh"])} <span class="small">→ {e(a["outcome"])}</span></li>' for a in x.get("applications", []))
        viol = ''.join(f'<li><b>{e(CH_BY[a["chapter_id"]]["title_zh"])}</b>：{e(a["description_zh"])} <span class="small">→ {e(a["outcome"])}</span></li>' for a in x.get("violations", []))
        exc = ''.join(f'<li>{e(a)}</li>' for a in x.get("exceptions_zh", []))
        cards.append(f'''<article class="card js-item" id="{e(x["id"])}" data-g-cat="{e(x["category"])}" data-q="{e(x['id']+' '+x['title_zh']+' '+x['statement_zh']+' '+x['trigger_zh'])}">
<div class="chips"><span class="chip">{e(x["id"])}</span><span class="chip">{e(cats.get(x["category"], x["category"]))}</span><span class="chip ghost">可信度 {e(x["confidence"])}</span><span class="chip ghost">{e(x["verification"])}</span></div>
<h3>{e(x["title_zh"])}</h3><p><b>经验：</b>{e(x["statement_zh"])}</p><p><b>触发情境：</b>{e(x["trigger_zh"])}</p>
<p class="small"><b>来源章节：</b>{e("、".join(CH_BY[c]["title_zh"] for c in x["source_chapter_ids"]))} · <b>证据：</b>{e(", ".join(x["evidence"]))}</p>
{("<p class=small><b>已知例外/反例：</b></p><ul>"+exc+"</ul>") if exc else ""}
{("<p class=small><b>应用记录："+str(len(x.get("applications",[])))+"</b></p><ul>"+apps+"</ul>") if apps else ""}
{("<p class=small><b>违反/失误记录："+str(len(x.get("violations",[])))+"</b></p><ul>"+viol+"</ul>") if viol else ""}
</article>''')
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">05 / PROCEDURAL MEMORY</div><h1>军师的战术经验库</h1><p class="lede">{len(EXPS_LIST)} 条结构化经验，按“客观机制 / 一般战术 / 特定地图 / 操作经验”分类。每条带来源、证据、已知例外、应用与违反记录；<b>单次成功不等于普遍规律</b>。</p></div></header>
<div class="alert"><strong>闭环：</strong>战前计划（检索经验）→ 回合检查（触发情境）→ 行动后核对（预测 vs 实际）→ 战后复盘（应用/违反）→ 经验更新（新条目/反例）。本页只展示已经写下的；未来假设会标为“待验证”。</div>
<div class="filter-scope"><div class="filters"><button class="btn js-filter on" data-group="cat" data-val="">全部 {len(EXPS_LIST)}</button>''' + ''.join(f'<button class="btn js-filter" data-group="cat" data-val="{e(k)}">{e(v)} {sum(1 for x in EXPS_LIST if x["category"]==k)}</button>' for k,v in cats.items()) + '''<input class="js-search" type="search" placeholder="搜索经验 / 情境 / 证据…" aria-label="搜索经验"><span class="small js-count"></span></div><div class="grid g2">''' + ''.join(cards) + '</div></div>'
    write("experiences.html", page("军师的战术经验库", "experiences.html", body))


# ---------- lab ----------
def build_lab():
    rows = ''
    for c in CH:
        turns = c.get("turns")
        width = min(100, (turns or 0) / 1.2) if turns is not None else 0
        rows += f'<tr><td><a href="chapters/{e(c["id"])}.html">{c["order"]:02d} · {e(c["title_zh"])}</a></td><td>{e(STATUS_LABEL.get(c["status"]))}</td><td>{e(turns) if turns is not None else "未知"}</td><td>{e(c.get("play_time") or "未知")}</td><td>{(str(c["survivors"])+"/"+str(c["party_total"])) if c.get("survivors") is not None else "未知"}</td><td>{e(len(c["permanent_losses"]))}</td><td>{fmt_formal(c.get("formal_time_magic_used"))}</td></tr>'
    m = METRICS; a = m["ai_efficiency_snapshot"]; tu = a.get("token_usage_provider_verbatim", {})
    tools = ''.join(f'<tr><td><code>{e(k)}</code></td><td>{e(v)}</td></tr>' for k,v in sorted((a.get("tool_calls_by_name") or {}).items(), key=lambda kv: -kv[1]))
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">06 / AI OBSERVATORY</div><h1>AI 成长与统计</h1><p class="lede">这里区分：<b>最终线</b> 与全部尝试、<b>游戏内 PLAY TIME</b> 与 AI 实际运行时间、<b>非缓存输入</b> / 缓存读取 / 输出。不会只用“回合数变少”就宣称变强。</p><div class="alert">AI 效率数据是历史快照：<code>memory/efficiency_latest.json</code>（已移除本机路径），不是实时统计，也不含本次升级工作；总 Token 包含缓存读取，不能直接当费用。</div></div></header>
<div class="grid g4"><div class="stat green"><span class="num">{m["game_progress"]["chapters_cleared"]}</span><span class="cap">已通关（含序章）</span></div><div class="stat"><span class="num">1</span><span class="cap">当前进行中</span></div><div class="stat red"><span class="num">{m["game_progress"]["final_permanent_losses"]}</span><span class="cap">最终线永久损失</span></div><div class="stat"><span class="num">{m["game_progress"]["formal_time_magic_total"]}</span><span class="cap">正式时间魔法</span></div><div class="stat"><span class="num">?</span><span class="cap">普通悔棋全量（未知）</span></div></div>
<section class="section"><div class="section-head"><div><div class="label">01 / CHAPTER METRICS</div><h2><em>①</em>各章最终线指标</h2></div></div>
<p class="small">回合数为操作/HUD追踪值；“未知”不是0。第14章为进行中：回合1，存活未知。</p>
<table><thead><tr><th>章节</th><th>状态</th><th>回合</th><th>PLAY TIME<br>累计</th><th>存活</th><th>永久损失</th><th>正式时间魔法</th></tr></thead><tbody>{rows}</tbody></table></section>
<section class="section"><div class="section-head"><div><div class="label">02 / AI EFFICIENCY SNAPSHOT</div><h2><em>②</em>AI 运行效率快照</h2></div><span class="small">来源：memory/efficiency_latest.json · 非实时</span></div>
<div class="grid g4"><div class="stat"><span class="num">{a.get("assistant_messages")}</span><span class="cap">助手消息</span></div><div class="stat"><span class="num">{a.get("tool_calls_total")}</span><span class="cap">工具调用</span></div><div class="stat"><span class="num">{a.get("tool_result_blocks",{}).get("image")}</span><span class="cap">图片结果块</span></div><div class="stat"><span class="num">{a.get("image_offload_events")}</span><span class="cap">图片自动卸载事件</span></div><div class="stat"><span class="num">{a.get("elapsed_first_to_last_assistant_min")}</span><span class="cap">首末助手消息间隔（分钟）</span></div></div>
<h4>Token（提供方原值口径）</h4><table><tbody><tr><th>非缓存输入 inputTokens</th><td>{e(tu.get("inputTokens"))}</td></tr><tr><th>缓存读取 cacheReadTokens</th><td>{e(tu.get("cacheReadTokens"))}</td></tr><tr><th>输出 outputTokens</th><td>{e(tu.get("outputTokens"))}</td></tr><tr><th>totalTokens</th><td>{e(tu.get("totalTokens"))}（含缓存读取）</td></tr></tbody></table>
<h4>工具调用分布</h4><table><thead><tr><th>工具</th><th>次数</th></tr></thead><tbody>{tools}</tbody></table>
<h4>口径声明</h4><ul>''' + ''.join(f'<li>{e(n)}</li>' for n in a.get("notes", [])) + f'''<li>AI 运行效率的 measured_at_unix = {e(a.get("measured_at_unix"))}；与当前升级工作无关。</li></ul></section>
<section class="section"><div class="section-head"><div><div class="label">03 / HOW TO JUDGE PROGRESS</div><h2><em>③</em>我们怎样判断“变好了”</h2></div></div>
<div class="grid g3"><div class="card"><h3>看重复错误</h3><p>同类错误是否减少：无保护的残血角色、低命中赌局、菜单盲按、忘记时间魔法口径。经验库中每条应用的 outcome 与 violation 用来追踪。</p></div><div class="card"><h3>看经验是否被检索</h3><p>不是“记过就等于会用”；若错误再次发生，要判断是知识缺失、没检索到、判断错误、观察错误还是操作失误。</p></div><div class="card"><h3>不看单一指标</h3><p>回合数受地图、路线、资源与随机性影响。章节长度本身不能证明能力提升。</p></div></div></section>'''
    write("lab.html", page("AI 成长与观察室", "lab.html", body))


# ---------- gallery ----------
def build_gallery():
    cids = [c["id"] for c in CH if any(s["chapter_id"] == c["id"] for s in SHOTS)]
    opts = "".join(f'<option value="{e(cid)}">{CH_BY[cid]["order"]:02d} · {e(CH_BY[cid]["title_zh"])}</option>' for cid in cids)
    cats = sorted(set(s["category"] for s in SHOTS), key=lambda x: list(CAT_LABEL).index(x) if x in CAT_LABEL else 99)
    items = []
    for s in SHOTS:
        ch = CH_BY[s["chapter_id"]]
        names = "、".join(CHAR_BY[c]["name_zh"] for c in s.get("character_ids", []) if c in CHAR_BY)
        cap = s.get("caption_zh") or ""
        items.append(f'''<figure class="shot js-item" data-g-gallerychapter="{e(s["chapter_id"])}" data-g-gallerycat="{e(s["category"])}" data-q="{e(cap+' '+ch['title_zh']+' '+names+' '+s['highlight_set'])}"><a href="{e(s["file"])}"><img src="{e(s["file"])}" alt="{e(cap[:100])}" loading="lazy"></a><figcaption>{e(cap)}<div class="tags"><span class="chip ghost">{ch["order"]:02d} · {e(ch["title_zh"])}</span><span class="chip">{e(CAT_LABEL.get(s["category"],s["category"]))}</span>{('<span class="chip ghost">旧时间线</span>' if s["timeline_id"]=="ch08-old" else '')}{('<span class="chip ghost">'+e(names)+'</span>') if names else ''}</div></figcaption></figure>''')
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">07 / SCREENSHOT GALLERY</div><h1>精彩截图画廊</h1><p class="lede">{len(SHOTS)} 张真实 mGBA 原生截图，来自 <code>screenshots/highlights/*/highlights.json</code>。按章节、类型、角色或关键词筛选；旧线图（如第8章旧高亮）保留不删。</p><div class="alert">类型标签按文件/图注关键词自动推断，属于检索辅助；原始图注（旧 items 的 event/why，新 images 的 caption）完整保留。截图本身未经修改。</div></div></header>
<div class="filter-scope"><div class="filters"><select class="js-select" data-group="gallerychapter" aria-label="按章节筛选"><option value="">全部章节</option>{opts}</select>''' + ''.join(f'<button class="btn js-filter" data-group="gallerycat" data-val="{e(c)}">{e(CAT_LABEL.get(c,c))} {sum(1 for s in SHOTS if s["category"]==c)}</button>' for c in cats) + '''<input class="js-search" type="search" placeholder="搜索图注 / 角色 / 事件…" aria-label="搜索截图"><span class="small js-count"></span></div>
<div class="gallery">''' + ''.join(items) + '</div></div>'
    write("gallery.html", page("精彩截图画廊", "gallery.html", body))


# ---------- saves ----------
def build_saves():
    s = SAVES["summary"]; cur = CUR["recovery_point"]
    groups = ''.join(f'<tr><td>{g["count"]}</td><td><code>{e(g["sha256"][:16])}…</code></td><td>{e(", ".join((SAVES["entries"][[x["id"] for x in SAVES["entries"]].index(i)]["path"].split("/")[-1] for i in g["ids"][:4])))}…</td></tr>' for g in SAVES["duplicate_groups"])
    rows = []
    for x in sorted(SAVES["entries"], key=lambda z: z["path"]):
        rows.append(f'<tr data-q="{e((x["path"]+" "+(x["chapter_id"] or "")+" "+x["purpose"]+" "+x["status"]).lower())}"><td><code>{e(x["path"].split("/")[-1])}</code></td><td>{e(x.get("chapter_id") or "?")}</td><td>{e(x.get("turn") or "?")}</td><td>{e(x["purpose"])}</td><td>{e(x["status"])}</td><td>{x["bytes"]} B</td><td class="mono small">{e(x["sha256"][:16])}…</td></tr>')
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">08 / SAVES &amp; TECHNICAL EVIDENCE</div><h1>存档与技术档案</h1><p class="lede">共 <b>{s["total_files"]}</b> 个状态/游戏内存档，合计 <b>{s["total_bytes"]/1048576:.1f} MiB</b>；其中 Git 跟踪 <b>{s["tracked_files"]}</b> 个。每个都记录 SHA-256、章节/回合推断、用途、时间线与是否当前恢复点。</p><div class="alert green"><strong>当前恢复点：</strong><code>{e(cur)}</code> · {e(CUR["status_label"])} · 第14章第1回合。恢复时优先加载它，<b>不要从 Turn1 起点重来</b>。</div><div class="alert">本清单只读生成，未删除、未搬移、未修改任何存档；存档仍由原有 mGBA 工具管理。</div></div></header>
<div class="grid g4"><div class="stat"><span class="num">{s["total_files"]}</span><span class="cap">清单内文件</span></div><div class="stat"><span class="num">{s["unique_sha256"]}</span><span class="cap">唯一 SHA-256</span></div><div class="stat"><span class="num">{s["duplicate_groups"]}</span><span class="cap">重复组（勿删，待确认）</span></div><div class="stat"><span class="num">{s["duplicate_wasted_bytes"]/1048576:.2f} MiB</span><span class="cap">清单内重复浪费</span></div><div class="stat"><span class="num">{s["local_backups_untracked"]["files"]}</span><span class="cap">本机 backups（未跟踪）</span></div><div class="stat"><span class="num">{s["local_backups_untracked"]["bytes"]/1048576:.1f} MiB</span><span class="cap">本机 backups 体积</span></div></div>
<p class="small">长期策略：不删除历史；若要增量归档，先按 SHA-256 去重并保留一份内容+路径清单，再经用户确认后只移除重复副本，且不改写 Git 历史。审计发现（全量含 backups）详见 <code>docs/audit_report.md</code>。</p>
<section class="section"><div class="section-head"><div><div class="label">01 / CURRENT</div><h2><em>①</em>当前恢复点与章节末存档</h2></div></div>
<table><thead><tr><th>路径</th><th>章节</th><th>回合</th><th>用途</th><th>状态</th></tr></thead><tbody>{''.join(f'<tr><td><code>{e(x["path"])}</code></td><td>{e(x.get("chapter_id") or "?")}</td><td>{e(x.get("turn") or "?")}</td><td>{e(x["purpose"])}</td><td>{e(x["status"])}</td></tr>' for x in SAVES["entries"] if x["status"]=="current" or x["kind"]=="gba_save")}</tbody></table></section>
<section class="section"><div class="section-head"><div><div class="label">02 / DUPLICATES</div><h2><em>②</em>重复内容组（不删除）</h2></div></div><table><thead><tr><th>相同内容份数</th><th>SHA-256 前缀</th><th>示例文件</th></tr></thead><tbody>{groups}</tbody></table></section>
<section class="section"><div class="section-head"><div><div class="label">03 / FULL INDEX</div><h2><em>③</em>全部存档索引</h2></div><span class="small">可搜索文件路径/章节/用途/状态</span></div>
<div class="filter-scope"><div class="filters"><input class="js-search" type="search" placeholder="搜索保存文件名、章节、用途…" aria-label="搜索存档"><span class="small js-count"></span></div>
<details><summary>展开 {len(rows)} 行存档索引（来自 data/saves_index.json）</summary><table id="savetable"><thead><tr><th>文件</th><th>章节</th><th>回合</th><th>用途</th><th>状态</th><th>大小</th><th>SHA-256</th></tr></thead><tbody>{''.join(rows)}</tbody></table></details></div>
<p class="small">推断规则：文件名前缀 <code>chNN</code>/<code>FE7_chNN</code> → 章节；<code>_tN</code>/<code>turnN</code> → 回合；用途/状态是启发式，不确定处写 ?；当前恢复点来自 <code>data/current_state.json</code>。完整 JSON：<a href="data/saves_index.json">data/saves_index.json</a>。</p></section>'''
    write("saves.html", page("存档与技术档案", "saves.html", body))


# ---------- lore ----------
def build_lore():
    pl = ''.join(f'<div class="card"><div class="label">{e(p["id"])} · 首次已知 {e(CH_BY[p["first_known_chapter"]]["title_zh"])}</div><h3>{e(p["name_zh"])}</h3><p>{e(p["summary_zh"])}</p></div>' for p in LORE["places"])
    terms = ''.join(f'<div class="card"><div class="label">{e(t["id"])}</div><h3>{e(t["name_zh"])}</h3><p>{e(t["definition_zh"])}</p>{("<p class=small>"+e(t["note_zh"])+"</p>") if t.get("note_zh") else ""}</div>' for t in LORE["terms"])
    quotes = ''.join(f'<blockquote>{e(q["text_zh"])}<br><span class="small">— {e(CHAR_BY.get(q["speaker"],{}).get("name_zh", q["speaker"]))} · {e(CH_BY[q["chapter_id"]]["title_zh"])}<br>{e(q["context_zh"])}</span></blockquote>' for q in LORE["quotes"])
    rels = ''.join(f'<li><a href="characters.html#{e(r["from"])}">{e(CHAR_BY.get(r["from"],{}).get("name_zh",r["from"]))}</a> ↔ <a href="characters.html#{e(r["to"])}">{e(CHAR_BY.get(r["to"],{}).get("name_zh",r["to"]))}</a> · {e(r["type_zh"])} · {e(r["note_zh"])}</li>' for r in LORE["relationships"])
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">09 / LORE SO FAR</div><h1>剧情百科</h1><p class="lede">只收录本局已经遇到、读到或确认的内容。<b>不提前引入未来剧情、未发现的人物与机制</b>；未确认的信息不写成事实。</p></div></header>
<div class="alert">版本：{e(LORE["schema_version"])} · 更新：{e(LORE["updated_at"])} · {e(LORE["scope_note_zh"])}</div>
<section class="section"><div class="section-head"><div><div class="label">01 / PLACES &amp; FACTIONS</div><h2><em>①</em>地名与势力</h2></div></div><div class="grid g3">{pl}</div></section>
<section class="section"><div class="section-head"><div><div class="label">02 / TERMS</div><h2><em>②</em>术语与机制</h2></div></div><div class="grid g3">{terms}</div></section>
<section class="section"><div class="section-head"><div><div class="label">03 / QUOTES</div><h2><em>③</em>记得住的台词</h2></div></div>{quotes}<p class="small">以上为中文译文，英文原句与上下文见各章旧战报；不冒充官方译文。</p></section>
<section class="section"><div class="section-head"><div><div class="label">04 / RELATIONSHIPS</div><h2><em>④</em>人物关系</h2></div></div><ul>{rels}</ul></section>'''
    write("lore.html", page("剧情百科", "lore.html", body))


# ---------- reports index ----------
def build_reports_index():
    rows = ""
    for c in CH:
        if c.get("report_html"):
            rows += f'<tr><td>{c["order"]:02d}</td><td><a href="../chapters/{e(c["id"])}.html">{e(c["title_zh"])}</a></td><td><a href="../{e(c["report_html"])}">旧版战报 HTML</a></td><td><a href="../{e(c["highlights"])}">高亮元数据</a></td></tr>'
        else:
            rows += f'<tr><td>{c["order"]:02d}</td><td><a href="../chapters/{e(c["id"])}.html">{e(c["title_zh"])}</a></td><td>未通关 / 尚未生成</td><td>—</td></tr>'
    body = f'''
<header class="hero" style="padding-bottom:12px"><div><div class="kicker">REPORTS INDEX</div><h1>战报档案</h1><p class="lede">旧的逐章战报全文作为<b>历史记录</b>保留，不删改；新的统一模板见每章 <b>结构化章节档案</b>（① 章节档案 → ⑧ 证据与存档）。旧的日记、Markdown 与 HTML 链接保留供研究。</p></div></header>
<div class="alert">“完整历史战报”保留写作当时的原文（包括旧英文名、旧口径与早期失败线）；“结构化章节档案”从 data/ 自动生成，负责口径统一、筛选与复盘。两者互不替代。</div>
<table><thead><tr><th>#</th><th>章节档案（统一模板）</th><th>完整历史战报</th><th>高亮元数据</th></tr></thead><tbody>{rows}</tbody></table>
<p class="small">日记：<a href="../journal/2026-12-19.md">2026-12-19</a> · <a href="../journal/2026-12-18.md">2026-12-18</a> · <a href="../journal/2026-12-17.md">2026-12-17</a> · <a href="../journal/2026-12-16.md">2026-12-16</a>（Markdown 为原始日记；网页阅读优先 <a href="../index.html">首页</a> 的条目）。</p>'''
    write("reports/index.html", page("战报档案", "campaign.html", body, base="../"))


# ---------- manifest ----------
def build_manifest(pages):
    src = {}
    for p in sorted(DATA.glob("*.json")):
        if p.name == "manifest.json": continue
        src[p.name] = {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size}
    evp = DATA / "events.jsonl"
    src["events.jsonl"] = {"sha256": hashlib.sha256(evp.read_bytes()).hexdigest(), "bytes": evp.stat().st_size}
    man = {
        "schema_version": SCHEMA_VERSION, "generated_at": GENERATED, "current_state_updated_at": CUR["updated_at"],
        "generator": "tools/build_archive.py", "source_data": src,
        "counts": {"chapters": len(CH), "cleared": len(CLEARED), "in_progress": len(IN_PROGRESS), "characters": len(CHARS),
                   "events": len(EVENTS), "experiences": len(EXPS_LIST), "screenshots": len(SHOTS), "saves": len(SAVES["entries"]),
                   "saves_unique_sha256": SAVES["summary"]["unique_sha256"], "audit_findings": len(AUDIT), "pages": len(pages)},
        "pages": pages,
        "notes_zh": ["data/ 是网站与统计的单一事实源；markdown 原文保留为历史叙述。",
                      "current_state.json 是人工确认的暂停快照，不是实时传感数据；网页显示 is_live=false。",
                      "构建只读 data/ 与 highlights，不触碰 saves/、roms/、logs/。"],
    }
    (DATA / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_readme_status():
    """Refresh only the generated status block in README between explicit markers."""
    rp = ROOT / "README.md"
    if not rp.exists():
        return
    text = rp.read_text(encoding="utf-8")
    start = "<!-- ARCHIVE_STATUS_START -->"
    end = "<!-- ARCHIVE_STATUS_END -->"
    if start not in text or end not in text:
        return
    block = "\n".join([
        start,
        "## 冒险档案馆 2.0 · 自动状态",
        "",
        f"> 此块由 `tools/build_archive.py` 从 `data/` 自动生成；生成时间 **{GENERATED}**。数据源：[data/current_state.json](data/current_state.json) · [data/chapters.json](data/chapters.json) · [data/manifest.json](data/manifest.json)。**这不是实时直播**；游戏状态为人工确认的 `{CUR['status_label']}`。",
        "",
        f"- **当前**：{CUR['chapter_title_zh']} · 第 {CUR['turn']} 回合 · `{CUR['phase']}`；恢复点 `{CUR['recovery_point']}`。",
        f"- **已通关**：{len(CLEARED)} 章（含序章）；进行中 {len(IN_PROGRESS)} 章；最终线永久损失 **1**（塞拉，琳篇 T79）；正式时间魔法累计 **10** 次（每章上限 5）。",
        f"- **数据规模**：{len(CHARS)} 位角色 · {len(EVENTS)} 条语义事件 · {len(EXPS_LIST)} 条经验 · {len(SHOTS)} 张精选截图 · {len(SAVES['entries'])} 个存档索引。",
        f"- **在线入口**：[冒险档案馆首页](https://abeliota.github.io/fe7-ai-adventure/) · [战役卷宗](https://abeliota.github.io/fe7-ai-adventure/campaign.html) · [英雄名册](https://abeliota.github.io/fe7-ai-adventure/characters.html) · [时间魔法](https://abeliota.github.io/fe7-ai-adventure/time-magic.html) · [经验库](https://abeliota.github.io/fe7-ai-adventure/experiences.html) · [AI 观察室](https://abeliota.github.io/fe7-ai-adventure/lab.html) · [截图画廊](https://abeliota.github.io/fe7-ai-adventure/gallery.html) · [存档档案](https://abeliota.github.io/fe7-ai-adventure/saves.html)。",
        "- **文档**：[审计报告](docs/audit_report.md) · [升级计划](docs/upgrade_plan.md) · [升级交付报告](docs/upgrade_report.md) · [长期工作规范](docs/AGENT_WORKFLOW.md) · [数据字典](docs/data_schema.md) · [中文译名表](memory/translation_glossary.md)。",
        "- **旧内容**：旧版手工长卷保留在 [archive/handcrafted_index_through_ch13.html](archive/handcrafted_index_through_ch13.html)；早期 `memory/session_resume.md`、`characters.md`、`game_progress.md` 为历史原文（已加过期提示），不再作为当前状态依据。",
        end,
    ])
    text = re.sub(re.escape(start) + r".*?" + re.escape(end), block, text, flags=re.S)
    rp.write_text(text, encoding="utf-8")


def main():
    build_index(); build_campaign(); build_chapters(); build_characters(); build_chronicle()
    build_time_magic(); build_experiences(); build_lab(); build_gallery(); build_saves(); build_lore(); build_reports_index()
    pages = ["index.html", "campaign.html", "characters.html", "chronicle.html", "time-magic.html", "experiences.html",
             "lab.html", "gallery.html", "saves.html", "lore.html", "reports/index.html"] + [f"chapters/{c['id']}.html" for c in CH]
    build_manifest(pages)
    update_readme_status()
    print("built", len(pages), "pages + assets/archive.css, assets/archive.js; manifest updated")


if __name__ == "__main__":
    main()
