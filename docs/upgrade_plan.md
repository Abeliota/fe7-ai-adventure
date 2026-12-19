# FE7-AI-Adventure 升级计划（审计后）

> 原则：保留军师 Mark/“天意的大手发动了时间魔法”品牌；不修改 ROM、不用金手指、不引入自动通关脚本；战术决策仍由 AI 玩家做；保留旧战报、失败线与存档；不提前使用未来剧情知识；真实/未知/推断分别标注。

## 0. 审计结论与优先级

审计结果见 [audit_report.md](audit_report.md)。最紧迫的不是继续写更多网页，而是**把状态口径统一、把过期/冲突文档标注清楚、把主页从手工维护改为数据生成**。因此顺序：

```
只读审计 → P0 数据层/校验/存档清单/隐私脱敏 → P1 生成式档案馆 + 经验闭环 + 统一章节档案 → P2 AI 统计/回放 → 长期规范
```

## 1. P0 · 数据架构与记录可靠性（先做）

**目标**：一个可验证、可版本化的真相源；旧 Markdown 保留为历史原文，不再充当多个“当前状态”。

| 交付 | 内容 | 验收 |
|---|---|---|
| `data/chapters.json` | 15 个章节条目（序章+1–13通关、14进行中）；stable id `prologue`,`ch01`…`ch14`；目标、回合、存活、永久损失、正式时间魔法、旧口径注记 | `chapters` ID 唯一/顺序连续；未知字段为 null；通关章有报告/高亮 |
| `data/current_state.json` | 当前暂停快照（第14章 Turn1 中途）：11 人队伍 HP/Lv/EXP/位置、已行动状态、16 个已扫描敌人、恢复点、未知项、非直播声明 | `is_live=false`；恢复点存在；马库斯已行动/多尔克斯未知均如实记录 |
| `data/time_magic.json` | 正式账本（10 条逐条：谁、回合、原因、回档点、重排、结果）；永久损失；普通悔棋 5 类；平行时间线 | 正式总数=10；每章 used 与章节字段一致；Ch8=2正式/3次读档；早期 null 不为0 |
| `data/characters.json` | 38 名角色；当前队伍、琳篇同伴、Boss、NPC；历史属性快照按章节保留；塞拉跨篇章状态 | 当前11人匹配 current_state；旧快照不被覆盖；暂离不作为阵亡 |
| `data/events.jsonl` | 41 条语义事件：正式回档+宝箱/加入/升级/救援/Boss/暂停；证据/置信度/时间线 | 与 raw actions 日志分开；事件 ID 唯一；引用章节存在；失败线保留 |
| `data/experiences.json` | 16 条结构化经验（机制/战术/地图/操作/元规则）；来源、证据、例外、应用、违反、置信度 | ID 唯一；有 actual applications 与 violations；Ch13 高防Boss经验可检索 |
| `data/screenshots.json` | 138 张精选截图规范化（旧 items + 新 images）；章节/类型/角色/时间线/原注 | 文件存在；两套 schema 均出现；旧线 ch8-old 保留 |
| `data/saves_index.json` | 998 个 states/gba 存档：SHA-256、大小、章节/回合/用途/时间线、是否当前恢复点；重复组 | 所有路径存在；current_recovery 唯一；重复组只记录不删除 |
| `data/metrics.json` | 章节最终线统计 + AI 效率快照；明确 unknown=null、总 Token 含 cache、非实时 | 与章节一致；不含本机绝对路径 |
| `data/audit_findings.json` | 15 条审计发现（AUD-001…015）：证据/影响/状态/缓解 | ID 唯一；旧问题不删除 |
| `tools/archive.py` | `collect-screens` / `index-saves` / `validate` / `status`；只读数据与存档 | validate 通过；不写 saves；不发送按键 |

**数据版本**：`schema_version: "2.0.0"`；每个 JSON/JSONL 的记录带稳定 ID。`data/manifest.json` 保存源数据 SHA-256、计数、生成时间。  
**迁移策略**：不自动重写旧 Markdown；从现有报告/运行状态/文件名人工整理并标 `source`/`confidence`/`nullable`；旧原文保留；对无法核实内容使用 `null`/“未知/未记录”，不以0代替。

## 2. P1 · 冒险档案馆与战报升级

**目标**：主页从无限堆叠的章节长页升级为“档案馆入口”；独立页面统一导航/配色/响应式；旧手工长卷完整保留。

| 页面 | 内容 |
|---|---|
| `index.html`（生成） | 当前暂停状态、恢复点、最近通关、当前11人、最近事件、最近5图、统计、入口、数据诚实声明；不伪装直播 |
| `campaign.html` 战役卷宗 | 15条章节、状态/关键词筛选、目标/回合/存活/损失/时间魔法；链接统一章节档案与旧战报 |
| `character.html` 英雄名册 | 38人，按当前队伍/琳篇同伴/Boss/NPC/搜索筛选；身份/职业/状态/快照/评价/培养；篇章状态分开 |
| `chronicle.html` 冒险编年史 | 41条语义事件时间轴；章节筛选/搜索；证据/置信度/时间线 |
| `time-magic.html` | 额度表、10条正式回档、永久损失、普通悔棋5类、平行时间线 |
| `experiences.html` | 16条经验卡片、分类筛选、应用/违反闭环、证据链接 |
| `lab.html` AI观察室 | 各章指标表、效率快照（Token三段/工具/图片/运行时长）、方法论、未知字段 |
| `gallery.html` | 138张真实截图；章节/类型/角色/关键词筛选；新旧 schema 保留 |
| `saves.html` | 998条索引摘要、当前恢复点、重复组、可搜索全表；不删除存档 |
| `lore.html` 剧情百科 | 仅已出现/已确认：8地名/势力、10术语、4对白、7关系；中文译文注明 |
| `chapters/<id>.html`（15页） | 统一模板：①章节档案 ②战前计划（缺失说明）③战斗经过/事件 ④真实截图 ⑤失败/时间魔法 ⑥成长与资源 ⑦MVP/决策/失误/幸运（AI主观评选注明）⑧证据/存档；旧战报完整全文单独链接 |
| `reports/index.html` | 统一章节档案 vs 旧战报全文索引；不删旧文 |
| `archive/handcrafted_index_through_ch13.html` | 旧手工主页原文（base 修正+历史横幅） |

**统一战报策略（不推翻旧文）**：旧 `reports/*.md/html` 作为“历史全文”保留；新 `chapters/*.html` 是“结构化章节档案 v2”，用于统计/口径/复盘/证据/筛选。新章节按中文译名写作；旧文历史差异不改写，用数据层与审计注记说明。

## 3. P1 · 长期记忆与经验闭环

- **分层**：Working=`data/current_state.json`（简短、可恢复）+ `memory/WORKING.md`；Episodic=`events.jsonl`/`time_magic.json`/旧战报；Semantic=`lore.json`/mechanisms/翻译表；Procedural=`experiences.json`。恢复时先读简版，不再先读全部长文。
- **经验字段**：id/标题/分类/内容/触发/来源章节/证据/例外/置信度/验证/应用/违反；已建 16 条。
- **闭环**：战前检索→回合检查→行动后核对→战后复盘→更新经验；`AGENT_WORKFLOW.md` 固化为长期规范。
- **程序边界**：`archive.py validate` 只检查结构/客观字段/链接/口径，不替代 AI 决策，也不自动写入战术结论。

## 4. P2 · AI成长统计与回放

- `lab.html`：章节最终线指标 + 历史 AI 效率快照；强调口径（最终线/全部尝试、PLAY TIME/AI运行时间、输入/缓存/输出）。
- `chronicle.html` + `chapters/*`：基于真实语义事件/真实截图的回合时间轴；不虚构坐标或状态。
- **交互式战场地图 / 完整逐回合回放**：需要可靠的地图坐标/地形/单位状态采集；当前只到“事件+截图时间轴”。已留 `data/current_state.json` 的 enemy_positions 与真实截图，不凭空造回放。未实施原因与后续方案见升级报告。

## 5. 验收清单

- 数据版本/ID 唯一；当前状态与恢复点一致；章节/角色/时间魔法统计一致；
- 内链/截图/存档存在；生成页面 offline `file://` 与 Pages 可读；桌面/移动响应式（CSS `max-width`/媒体查询）；
- 构建不改变游戏存档；未知字段不为0；旧文档、旧战报、旧时间线不删；
- `python tools/archive.py validate` 通过；`python -m unittest discover -s tests` 全部通过；
- 每章结束走 [AGENT_WORKFLOW.md](AGENT_WORKFLOW.md)。
