# FE7-AI-Adventure 只读审计报告（2026-12-20）

> 范围：升级前的仓库源码、存档、运行状态、主页、战报、日记、角色档案、战术经验、日志与 Git 跟踪内容。  
> 方法：只读命令 + 现有报告/图片/状态文件核对；未向 mGBA 发送按键，未修改 ROM、存档或游戏内存。审计期间只新增/修改了 `data/`、`tools/archive.py`、`tools/build_archive.py`、`assets/`、`docs/`、`tests/`；所有历史文档与旧战报保留原文。  
> 当前权威游戏快照：第14章《蠢动者们》第1回合中途**暂停**，恢复点 `saves/states/ch14_08_t1_mid_stopped.sav`（2026-12-20 00:36:03）。详情见 [data/current_state.json](../data/current_state.json)。

## 一、当前架构（升级前）

| 层 | 已有实现 | 主要文件/资产 | 评价 |
|---|---|---|---|
| 模拟器与输入 | mGBA 0.10.5 + Lua 桥；`fe7ctl.py`（ping/press/steps/save/load/read）、`fe7game.py`（status/dialogue 等） | `tools/fe7ctl.py`、`tools/fe7game.py`、`tools/mgba-bridge/`、`tools/fe7vision.py` | 可直接复用；不修改 ROM，也没有自动通关脚本。 |
| 游戏存档 | 977 个状态、20 个 GBA 存档；另有本机未跟踪 backups | `saves/states/`、`saves/gba/`、`saves/backups/` | 真实、充足；缺清单与当前恢复点指针；有重复。 |
| 原始记录 | 3074 条 `actions.jsonl`；86MB `bridge_rpc.jsonl`（本地未跟踪）；244 个本地日志文件 | `logs/`（`.gitignore` 已排除） | 是工具流水，不是语义事件；缺少“为什么”和结果字段。 |
| 叙事记录 | 14 章 `md` + `html` 战报、4 篇日记 | `reports/`、`journal/` | 内容丰富；模板不统一；有旧英文名、旧口径与早期坐标体系。 |
| 长期记忆 | runtime_state、game_progress、characters、mechanics、tactics_lessons、session_resume | `memory/` | 有大量真实积累，但“当前状态”多份并存且互相同步不足。 |
| 网站 | 单文件手写 `index.html`，内联 CSS、离线可读 | `index.html` | 风格出色；Hero/数据/战术板/日记手工维护，容易滞后。 |
| 精选图片 | 15 个 highlights 目录；新旧两套 JSON schema | `screenshots/highlights/` | 153 个文件/5.69MB 已跟踪；旧 `chapter8` 是废弃线，`chapter8_retry` 是最终线。 |
| 元数据 | `efficiency_latest.json`、benchmark、screenshots_index | `memory/` | 有真实 Token/工具/图片快照；尚未和章节数据连接。 |

## 二、已具备、可直接复用的能力

- **真实游玩链路**：Lua 桥按键/截图/状态保存、OCR 与界面分类、对话推进、只读内存扫描；全部真实，不用金手指。
- **历史真实性**：旧失败线（Ch8 旧 Turn43/8人；Ch7 两次 Erk 阵亡；Ch10 多次回档与永久阵亡；Ch12/13 回档）都有原报告和存档保留。
- **故事与可视化**：墨绿/黄铜战地手记视觉；真实 GBA 截图；时间魔法“天意的大手”叙事品牌已经形成。
- **已有经验素材**：战术教训、机制、角色观察、效率报告内容丰富；可以结构化而不丢原文。
- **已有游戏规则**：正式时间魔法（每章5次、仅阵亡回档计入）已经被玩家与报告执行；普通悔棋有口头记录。 

## 三、已确认的问题（AUD 编号见 [data/audit_findings.json](../data/audit_findings.json)）

### 高优先级
1. **`memory/session_resume.md` 严重过期**：顶部仍写“最新进度：序章、第1–7章已通关；当前 Chapter 8 Turn 3；Kent 已阵亡”（最后更新 2026-12-17 22:30），实际已到第14章。→ 已在顶部加历史横幅，当前状态改由 `data/current_state.json` 提供。
2. **`memory/characters.md` 过期且混用旧线**：最后更新 2026-12-17 07:10，只写到琳篇早期；未记录艾利乌德篇 11 人、第14章状态；Kent/Serra 的阵亡与回归需要按篇章区分。→ 新增 `data/characters.json` 与英雄名册，旧文加历史横幅。
3. **`memory/game_progress.md` 混合多个时代“当前进度”**：顶部是 2026-12-18 16:30 的 Ch9 起点，后半追加了 Ch10–13 通关。→ 旧文保留+横幅；当前状态以结构化文件为准。
4. **主页手工维护会滞后**：用户指出首页长期停在 Chapter9/11；检查确认顶部 FIELD LOG、Hero、统计、战术板、日记卡片、工具箱与 runtime 描述都曾落后于战况表。→ 改由生成器从数据生成；旧手工长卷完整保留在 `archive/handcrafted_index_through_ch13.html`。
5. **公开仓库含 6 处本机账户绝对路径**：`README.md`、`memory/efficiency_report.md`（3 处）、`memory/session_resume.md`、`tools/session_metrics.py` 出现 `C:\Users\78637`；未发现 API key/secret/password 等密钥。→ 已替换为 `%USERPROFILE%`/`$env:USERPROFILE`/`Path.home()`，并加入校验。历史 Git 提交未重写（不篡改历史）。
6. **存档体积与重复**：`saves/` 共 2962 个文件/276.6MB；Git 跟踪 996 个/137.85MB；对 `saves/states`+`saves/gba` 的 998 个 `.sav` 建索引：991 个唯一 SHA-256、7 组重复（浪费约 0.4MiB）；若把本机 `saves/backups` 也纳入，曾统计到 1488 个 `.sav`、992 个唯一、171 组重复、浪费约 56.4MB。→ 未删除任何存档；生成 `data/saves_index.json` 与 `saves.html`；内容去重留待确认。

### 中优先级
7. **`runtime_state.json` 混入旧操作，结构不稳**：`last_public_state` 以 Ch10 时代文本开头并追加约69KB；`time_magic_used` 缺 Chapter 11；同时存在 `Chapter 10` 与 `chapter10` 两种键。→ 保留兼容键；新增 `data/current_state.json`、`data/time_magic.json` 与 `canonical_state` 指针。
8. **第8章“3次读档”与“正式2/5”的口径**：原报告写“三次时间魔法/三次读档重排”，正式账本只有 Kent T2、Serra T5 两次；T14 Sain/Dorcas 属风险预防/悔棋。→ 两套数字分别保存；网页明确显示“3次读档、2次正式、1次普通悔棋”，不改写原文。
9. **第13章可核实性缺口**：报告写“全12敌击破、蕾贝卡T8阵亡、读回 ch13_27_t13_start.sav”；读回点标签是 t13，且初始敌数已无法从当前只读扫描复核。→ 置信度 medium，保留原文与注记，不擅自改数。
10. **第14章敌数冲突**：HUD OCR 读到 `Left21`，只读内存扫描到 17 个活跃敌方槽（停手时16，已击破1）。→ 当前只记“扫描16”，总数未知；不把21当事实。
11. **图片两套 schema**：`chapter1`–`chapter7`/`prologue` 用 `items`（event/why/characters），`chapter8_retry` 后使用 `images`（turn/caption）；直接取 `images` 会把旧集数量看成0。→ 统一规范化为 `data/screenshots.json`（138 条），旧文件不动。
12. **战报模板与译名不一致**：Chapter1–7 标题/格式各异，混用屏幕坐标与世界坐标；Chapter13 仍用英文人名/装备名；用户要求以后全中文。→ 建 `memory/translation_glossary.md`；旧战报保留为历史全文；新“结构化章节档案”+“中文译名约定”成为后续规范。
13. **缺少自动测试与发布流程**：此前手工改多个文件、push 经常超时。→ 新增 `tools/archive.py`（validate/status）、`tools/build_archive.py`、`tests/test_archive.py`、`docs/AGENT_WORKFLOW.md`。

### 低优先级 / 已判定为“未知”
14. **普通悔棋全量次数未知**：`actions.jsonl` 没有逐条标记读档原因；只列有证据的类别（风险预防、菜单、侦察、刻意 RNG、崩溃恢复）。`metrics.json` 中为 `null`，不是 0。
15. **序章–第7章正式时间魔法未知/旧规则**：不强行折算为正式次数；数据中为 `null`（不是0）。
16. **第10章塞拉双事件**：T71 早些时间线阵亡→回档救回（正式#2）；最终线 T79 再次阵亡且选择不回档（永久损失）。两件事分开记录。
17. **塞拉跨篇章状态**：琳篇最终线永久阵亡；艾利乌德篇（Ch12–14）以 Lv1 HP17 再次可操作。按篇章记录，不写成同一时间线复活。

## 四、核验后的统计（最终线 vs 全部尝试）

- 已通关 **14** 章（序章+第1–13章）；进行中 **1** 章（第14章）。
- 最终线永久损失 **1**：塞拉（琳篇 T79）；其余所有显示存活/在队的角色未记永久损失。
- **正式时间魔法累计 10 次**：Ch8 2（Kent、Serra）、Ch9 2（Erk、Florina）、Ch10 4（Lucius T13、Serra T71、Lyn T105、Wallace T107）、Ch11 0、Ch12 1（Bartre T8）、Ch13 1（Rebecca T8，标签待复核）；每章上限5，剩余见时间魔法页。
- **读档/重排 ≠ 正式时间魔法**：Ch8 共3次重排（2正式+1悔棋）；Ch13 有多次攻击Miss读回；Ch14 有对白/菜单误入存档后读回——均不计正式。
- 废弃时间线：Ch7 两次 Erk 阵亡旧线；Ch8 Turn43/8人/Kent 阵亡旧线；Ch10 多次回档；Ch12/13 回档线。均保留在旧战报/旧存档，不删除。

## 五、数据层升级的边界与未解决事项

- **未做**：存档去重/删除、Git 历史重写、重写 14 篇旧战报全文、提前写入第15章及之后/未遇到的剧情、未采集的逐项成长加点与装备耐久。
- **开放问题**：Ch13 的 T8/T13 标签、第14章敌数口径、普通悔棋全量、Ch14 绿色 NPC 艾尔克是否可说得很、塞拉/奥尔森等跨篇章状态解释；均标为未知/待核实。
- **暂不宣称**：网站不是实时直播；AI 效率数据不是当前升级工作的统计；回合数不能直接当作能力提升指标。

## 六、分阶段升级计划

详见 [upgrade_plan.md](upgrade_plan.md)；实施结果见 [upgrade_report.md](upgrade_report.md)；长期工作规范见 [AGENT_WORKFLOW.md](AGENT_WORKFLOW.md)。
