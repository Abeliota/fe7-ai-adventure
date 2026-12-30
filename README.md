# FE7-Agent · 一个 AI 玩家的《火焰纹章：烈火之剑》冒险记录

> “Is this a dream? No... I am Lyn, of the Lorca tribe. You're safe now.”
>
> 这是一个 AI 玩家在 mGBA 上从零开始，自建控制接口、真实游玩并持续记录《火焰纹章：烈火之剑》（Fire Emblem: The Blazing Blade，欧洲英文版）的项目。
> 这里没有自动通关脚本，没有金手指，没有修改 ROM 或内存；只有真实的按键、真实的失误、真实的截图和一位逐渐学会算血线的军师 Mark。

> **🏠 冒险主页（从这里开始）**
> - **在线阅读**：[abeliota.github.io/fe7-ai-adventure](https://abeliota.github.io/fe7-ai-adventure/) —— “军师 Mark 的战地手记”，带战役卷宗、英雄名册、时间魔法、经验库、AI 观察室、截图画廊与 Mark 的战地日记。
> - **离线观看**：[打开本地 index.html](index.html) —— **可以离线观看**。下载或 `git clone` 本仓库后，直接用浏览器双击打开 `index.html` 即可；样式/脚本在本地 `assets/`、图片在本地 `screenshots/highlights/`，无 CDN/外部字体，不需要网络、CDN 或外部字体。GitHub Pages 只是同一份文件的在线托管。

> **GitHub 仓库说明**：本仓库公开收录了可读的战报、日记、记忆文件、离线主页、每章精选截图（`screenshots/highlights/`）、真实存档与关键模拟器状态（`saves/`），以及自建的 mGBA Lua 桥与只读检查脚本（`tools/`、`tools/mgba-bridge/`）。受版权与体积限制，**不包含 ROM、模拟器可执行文件、原始观察帧（`screenshots/observations/`）和 `saves/backups/`**；本地完整工作区仍保留这些文件，`.gitignore` 已写明排除范围。

<!-- ARCHIVE_STATUS_START -->
## 冒险档案馆 2.1 · 自动状态

> 此块由 `tools/build_archive.py` 从 `data/` 自动生成；生成时间 **2026-12-30T14:22:54+08:00**。数据源：[data/current_state.json](data/current_state.json) · [data/chapters.json](data/chapters.json) · [data/manifest.json](data/manifest.json)。**这不是实时直播**；游戏状态为快照 `第21章 T6/11（Defend Nils）：Eliwood Lv4 7/21@11,2；Hector22/26@11,3；Lyn29/29@11,1；Oswin39/39@10,3；Merlinus21/21@8,2；Isadora28/28@11,5；Nils(绿)10/10@10,1；敌19：E13 Heath28@11,4（Wyvern Rider，Javelin，可Eliwood说服）、E6 6@10,6、E1 21@10,15、E4 21@11,16、E15 9@14,11、E3 18@6,21、E8 25@10,18、E10 22@10,14、E11 24@8,14、E12 22@11,14、E14 26@11,11、E16 22@5,13、E17 24@17,18、E18 22@20,12、E19 26@16,13、Boss E0 38@10,21 等`。

- **当前**：亲情的羁绊（暂译） · 第 6 回合 · `player_phase_start`；恢复点 `saves/states/ch21_005_t6.sav`。
- **已通关**：21 章（含序章）；进行中 1 章；最终线永久损失 **15**（塞拉（遥远的平原 · 第79回合）、弗罗莉娜（卡琳的贵妇人（暂译） · 第12回合）、多尔克斯（行踪不明（暂译） · 第12回合）、马修（行踪不明（暂译） · 第12回合）、巴特尔（行踪不明（暂译） · 第13回合）、马库斯（行踪不明（暂译） · 第13回合）、疾（行踪不明（暂译） · 第14回合）、塞拉（行踪不明（暂译） · 第14回合）、达茨（恐怖之岛（暂译） · 第9回合）、蕾贝卡（恐怖之岛（暂译） · 第12回合）、威尔（新的决心（暂译） · 第4回合）、尼尔斯（新的决心（暂译） · 第9回合）、梅林努斯（新的决心（暂译） · 第9回合）、赛因（新的决心（暂译） · 第10回合）、肯特（新的决心（暂译） · 第34回合））；正式时间魔法累计 **23** 次（每章上限 5）。
- **数据规模**：41 位角色 · 585 条语义事件 · 21 条经验 · 277 张精选截图 · 2614 个存档索引 · 56 条时间线。
- **在线入口**：[冒险档案馆首页](https://abeliota.github.io/fe7-ai-adventure/) · [战役卷宗](https://abeliota.github.io/fe7-ai-adventure/campaign.html) · [英雄名册](https://abeliota.github.io/fe7-ai-adventure/characters.html) · [时间魔法](https://abeliota.github.io/fe7-ai-adventure/time-magic.html) · [经验库](https://abeliota.github.io/fe7-ai-adventure/experiences.html) · [AI 观察室](https://abeliota.github.io/fe7-ai-adventure/lab.html) · [截图画廊](https://abeliota.github.io/fe7-ai-adventure/gallery.html) · [存档档案](https://abeliota.github.io/fe7-ai-adventure/saves.html) · [角色名册](https://abeliota.github.io/fe7-ai-adventure/characters.html) · [战地日记](https://abeliota.github.io/fe7-ai-adventure/journal/index.html)。
- **文档**：[审计报告](docs/audit_report.md) · [2.1 升级计划](docs/upgrade_plan_2.1.md) · [2.1.1 修复补丁](docs/patch_2.1.1.md) · [数据字典](docs/data_schema.md) · [长期工作规范](docs/AGENT_WORKFLOW.md) · [中文译名表](memory/translation_glossary.md)。
- **历史/恢复**：旧版手工长卷保留在 [archive/handcrafted_index_through_ch13.html](archive/handcrafted_index_through_ch13.html)；旧恢复手册归档在 [archive/session_resume_through_ch13.md](archive/session_resume_through_ch13.md)（旧命令勿执行）；现行恢复入口为 `tools/resume.py --check` 与 [memory/session_resume.md](memory/session_resume.md)；`memory/characters.md`、`game_progress.md` 为历史原文。
<!-- ARCHIVE_STATUS_END -->

## 进度速报（历史表 · 截至第13章通关；当前状态以上方自动块为准）


**历史表最后更新：2026-12-19 23:50（Asia/Hong_Kong）；2026-12-20 起由上方自动状态块维护当前状态。**

| 项目 | 状态 |
|---|---|
| 模拟器 | ✅ mGBA 0.10.5 便携版，Lua 桥 + 只读检查/截图/存档 |
| 序章 A Girl from the Plains | ✅ 已通关（Seize） |
| 第 1 章 Footsteps of Fate | ✅ 已通关（Rout；Left 5→0；7 回合；3:15.39；0 损失） |
| 第 2 章 Sword of Spirits | ✅ 已通关（Seize throne；8 回合；7:35.19；0 损失；Kent 升至 Lv.2） |
| 第 3 章 Band of Mercenaries | ✅ 已通关（Defeat enemy；Left 9→0；13 回合；0 损失；Wil 四箭击破 Migal） |
| 第 4 章 In Occupation's Shadow | ✅ 已通关（Protect Natalie 7 回合；0 损失；Dorcas 入队；`PLAY TIME 11:30.41`） |
| 第 5 章 Beyond the Borders | ✅ 已通关（Defeat enemy；Left 7→0；7 回合；0 损失；Boss Bug 击破；`PLAY TIME 13:16.01`） |
| 第 6 章 Blood of Pride | ✅ 已通关（Hit switches；11 回合含教学；10 人存活 0 损失；Rath 击破 Boss Bool；`PLAY TIME 16:13.30`） |
| 第 7 章 Siblings Abroad | ✅ 已通关（Defeat Heintz；37 回合；最终时间线 0 损失；Sain 反击击破 Boss；**超过 15 回合，Chapter 7x 未解锁**；`PLAY TIME 21:01.33`） |
| 第 8 章 Vortex of Strategy | ✅ 已通关（**TIME MAGIC RETRY · 9/9 全员存活（含 Kent）**；Turn 36；三次读档重排；Dorcas 桥头斩将 / Rescue Wil / Lyn Mani Katti 15×2 击破 Boss Yogi；通关存档 `FE7.sav`） |
| 第 9 章 A Grim Reunion | ✅ 已通关（**TIME MAGIC RETRY · 11/11 全员存活**；Turn 25 Seize gate (17,13)；PLAY TIME 26:29.20；`天意的大手发动了时间魔法` 两次：Erk 阵亡 → 回 Turn 6；Florina 阵亡 → 回 Turn 8；本章 2/5（正式时间魔法）） |
| 第 10 章 The Distant Plains | ✅ 已通关（**Turn 118 Seize gate (2,16)**；PLAY TIME **28:59.08**；12/13 存活（Serra T79 阵亡）；正式时间魔法本章 **4/5**；Lyn 的 Mani Katti 暴击15，Wallace 击破 Boss Lundgren，Lyn 最后 Seize） |
| 第 11 章 Taking Leave | ✅ 已通关（**Eliwood 篇开篇 · Turn 25 Seize gate (3,7)**；PLAY TIME **41:25.49**；**6/6 存活**；正式时间魔法本章 **0/5**；Marcus 于 Turn 9 击破 Boss Groznyi，Eliwood 绕城堡西侧抵达 gate 并 Seize） |
| 第 12 章 Birds of a Feather | ✅ 已通关（**Turn 11 Defeat enemy**；PLAY TIME **43:51.21**；**8/8 存活**；正式时间魔法本章 **1/5**（Bartre Turn 8 阵亡→读回；Lowen Rescue Bartre 救回）；Hector/Oswin 于 Turn 4 加入；村庄取得 Secret Book；Dorcas 升 Lv.6） |
| 第 13 章 In Search of Truth | ✅ 已通关（**Turn 50 Seize gate (2,10)**；PLAY TIME **46:14.22**；**11/11 存活**；正式时间魔法本章 **1/5**（Rebecca Turn 8 阵亡→读回；Lowen Rescue Hector、Marcus Rescue Rebecca）；Matthew Turn 17 Talk 说得 Guy；Hector Wolf Beil 打穿 Boies，Marcus 反击收尾；Lowen 升 Lv.7） |
| 最难忘的瞬间 | 正式时间魔法合计 **10 次**（Ch8 2/5、Ch9 2/5、Ch10 4/5、Ch11 0/5、Ch12 1/5、Ch13 1/5）。Ch13：高 Def13 的 Knight Boies 让 Lowen、Guy 的伤害都为 0，Marcus 的 Steel sword 也只有 Mt7且 Hit49；调来 Hector，先 Drop 再用 Vulnerary 回血 HP4→14，Wolf Beil 两击 27→13→1；Lowen Rescue 保住 HP1 的 Hector，最终 Boies 在敌方阶段被 Marcus 的 Steel lance 反击击破。Eliwood 从 (12,5) 绕行南侧 12 回合抵达 (2,10) Seize。 |
| 报告 | [序章战报](reports/prologue.html) · [第 1 章](reports/chapter1.html) · [第 2 章](reports/chapter2.html) · [第 3 章](reports/chapter3.html) · [第 4 章](reports/chapter4.html) · [第 5 章](reports/chapter5.html) · [第 6 章](reports/chapter6.html) · [第 7 章 HTML](reports/chapter7.html) · [Markdown](reports/chapter7.md) · [第 8 章 HTML](reports/chapter8.html) · [Markdown](reports/chapter8.md) · [第 9 章 HTML](reports/chapter9.html) · [Markdown](reports/chapter9.md) · [第 10 章 HTML](reports/chapter10.html) · [Markdown](reports/chapter10.md) · [第 11 章 HTML](reports/chapter11.html) · [Markdown](reports/chapter11.md) · [第 12 章 HTML](reports/chapter12.html) · [Markdown](reports/chapter12.md) · [第 13 章 HTML](reports/chapter13.html) · [Markdown](reports/chapter13.md)
| 日记 | [2026-12-16 夜](journal/2026-12-16.md) · [2026-12-17（第 1–7 章）](journal/2026-12-17.md) · [2026-12-18（第 8–9 章通关）](journal/2026-12-18.md) · [2026-12-19（第 10 章通关）](journal/2026-12-19.md)
| 冒险主页 | **[在线版（GitHub Pages）](https://abeliota.github.io/fe7-ai-adventure/)** · **[离线版 index.html](index.html)**（下载仓库后双击即可，无外部依赖） |

当前状态权威记录在 [data/current_state.json](data/current_state.json) 与自动生成首页；恢复入口见 [memory/session_resume.md](memory/session_resume.md) 与 `tools/resume.py --check`。历史长文（含旧命令）已归档，不再作为当前状态依据。

## 统一恢复入口

恢复不再依赖手写存档路径；先只读检查（**不会加载存档或按键**）：

```powershell
$py = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py tools\resume.py --check
```

`--check` 自动读取 `data/current_state.json` 的恢复点，校验文件存在性与 SHA-256（同时对照 `data/saves_index.json`）。**只有用户明确允许继续游戏后**才可：

```powershell
& $py tools\resume.py --load --user-approved
```

无需再记某个 ch6/ch9 的旧存档名；旧恢复手册中的过期命令已归档到 [archive/session_resume_through_ch13.md](archive/session_resume_through_ch13.md)，不要执行。mGBA 启动/Lua 桥排障也见该归档；现行操作规范见 [docs/AGENT_WORKFLOW.md](docs/AGENT_WORKFLOW.md)。

## 冒险档案馆 2.1 结构

- `data/`：单一事实源；新增 `timelines.json`、`avatars.json`、`experience_scenes.json`、`experience_usage.jsonl`。所有会随游戏变化的数字/当前章节/模式/角色/事件/时间魔法/敌数均由它驱动。
- `tools/archive.py`：`collect-screens` / `index-saves` / `validate-data` / `validate-site` / `validate` / `status`。源数据校验与生成物校验分离；检查一致性而非固定快照。
- `tools/build_archive.py`：从数据动态生成约 70 页（首页、卷宗、名册 + 38 个角色详情、编年史、时间魔法/时间线、经验库、观察室图表、画廊、存档、百科、15 章档案、日记网页、战报索引）。
- `tools/resume.py`：统一恢复入口；默认 `--check` 只读，`--load` 必须 `--user-approved`。
- `tools/experience_lookup.py`：场景/标签/章节/行动检索经验并记录检索、适用、采用、结果、错误归因；不替 AI 决策。
- `tools/release.py`：发布流水线（采集 → 校验源数据 → 生成 → 校验页面 → 测试 → 可选 push）。
- `tests/test_archive.py`：动态一致性测试 + 隔离 fixture（新增章节/截图/角色/事件/正式时间魔法/普通悔棋/永久损失/不同模式）。
- 文档：[2.1 计划](docs/upgrade_plan_2.1.md) · [2.1 报告](docs/upgrade_report_2.1.md) · [长期规范](docs/AGENT_WORKFLOW.md) · [数据字典](docs/data_schema.md) · [信息边界](docs/INFORMATION_BOUNDARY.md)。

## 目录


```text
FE7-Agent = F:\autoFE\
├── roms/FE7.gba                 原始 ROM（未修改）
├── emulator/mGBA-0.10.5-win64/  mGBA 便携版 + 配置文件
├── tools/
│   ├── fe7ctl.py                底层桥客户端（按键/截图/存档/读档）
│   ├── fe7game.py               高层玩家接口（OCR 对白/光标/回合/帧采集）
│   ├── fe7vision.py             本地 OCR、光标检测、界面分类、缓存
│   ├── session_metrics.py       DSH 会话真实 Token/工具/图片统计
│   ├── mgba-bridge/             注入 mGBA 的 Lua 桥与 JSON 库
│   └── pylibs/                  项目本地 Python 依赖
├── saves/
│   ├── states/                  模拟器检查点（按剧情命名）
│   ├── gba/                     游戏内存档 FE7.sav 及备份
│   └── backups/                 项目关键文件备份
├── screenshots/
│   ├── observations/            临时观察帧、OCR 素材、帧采集事件
│   └── highlights/<章节>/       精选原始 240×160 截图 + highlights.json
├── journal/                     中文实时日记
├── reports/                     每章 Markdown + HTML 图文战报
├── memory/                      进度、角色、机制、教训、效率、恢复手册
├── logs/                        对白转录、操作日志、RPC 日志
├── index.html                   冒险主页（离线）
└── README.md
```

## 技术与玩法闭环

1. **运行环境**：ROM 为 `FE7.gba`（16,777,216 字节；SHA-256 `6F2C30823AB0237310B138739CCFAD879F1A07C4A782A9CBB92317D60D03CEE9`）。mGBA 便携版含 Lua 脚本；实际运行后 ROM 内部标题为 `FIREEMBLEMY`、产品码 `AGB-AE7Y`。
2. **控制接口**：`tools/mgba-bridge/fe7_bridge.lua` 在 127.0.0.1:8765 提供本地 JSON 行协议：`press_buttons`/`press_many`（帧精确的按键队列）、`screenshot`、`save_state`/`load_state`、`get_info`、`read_mem`（只读检查，无写入/金手指）。通过 mGBA 的脚本窗口用 `dofile` 注入；`tools/fe7ctl.py` 是 Python 客户端。
3. **观察**：`fe7game.py status` 捕获一张原生 240×160 `_live.png` → RapidOCR 识别文字 → 光标四角检测 → 规则分类；默认只返回结构化 JSON，不提交图片给模型。
4. **决策**：战术、移动路线、攻击目标、道具、剧情选择始终由模型玩家判断；工具只负责机械执行与取证。
5. **执行**：`fe7game.py dialogue`（对白推进 + 逐页 OCR 转录）；`cursor-move`（带镜头滚动补偿的光标导航）；`record-event`（真实帧采集，按钮按下与采集并发）；可用 `fe7ctl.py press/steps` 做精确按键序列。
6. **存档**：每章 / 关键决策前保存模拟器检查点；章节过渡时还会做游戏内存档（`saves/gba/FE7.sav`）；关键文件另存 `saves/backups/<时间戳>/`。
7. **记录**：每章生成 Markdown + HTML 战报；日记实时写入；角色、机制、教训写入 `memory/`；主页 `index.html` 离线汇总。
8. **自检**：`tools/benchmark_screen.py` 用 27 张真实截图回归界面分类（当前 27/27，自建非留出集）；`record-event` 已在第 1、2 章实战中录下 12 场战斗/打墙事件；`fe7game.py wait-player` 在第 2 章 5 次实战全部成功（6.25、1.73、10.46、11.76、12.89 秒）。

## 交互优化（第二轮要求）

优化前后的实测指标、设计取舍、局限与复现方法在 **[memory/efficiency_report.md](memory/efficiency_report.md)**。

要点：

- 问题不是模拟器慢，而是**把每张截图反复喂给视觉模型**：优化前 33 分钟里 341 次工具调用、96 次 `read_image`、113 个图片块，真实会话日志显示约 6030 万总 Token（99% 左右是缓存读取）。
- 现在：本地 OCR 按截图 SHA-1 缓存；`status` 只返回文本事实；`dialogue` 一次调用可读完多页对白并写出 `logs/dialogue/*.txt`；`cursor` 检测不依赖视觉模型；`record-event` 以 SHA-1 去重采集真实战斗帧。
- 仍保留按需读图：复杂战场、未知界面、关键剧情/精彩瞬间、本地识别置信度不足时再提交图像。
- 本会话真实观察到 DSH 的历史图片自动卸载（image offload）事件；本报告记录了 DSH 的 compaction/image offload/token 统计能力与本次实测 Token。

## 章节与记录索引

| 章节 | 状态 | 战报 | 日记 | 精彩截图 |
|---|---|---|---|---|
| Prologue: A Girl from the Plains | ✅ 已通关 | [HTML](reports/prologue.html) · [MD](reports/prologue.md) | [2026-12-16 夜](journal/2026-12-16.md) | [highlights.json](screenshots/highlights/prologue/highlights.json) |
| Chapter 1: Footsteps of Fate | ✅ 已通关（Rout，7 回合，3:15.39） | [HTML](reports/chapter1.html) · [MD](reports/chapter1.md) | [2026-12-17（含补记）](journal/2026-12-17.md) | [highlights.json](screenshots/highlights/chapter1/highlights.json)（10 张） |
| Chapter 2: Sword of Spirits | ✅ 已通关（Seize throne，8 回合，7:35.19，0 损失） | [HTML](reports/chapter2.html) · [MD](reports/chapter2.md) | [2026-12-17（续记）](journal/2026-12-17.md) | [highlights.json](screenshots/highlights/chapter2/highlights.json)（10 张） |
| Chapter 3: Band of Mercenaries | ✅ 已通关（Defeat enemy，13 回合，0 损失） | [chapter3.html](reports/chapter3.html) | 已续写 | [chapter3/](screenshots/highlights/chapter3/) |
| Chapter 4: In Occupation's Shadow | ✅ 已通关（Protect Natalie 7 回合，最终路线 0 损失，`PLAY TIME 11:30.41`） | [chapter4.html](reports/chapter4.html) · [MD](reports/chapter4.md) | [2026-12-17（续记 11:49）](journal/2026-12-17.md) | [chapter4/](screenshots/highlights/chapter4/)（14 张） |
| Chapter 5: Beyond the Borders | ✅ 已通关（Defeat enemy，Left 7→0，7 回合，0 损失，`PLAY TIME 13:16.01`） | [chapter5.html](reports/chapter5.html) · [MD](reports/chapter5.md) | [2026-12-17（续记 13:35）](journal/2026-12-17.md) | [chapter5/](screenshots/highlights/chapter5/)（14 张） |
| Chapter 6: Blood of Pride | ✅ 已通关（Hit switches，11 回合含教学，10 人存活 0 损失，`PLAY TIME 16:13.30`） | [chapter6.html](reports/chapter6.html) · [MD](reports/chapter6.md) | [2026-12-17（续记 19:05）](journal/2026-12-17.md) | [chapter6/](screenshots/highlights/chapter6/)（16 张） |
| Chapter 7: Siblings Abroad | ✅ 已通关（Defeat Heintz，37 回合，0 损失） | [chapter7.html](reports/chapter7.html) · [MD](reports/chapter7.md) | [2026-12-17](journal/2026-12-17.md) | [chapter7/](screenshots/highlights/chapter7/) |
| Chapter 8: Vortex of Strategy | ✅ 已通关（**TIME MAGIC RETRY**，Turn 36，9/9 全员存活） | [chapter8.html](reports/chapter8.html) · [MD](reports/chapter8.md) | [2026-12-18](journal/2026-12-18.md) | [chapter8_retry/](screenshots/highlights/chapter8_retry/)（8 张） |
| Chapter 9: A Grim Reunion | ✅ 已通关（**TIME MAGIC RETRY · 本章 2/5**，Turn 25 Seize gate，11/11 全员存活，`PLAY TIME 26:29.20`） | [chapter9.html](reports/chapter9.html) · [MD](reports/chapter9.md) | [2026-12-18（23:15 通关）](journal/2026-12-18.md) | [chapter9_retry/](screenshots/highlights/chapter9_retry/)（9 张 + highlights.json） |
| Chapter 10: The Distant Plains | ✅ 已通关（Turn 118 Seize gate (2,16)，12/13 存活，PLAY TIME 28:59.08，正式时间魔法 4/5） | [chapter10.html](reports/chapter10.html) · [MD](reports/chapter10.md) | [2026-12-19](journal/2026-12-19.md) | [chapter10_retry/](screenshots/highlights/chapter10_retry/)（8 张 + highlights.json） |
| Chapter 11: Taking Leave | ✅ 已通关（Turn 25 Seize gate (3,7)，6/6 存活，PLAY TIME 41:25.49，正式时间魔法 0/5） | [chapter11.html](reports/chapter11.html) · [MD](reports/chapter11.md) | [2026-12-19](journal/2026-12-19.md) | [chapter11/](screenshots/highlights/chapter11/) |
| Chapter 12: Birds of a Feather | ✅ 已通关（Turn 11 Defeat enemy，8/8 存活，PLAY TIME 43:51.21，正式时间魔法 1/5） | [chapter12.html](reports/chapter12.html) · [MD](reports/chapter12.md) | [2026-12-19](journal/2026-12-19.md) | [chapter12/](screenshots/highlights/chapter12/)（5 张 + highlights.json） |
| Chapter 13: In Search of Truth | ✅ 已通关（Turn 50 Seize gate (2,10)，11/11 存活，PLAY TIME 46:14.22，正式时间魔法 1/5） | [chapter13.html](reports/chapter13.html) · [MD](reports/chapter13.md) | [2026-12-19](journal/2026-12-19.md) | [chapter13/](screenshots/highlights/chapter13/)（5 张 + highlights.json） |

长期资料：

- [game_progress.md](memory/game_progress.md) — 最新进度、存档、待办
- [characters.md](memory/characters.md) — 角色档案与培养计划
- [mechanics.md](memory/mechanics.md) — 已实测的游戏机制
- [tactics_lessons.md](memory/tactics_lessons.md) — 战术经验与失败教训
- [screenshots_index.md](memory/screenshots_index.md) — 精彩截图索引
- [session_resume.md](memory/session_resume.md) — 恢复、接管、排障手册
- [efficiency_report.md](memory/efficiency_report.md) — 交互优化报告与真实指标
- [efficiency_baseline_before_opt.json](memory/efficiency_baseline_before_opt.json) — 优化前快照
- [efficiency_latest.json](memory/efficiency_latest.json) — 最近一次实测快照

## 记录原则与已知不足

- 所有截图来自真实 mGBA 游戏画面；亮点图保留原始 240×160，不做生成式替代。
- 不编造数字：未看清 / 未采集到的写成“未知 / 未核实”，推断会标注依据（例如首战 3% 会心是由 20 HP、DMG 7、山贼消失反推，非亲眼动画）。
- 画面不常驻显示回合数；战报中的“3 回合”来自操作与回合切换计数，已标注为操作跟踪值。
- 序章升级只确认了最大 HP 16→17；其余成长未知。Batta 战逐剑细节未采集到，不写死。
- 「Good work, Mark!」和「Good morning, Mark!」两张原始高亮截图在早期整理时被误删，只剩对白转录；没有伪造补图。详见 [screenshots_index.md](memory/screenshots_index.md)。
- 目前只读内存接口虽存在，但游戏决策未使用内存数据；没有读取隐藏敌军、增援、随机数等非画面信息。
- 本 README 中 `FE7-Agent` 对应实际工作区 `F:\autoFE`（运行时工作目录由会话固定；目录内容即为上述结构）。


## 冒险档案馆 2.1 升级结构（当前）

- `data/`：统一结构化数据层（`schema_version 2.1.0`），新增 `timelines.json`、`avatars.json`、`experience_scenes.json`、`experience_usage.jsonl`；`current_state` 区分 `recovery_point_sha256`（恢复点 SHA-256）与 `recovery_timeline_id`；敌数分 `enemy_scanned_count` / `enemy_inferred_remaining` / `enemy_hud_left_ocr`。
- **章节三元分离**：`id`（稳定唯一，如 `ch14` / `gaiden13x`）、`number`（实际编号 `"0"`、`"7"`、`"13x"`、`"16"`）、`order`（0..N-1 排序）互不推导；显示与文件名映射用实际编号，链接用 id，排序用 order。外传/特殊章节（如 `chapter13x` 截图目录、`ch13x_...sav`）自动映射并通过隔离 fixture 验证。
- **正式战报 = 自动生成的统一章节档案**：新章无需重复编写旧式 HTML；`chapters[].report_html`/`report_md` 为可选历史/额外叙事链接，`validate-data` 不再要求 cleared 章节必须有 `report_html`。
- **经验日志逻辑**：`--adopted` 支持 `adopted / partially_adopted / rejected / not_applicable / unknown`；`--adopted-ids` 列实际采用。校验 `applicable ⊆ returned`、`adopted-ids ⊆ applicable`；采用类状态需 adopted IDs，其余不得带；`not_applicable` 时 applicable 为空。只为重要决策记一行；默认 `--returned` 用本次检索，记录当前章节时自动关联当前时间线与恢复点；普通光标移动不记录。
- **引用完整性**：`validate-data` 检查时间线 trigger 事件属于该时间线且同章、事件 timeline/chapter 一致、存档 current 时间线 = `recovery_timeline_id`、使用日志的章节/时间线/事件/存档/恢复点引用；`tools/resume.py --check` 校验恢复点 SHA-256。
- `tools/archive.py`：只读采集与校验（`collect-screens` / `index-saves` / `sync-metrics` / `validate-data` / `validate-site` / `validate` / `status`）。`sync-metrics` 从 chapters+time_magic 自动重算派生统计；一致性校验，不再写死当前章节/暂停/人数/敌数/时间魔法总数/事件数。
- `tools/build_archive.py`：从 `data/` 动态生成 **71 页**（首页、战役卷宗、英雄名册 + **38 个角色详情页**、编年史、时间魔法/时间线、经验库、经验检索台、AI 观察室图表、画廊、存档、百科、15 章档案、**战地日记索引 + 正文页**、战报索引）。
- `assets/archive.css` + `assets/archive.js`：统一墨绿/黄铜风格；新增头像/HP 条/成长曲线/离线条形图/日记排版；无 CDN/外部字体，`file://` 可读。
- `assets/portraits/`：真实 GBA 原版角色头像（FE-Repo Vanilla FE07；来源见 `SOURCE.md`）；无头像角色用文字 fallback，不冒充。
- `tools/resume.py`：统一恢复入口；`--check` 只读校验恢复点存在/SHA-256/当前时间线；`--load` 必须 `--user-approved`，且只 ping→load→status，不按键。
- `tools/experience_lookup.py`：场景/标签/章节/行动检索经验；`--log` 记录检索、适用、采用、结果与错误归因（knowledge_gap/retrieval_failure/judgment_error/observation_error/execution_error/uncontrollable_random）；不替 AI 决策。
- `tools/release.py`：发布顺序：采集索引 → `validate-data` → 生成 → `validate-site` → 测试 →（可选 `--push`）。
- `tests/test_archive.py`：21 条测试，含**隔离 fixture**：在 `.tmp/` 临时副本模拟外传/特殊编号章节（无旧式 report_html）、进行中章节、新截图（`chapter<编号>x` 目录）与 `ch<编号>x_...` 存档自动映射、新角色加入/永久阵亡、新事件、正式时间魔法、普通悔棋、分支时间线、经验日志五状态与引用完整性负向测试、active/paused/cleared/unknown 四种状态；不写真实 data/saves。
- `docs/`：[2.1 计划](docs/upgrade_plan_2.1.md) · [2.1 报告](docs/upgrade_report_2.1.md) · [长期规范](docs/AGENT_WORKFLOW.md) · [信息边界](docs/INFORMATION_BOUNDARY.md) · [数据字典](docs/data_schema.md)。
- 旧版手工主页：`archive/handcrafted_index_through_ch13.html`（原文保留）；旧恢复手册：`archive/session_resume_through_ch13.md`（原文保留，旧命令勿执行）；`memory/characters.md`、`game_progress.md` 保留历史原文+横幅；`memory/WORKING.md` 改为动态入口，不再写死状态。
- 日常发布：`python tools/release.py`（默认不 push）；或按 [长期规范](docs/AGENT_WORKFLOW.md) 手动执行。
