# FE7-AI-Adventure · 长期工作规范（2.1）

> 目标：让档案随未来游戏进度**自动演化**，让 AI 的经验、角色观察、时间和战报形成可追溯闭环；本文件只写规则与命令，**不再重复保存容易过期的具体游戏状态/存档名**。当前状态只看 `data/current_state.json`、`data/timelines.json` 与生成首页。

## 0. 三条原则

1. **单一事实源**：游戏状态/章节/事件/时间线/角色/经验都在 `data/`；网页、README 自动块、统计由 `tools/build_archive.py` 生成。不要手改生成页面。
2. **默认只读，用户授权才继续**：未获用户明确允许，不加载存档、不发按键、不写游戏内存档。恢复入口只有 `tools/resume.py`；默认 `--check` 只读。
3. **真实与边界**：不改 ROM、不用金手指、不预知未来剧情/随机结果、不用未揭示的游戏内存信息；旧存档/旧战报/失败线不删；历史无可靠记录的数据保持未知，不追溯补造。技术维护与正常游玩分开。

## 1. 每次会话恢复：Working Memory First

```powershell
$py = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py tools\resume.py --check
```

1. 读 `resume.py --check` 输出：mode、恢复点、时间线 ID、SHA-256 校验、next_actions、uncertainties。**校验失败就停止并核对**。
2. 读 `data/current_state.json`（当前快照；不是实时直播）与 `data/timelines.json` 对应时间线。
3. 只读 `data/chapters.json` 当前章 + `data/time_magic.json` 当前章额度。
4. 按场景检索经验（见 §3）；不要先读历史长文 `game_progress.md` / `runtime_state.json` 的旧“当前状态”。
5. 需要背景时才读 `data/events.jsonl`、人物/百科/战报；旧 `memory/characters.md`、`game_progress.md`、`archive/session_resume_through_ch13.md` 只是历史原文。
6. 用户明确允许继续后，才可运行 `& $py tools\resume.py --load --user-approved`（工具只 ping → load → status；不按键、不决策）。mGBA 启动/Lua 桥排障见归档手册，忽略其中旧命令。

## 2. 只读内存信息边界

详见 [INFORMATION_BOUNDARY.md](INFORMATION_BOUNDARY.md)。要点：

- 允许：当前画面/已出现 UI 的 OCR、菜单/光标/预测面板、已显示的单位属性与装备、地图上已可见的敌方位置/HP、玩家自己的存档/行动日志。
- 用于**当前决策**的敌方信息仅限游戏已经揭示的当前单位/当前回合可视信息；不得使用隐藏的敌方增援表、章节全图敌军总数、Boss 隐藏物品、未来剧情/关卡数据、RNG 序列。
- 只读扫描到的“敌方槽位/总数”是**观察层**，不与 HUD OCR、推断剩余混淆：`enemy_scanned_count`（扫描活跃槽）、`enemy_inferred_remaining`（推断剩余）、`enemy_hud_left_ocr`（OCR 未核实）分字段；记录 uncertainties。
- 不把未揭示信息提供给 AI 作为决策输入；不提前读取本章之后的对话/地图/存档内容。

## 3. 回合与经验应用闭环

### 三个时刻
- **回合开始 / 战前计划**：`--scene turn_start` 或 `planning`；确认目标/可行动单位/威胁/已检索经验。
- **准备结束回合**：`--scene end_turn`（或 action=end_turn）；算敌方总伤害、残血、Boss 射程、地形回复、治疗者安全。
- **高防 Boss / 残血 / 救援 / 招募 / 重要任务**：`boss_high_def`、`low_hp`、`rescue`、`recruit`、`objective`。

### 检索命令（只检索，不决策）
```powershell
& $py tools\experience_lookup.py --scene end_turn --chapter ch14
& $py tools\experience_lookup.py --scene boss_high_def --chapter ch14 --action attack --limit 4
& $py tools\experience_lookup.py --tag Rescue --chapter ch14
& $py tools\experience_lookup.py --list-scenes
```
- 工具返回简洁经验（ID/标题/触发/来源/例外/应用与违反次数）。**AI 自己判断是否适用、是否采用**；工具不选行动、不动单位。
- 由 AI 在行动/回合后记录：`retrieved`（返回了哪些）、`applicable`（哪些真正适用）、`adopted`（是否采用：adopted/partially_adopted/rejected/not_applicable/unknown）、`outcome`（success/partial/failure/unknown/not_applicable）、`result_zh`、`error_category`。

```powershell
& $py tools\experience_lookup.py --scene low_hp --chapter ch14 --turn 2 --log `
  --returned EXP-003,EXP-005,EXP-011 --applicable EXP-005,EXP-011 `
  --adopted adopted --adopted-ids EXP-005 --outcome success --result "退回安全格并结束回合" `
  --error-category none
```
- 采用状态枚举：`adopted` / `partially_adopted` / `rejected` / `not_applicable` / `unknown`；`--adopted-ids` 只列**实际采用**的经验。逻辑校验：`applicable ⊆ returned`、`adopted-ids ⊆ applicable`；`adopted`/`partially_adopted` 必须有 `--adopted-ids`；`rejected`/`not_applicable`/`unknown` 不得带 adopted IDs；`not_applicable` 时 `applicable` 必须为空。未显式 `--adopted` 但有 `--adopted-ids` 时自动视为 `adopted`；没有采用时默认 `unknown`。也兼容旧简写 `--adopted EXP-005`（等价 adopted-ids）。
- **轻量原则（重要）**：只为**重要决策**记一条：回合开始/结束回合、高防 Boss、残血/救援、招募、任务/外传节点、时间魔法/读档、发生错误或新教训。**不要为每一次普通光标移动、菜单翻页、查看预测、普通攻击/待机逐条写分析**；常规移动不产生 usage 记录。一次决策只记一行；`--returned` 可省略（默认本次检索结果），`--applicable` 只列真正适用的，`--adopted-ids` 只列真正采用的。记录不应拖慢游玩；没有经验适用的普通行动无需强行记录。
- 日志会自动在“记录当前章节”时关联 `timeline_id`（当前 `recovery_timeline_id`）与当前恢复点 `save_id`；也可用 `--timeline/--event/--save-id/--recovery-point` 显式引用（可省略，不强制）；填了就必须存在且章节/时间线/事件一致。
- 错误归因：`knowledge_gap`（知识缺失）/ `retrieval_failure`（检索失败）/ `judgment_error`（判断失误）/ `observation_error`（观察错误）/ `execution_error`（操作错误）/ `uncontrollable_random`（不可控随机）/ `none`。可用 `--error-note` 说明。
- 若失败暴露新教训：更新 `data/experiences.json` 的 `violations`/`applications`、`evidence`、`exceptions_zh`，必要时新增经验并同步 `data/experience_scenes.json`；不要覆盖旧条目，除非修正事实错误且记原因。
- 结构化使用日志位于 `data/experience_usage.jsonl`；记录器会校验枚举和 ID。

## 4. 每次读档 / 时间魔法 / 时间线

**顺序：先建时间线分支 → 写事件 → 更新账本 → 更新当前状态 → 索引/校验。** 不要仅靠存档文件名推断新记录所属时间线。

1. 在 `data/timelines.json` 新登记唯一 ID（如 `ch15-retry-01`）：`parent_id`、`trigger_event_id`、`rollback_turn`、`rollback_checkpoint`、`status`（active/final/abandoned/failed/superseded/historical）、`label_zh`、`summary_zh`、`evidence`。
2. 新 `data/time_magic.json → formal_events` 事件带 `timeline_id`、阵亡者、原因、回档点、新方案、结果；同时在 `events.jsonl` 以相同 ID 写正式时间魔法事件；更新 `chapters_summary` 与新章节额度；若永久损失则更新 `permanent_losses` 与 chapter/permanent 状态。
3. **正式时间魔法**：仅“发现已阵亡→回档”，每章上限来自 `limit_per_chapter`（当前 5，由数据字段，不在代码写死）。
4. **普通悔棋**：攻击 Miss 后读回、菜单纠错、侦察、风险预防、刻意 RNG 尝试等，不计正式；结构见 `ordinary_undo.categories`（有证据例子；全量未知时 `count=null`，不填 0）。
5. **模拟器故障恢复**：单列 `failure_recovery` 类别/事件备注，不占正式；无法区分则 unknown。
6. 读档后更新 `data/current_state.json`：`recovery_point`、`recovery_point_sha256`、`recovery_timeline_id`、`observed_at`、party/hp/acted、enemy 字段、uncertainties；然后 `index-saves`。
7. 旧时间线、旧事件、旧存档不删；新分支不覆盖旧线。

### 章节编号 / ID / 顺序（不要混用）

- `chapters.json`：`id` 是稳定唯一字符串（如 `ch14`、`gaiden13x`）；`number` 是**实际章节编号**（`"0"`=序章、`"7"`、`"13x"`、`"16"` 等，可含字母）；`order` 是连续整数排序（0..N-1），只用于展示排序与时间线排序。三者独立，**不要从 id 或 order 推导显示编号，也不假设 order==number**。
- 显示：序章→“序章”；普通→“第{n}章”；带字母/外传 → “外传 · 第{n}章”（如 `13x` → 外传 · 第13x章）。排序用 `order`；链接文件名用 `chapters/<id>.html`。
- 截图目录：优先在章节 `highlights` 字段写路径；未写时按目录名 `chapter<number>`/`ch<number>` 自动映射（如 `chapter13x` → 编号 `13x` 的章节；`prologue`/`chapter0` → 序章）。外传章节推荐显式写 `highlights`，但 heuristic 也支持 `chapter7x` 这类。
- 存档文件名：`ch<number>_...`（如 `ch13x_01_t3_start.sav`、`ch16_02_start.sav`）会按 `number → id` 映射；`ch8r_...` 等历史重试前缀仍会按数字回退到对应主线章。**新时间线/分支不能只靠文件名推断**；新读档仍必须在 `timelines.json` 登记，存档用途/时间线以登记表与 `recovery_timeline_id` 为准。
- 外传/特殊章节的 `report_html` 可为 null（统一章节档案即正式战报）；`timelines.json` 的 `chapter_id` 用稳定 `id`，`chapter.number` 仅用于展示与文件命名映射。

## 5. 新章节 / 战前 / 战中 / 战后记录（从第14章及后续）

新字段从第14章起在实际游玩中记录；旧章节保持“未记录”，不追溯补造。

### 战前（准备画面/进入地图后、行动前）
- `chapters.json`：`prebattle_plan_zh`（列表）、`deployment_zh`（列表）。
- 若本章有新增角色：`characters.json` 追加角色（snapshots 初始）、`events.jsonl` 写 recruit/加入事件、`timelines.json` 关联。
- 通过**正常游戏界面**（状态/装备/道具菜单）采集角色快照：HP/等级/EXP/位置/装备/道具耐久/武器熟练度/属性；写入 `characters.json → snapshots`（追加，不覆盖旧快照）。未记录的字段写 null/未知，不根据职业猜测。
- 每章在 `data/avatars.json` 为新角色加真实头像（找不到原版头像用 fallback，不冒充）。

### 战中关键决策（事前记录）
- 在 `chapters.json → key_decisions` 按回合追加对象：`turn`、`decision_zh`、`rationale_zh`（当时依据，不能事后补成“早就知道”）、`expected_zh`、`outcome_zh`（事后实际，可留空后补）。
- 重要选择发生时同时可写 `events.jsonl`；不要等章末凭记忆重构成完美计划。
- 记录行动结果时：`enemy_scanned_count` / `enemy_inferred_remaining` / `enemy_hud_left_ocr` 分开；普通敌兵击破用 `enemy_defeated`，只有 Boss 相关才用 `boss_damage`/`boss_defeated`/`boss_counter_kill`；`target_kind=generic_enemy` 标明普通敌。

### 战后（章节通关后、开始下一章前）
- `chapters.json`：`turns/play_time/survivors/party_total/permanent_losses/formal_time_magic_used`、`mvp/mvp_basis`、`best_support/best_support_basis_zh`、`best_decision`、`biggest_mistake`、`luckiest`、`plan_vs_result_zh`、`growth_and_resources_zh`、`story_summary_zh`、`postbattle_review_zh`、`next_chapter_plan_zh`、`notes`。`plan_vs_result_zh` 区分事前计划与事后结果。
- 追加快照（战前/战后各一次）、`events.jsonl` 事件、`time_magic.json` 回档/永久损失、经验应用/违反/使用日志。
- 更新 `data/current_state.json` 到通关/下一章准备状态（mode=cleared 或 paused/active；静态页 is_live=false）；新章节条目、timeline、metrics 同步。
- 写 Mark 第一人称日记 `journal/YYYY-MM-DD.md`（故事/人物感受为主，不复述整份战报；新作全中文译名）；重建后自动出现 `journal/<date>.html` 与索引。
- 旧战报全文保留不动；新章按统一模板由 `chapters/<id>.html` 自动生成（无需手写 HTML）。
- **正式战报 = 自动生成的 `chapters/<id>.html` 统一章节档案**。新章**不要求**另写旧式 HTML；`report_html` / `report_md` 是可选的旧式或额外叙事链接，可为 `null`。`validate-data` 只要求“填了就必须存在”，不再要求 cleared 章节必须有 `report_html`；`reports/index.html` 对已通关但无旧式 HTML 的章节显示“以统一章节档案为正式战报”。

## 6. 英雄名册 / 评价 / 培养计划

- 角色详情页自动读取头像、HP 条、属性、装备/耐久、熟练度、快照、成长曲线、贡献/救援/阵亡、评价与培养历史。
- 排序：`observed_at` 优先；无 observed_at 时按章节 order + 回合；**不假设 snapshots 数组第一项最新**。
- 新评价写入 `characters.json → evaluations`（`id`、`chapter_id`、`summary_zh`、`basis_zh`、`author`）；新培养计划写入 `development_plans`（`id`、`chapter_id`、`status`、`plan_zh`、`note_zh`）。**追加，不覆盖旧评价**；旧单条 `ai_evaluation_zh`/`development_zh` 保留作历史汇总。

## 7. 校验 / 构建 / 发布（顺序固定）

```powershell
# 更新 data/ 后（人工）
& $py tools\archive.py collect-screens      # 截图索引（也可先）
& $py tools\archive.py index-saves          # 存档索引 + current 恢复点
& $py tools\archive.py sync-metrics         # 从 chapters + time_magic 自动重算派生统计（保留历史效率快照）
& $py tools\archive.py validate-data        # 源数据一致性（不检查页面）
& $py tools\build_archive.py                # 生成 70+ 页面、manifest、README 自动块
& $py tools\archive.py validate-site        # manifest 哈希、内链、锚点、首页非实时声明
& $py -m unittest discover -s tests -v      # 动态一致性 + 隔离 fixture
# 或统一：& $py tools\release.py  （默认不 push；发布加 --push）
```

- `validate-data` 检查数据之间的一致性（formal total = 事件数 = 各章 used = summary used；permanent losses 双向；timeline/event/actor/chapter 引用；trigger 事件必须属于该时间线且同章；存档 current 时间线 = `recovery_timeline_id`；usage 日志的 returned/applicable/adopted 集合关系与时间线/事件/存档引用；enemy scanned/inferred 分字段；manifest 不在数据阶段要求）。**不再检查 chapters==15、paused、party==11、enemies==16、formal==10、events==41 等当前快照常量；也不再强制 cleared 章节必须有旧式 report_html。**
- `validate-site` 检查生成物：manifest source hash 最新、counts 与实际一致、所有页面存在、本地链接/`.html#anchor` 有效、首页不链接 `reports/*.md`、首页含“非实时”和 `is_live=false`、当前状态标签。
- 新增/修改 `data/` 后必须先 build 再 validate-site；`validate-data` 可在 build 前跑。测试不依赖真实进度；fixture 在临时目录运行，绝不写正式 data/saves。
- 发布：只有确认数据/页面/测试通过才 `git add -A` → commit → `git push origin main`；验证 `git ls-remote origin refs/heads/main` 与在线页面。push 失败可重试；不要重置/覆盖旧存档。
- **不要每次章末重构网页**：只需追加数据、拖入真实截图、写日记 md，再运行上述流水线；页面自动更新。

## 8. 历史未知项（用户决定 2026-12-20）

- 历史问题且当时没有可靠记录：保留原文 + null/“未知”标签，**不再追溯、不强行补写**。不为填满历史数字额外翻旧档或推测。
- `null` 不等于 0；旧失败线/旧战报/旧存档不删。
- 新数据从第14章及后续自然游玩中采集；未记录字段显示未知。

## 9. 红线

- 不修改 ROM、不用金手指、不用自动通关脚本代替 AI 决策、不预知未来剧情/随机结果、不将未揭示内存信息给 AI。
- 不在用户叫停时按键；不覆盖有效存档；不删除旧存档/旧战报/失败时间线；不重写历史。
- 不以“升级”为名把未知补成0；不以回合数减少直接宣称能力提升；不把一次成功当普遍规律。
