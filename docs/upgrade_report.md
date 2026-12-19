# FE7-AI-Adventure 升级交付报告（2026-12-20）

> 对应审计 [audit_report.md](audit_report.md) 与计划 [upgrade_plan.md](upgrade_plan.md)。  
> 重要：本升级只更新记录/网站/数据/工具，**没有继续推进游戏、没有向 mGBA 发送按键，也没有修改任何存档**。游戏仍为第14章第1回合中途暂停，恢复点 `saves/states/ch14_08_t1_mid_stopped.sav`。

## 一、这次升级交付了什么

### P0 数据层（完成）

- `data/chapters.json`：15章条目（序章+1–13已通关、14进行中），ID `prologue`/`ch01`…`ch14`；含目标/回合/PLAY TIME/存活/永久损失/正式时间魔法/MVP/失误/备注/证据。
- `data/current_state.json`：第14章 Turn1 中途暂停快照；11 人位置/HP/Lv/EXP、已行动状态、16 个已扫描敌人、恢复点、未知项、非直播声明。
- `data/time_magic.json`：10 条正式事件、Ch8 2正式 vs 3读档、Ch10 永久损失、普通悔棋5类、5条平行时间线。
- `data/characters.json`：38名角色（当前11人+琳篇同伴+Boss/NPC），带历史快照、篇章状态、AI评价；塞拉跨篇章区分。
- `data/events.jsonl`：41条语义事件（原始按键日志仍独立在本地 logs/）。
- `data/experiences.json`：16条经验（含应用/违反/例外/来源/可信度）。
- `data/screenshots.json`：138张截图规范化（旧 `items` + 新 `images`）。
- `data/saves_index.json`：998个存档索引（991唯一，7重复组，浪费0.4MiB）；未移动/删除任何文件。
- `data/metrics.json`：章节统计 + AI 效率历史快照（已移除本机路径）；unknown 用 null。
- `data/lore.json`：仅已遇到内容的剧情百科。
- `data/audit_findings.json`：15条审计发现。
- `data/manifest.json`：`schema_version 2.0.0`、源数据 SHA-256、计数、页面清单、生成时间。

### P1 档案馆网站（完成）

由 `tools/build_archive.py` 从 `data/` 自动生成 **26 个页面** + 统一 CSS/JS：

- 首页 `index.html`：Hero/当前暂停/统计/最近通关/当前队伍/最近事件/第13章5图/诚实声明；顶部 `FIELD LOG / 第14章`；所有战报入口为渲染后的 HTML。
- `campaign.html`（筛选/搜索）、`characters.html`（38人、按组筛选）、`chronicle.html`（时间轴）、`time-magic.html`、`experiences.html`、`lab.html`、`gallery.html`（138图、章节/类型/搜索）、`saves.html`（存档清单）、`lore.html`。
- `chapters/prologue.html` + `chapters/ch01.html`…`chapters/ch14.html`：统一章节档案模板（8节 + 证据链 + 上一章/下一章）；旧战报全文保留并链接。
- `reports/index.html`：统一档案 vs 旧战报全文索引。
- `archive/handcrafted_index_through_ch13.html`：旧手工主页原文保留（`<base href="../">` + 历史说明）。
- `assets/archive.css`、`assets/archive.js`：墨绿/黄铜风格，响应式（900/600px 断点），本地筛选，无 CDN/外部字体/服务器；`file://` 可读。
- 旧 `index.html` 的所有 `reports/*.md` 链接在新首页中不再存在（49→全部 HTML；新首页23个报告/档案链接均为渲染页）。

### P1 长期记忆与经验闭环（完成基础）

- 分层：Working=`data/current_state.json`；Episodic=`data/events.jsonl`+`time_magic.json`+旧战报；Semantic=`data/lore.json`+`memory/mechanics.md`；Procedural=`data/experiences.json`。
- 每条经验有 ID、分类、触发、来源、证据、例外、置信度、验证状态、应用/违反；例：EXP-002 高防Boss破防（Ch13，罗文/疾Mt0→赫克托尔沃夫拜尔Mt14）；EXP-005 结束回合前检查（Serra T79永久损失/巴特尔T8回档）；EXP-013 时间魔法记账；EXP-014 菜单/Wait。
- 闭环写入 [AGENT_WORKFLOW.md](AGENT_WORKFLOW.md)：每回合行动前检索、行动后核对、每章末更新应用/违反。

### P2 统计与回放（基础版完成，完整交互地图未做）

- `lab.html`：各章最终线指标表 + AI 效率历史快照（Token 非缓存输入/缓存读取/输出、工具分布、图片块、卸载事件、首末间隔、口径声明）。
- `chronicle.html` + 每章档案：由真实语义事件/截图组成的“回合时间轴”；不虚构坐标/战斗。
- 未做完整交互式战场回放：需要稳定可靠的地图世界坐标/地形/单位逐回合快照采集；目前只有状态内存扫描与少量截图，不足以做真实可回放地图；不补造。后续可在继续游玩时按回合保存只读内存快照，逐步建立 positions 表（见计划 P2）。

## 二、迁移与保持历史

- **原 `index.html`** 完整保留为 `archive/handcrafted_index_through_ch13.html`；链接用 `<base href="../">` 保持根路径有效。
- **旧战报**（14章 md+html）、**旧日记**、**旧 `memory/session_resume.md`/`characters.md`/`game_progress.md`** 全部原文保留；在后三者顶部加“历史文档/过期提示”，指向结构化数据；不删改原文。
- **旧新 highlights schema** 不修改原 json；统一规范写入 `data/screenshots.json`。
- **旧失败线/存档** 不动；`data/time_magic.json` 与 `data/saves_index.json` 保留旧线标签（ch08-old、superseded）。
- **隐私**：6处 `C:\Users\78637` 已替换为 `%USERPROFILE%` / `$env:USERPROFILE` / `Path.home()`；未发现密钥类内容；历史 Git 提交未改写（已告知局限性）。
- **当前存档**：未修改任何 `.sav`；`saves/gba/FE7.sav` 仍为原文件。升级前已单独保存 `ch14_08_t1_mid_stopped.sav` 作为恢复点；`data/saves_index.json` 中 `status=current` 唯一指向它。

## 三、新增与修改文件

新增：
- `data/`：manifest、current_state、chapters、characters、time_magic、events.jsonl、experiences、screenshots、saves_index、metrics、lore、audit_findings
- `tools/archive.py`、`tools/build_archive.py`
- `assets/archive.css`、`assets/archive.js`
- `chapters/`（15页）、`reports/index.html`、根页面 `index.html`、`campaign.html`、`characters.html`、`chronicle.html`、`time-magic.html`、`experiences.html`、`lab.html`、`gallery.html`、`saves.html`、`lore.html`
- `archive/handcrafted_index_through_ch13.html`
- `tests/test_archive.py`（27 tests）
- `docs/audit_report.md`、`docs/upgrade_plan.md`、`docs/upgrade_report.md`、`docs/AGENT_WORKFLOW.md`、`docs/data_schema.md`
- `memory/translation_glossary.md`（本轮之前已建）
- `saves/states/ch14_08_t1_mid_stopped.sav`（停手时已保存；不是本次升级新增的游玩动作）

修改：
- `README.md`（自动状态块 + 历史表标注 + 2.0 结构）
- `memory/session_resume.md`、`memory/characters.md`、`memory/game_progress.md`（仅顶部历史横幅；原文保留）
- `memory/efficiency_report.md`、`tools/session_metrics.py`（路径脱敏）
- `memory/runtime_state.json`（canonical_state 指针 + Ch14 真实状态说明；旧字段保留）
- `memory/translation_glossary.md`（前一轮已建）

说明：`data/screenshots.json` 与 `data/saves_index.json` 是可重复生成的派生清单；源截图/源存档未动。

## 四、测试与验证（实际执行）

```text
python tools/archive.py collect-screens    → wrote 138 images
python tools/archive.py index-saves       → 998 files, 991 unique, 7 duplicate groups, wasted 0.4 MB
python tools/build_archive.py             → built 26 pages + CSS/JS; manifest updated
python tools/archive.py validate          → checks: 4985, errors: [], warnings: [], PASSED
python -m unittest discover -s tests      → Ran 27 tests ... OK
```

测试覆盖：
- 章节/角色/事件/经验/审计/截图/存档 ID 唯一；
- 当前状态 `paused/is_live=false`、恢复点存在、11人、马库斯acted=True/多尔克斯=None；
- 正式时间魔法10、每章 used/remaining、Ch8 3读档 vs2正式、早期章节 null 不为0、Ch10永久损失1；
- 快照不覆盖（赫克托尔 Ch13=1HP vs Ch14=20HP）；Kent/Serra 跨篇章状态；
- 138截图文件存在、两套 schema 均被规范化、旧线 ch08-old 保留；
- 998存档 SHA-256/路径/当前唯一；重复组未删除；
- 26生成页面内链/图片/本地文件存在；首页无 `reports/*.md`；旧手工长卷保留；
- 构建前后 `current_recovery` 与 `saves/gba/FE7.sav` 的 SHA-256 与 mtime 不变；
- 隐私：4个文件无账户路径、工具使用 Path.home；旧文档保留并带有历史横幅；
- `validate` CLI 通过。

## 五、未解决的问题与诚实边界

1. 第13章 T8阵亡 vs `ch13_27_t13_start.sav` 标签差异未核实（原报告保留，数据置信度 medium）。
2. 第14章总敌数：HUD OCR `Left21` vs 内存扫描16/17不一致；当前只写16，不推断总数。
3. 普通悔棋全量次数未知（`null`），只列证据例子；不能算作0。
4. 序章–第7章正式时间魔法没有账本，保持 `null`；不强行折算。
5. 第14章绿色 NPC 艾尔克/占卜师汉娜/梅利纳斯等的入队与可操作状态尚未确认；目前只写观察到的内容。
6. 完整交互式战场地图回放未做（缺可靠的逐回合坐标/地形采集；不伪造）。
7. 旧手写战报模板不统一；本次保留原全文，新增统一“章节档案 v2”，未重写14篇历史叙述。
8. 历史上 Git 提交仍可能包含旧本机路径；不重写历史，仅当前树脱敏。
9. 存档去重、归档未执行；只建立清单与重复统计，需用户确认后才可考虑移除重复副本（不删历史）。

## 六、下一步（游戏 / 维护）

- **游戏**：用户确认继续后，从 `data/current_state.json` 的 `recovery_point`（`ch14_08_t1_mid_stopped.sav`）恢复；先只读确认多尔克斯状态，再继续第1回合。不要从 Turn1 起点重玩已完成的马库斯击杀。
- **记录**：后续每章结束按 [AGENT_WORKFLOW.md](AGENT_WORKFLOW.md) 先更新 `data/` → 重生成 → 校验/测试 → push → 打开在线页面确认。第14章通关前不写未来章节/未确认剧情。
- **网站**：在线地址 https://abeliota.github.io/fe7-ai-adventure/ ；旧长卷在线路径 `/archive/handcrafted_index_through_ch13.html`。


## 七、用户决定（2026-12-20）：历史未知项不追究

用户明确表示：“如果是历史问题，没有记录的数据就不去纠结了。”据此调整后续策略：

- **不再追溯**：第13章 T8阵亡 vs `ch13_27_t13_start.sav` 标签差异、旧规则章节的正式时间魔法账本、过去未逐条记录的普通悔棋全量、旧手工战报模板不统一、历史 Git 提交中的旧本机路径等，保留原文与“未知/未记录”标记即可；不强行修正、不补造。
- **可自然更新**：第14章 HUD/扫描敌数口径，在后续实际游玩中若获得可靠观察再更新；不为了凑数字额外查旧档。
- **保持表结构**：`null` 继续表示未知，不改成 0；旧失败线、旧战报原文、旧存档仍保留。
- **已做的工程项不撤销**：当前树的隐私脱敏、存档清单、26页生成式档案馆、测试均继续有效；存档去重/完整交互地图回放属于未来可选升级，不阻塞。
