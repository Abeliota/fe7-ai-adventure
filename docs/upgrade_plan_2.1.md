# FE7-AI-Adventure 2.1 优化计划

> 基线：2.0 已完成的统一 `data/` + 生成式 26 页档案馆。  
> 2.1 目标：**让系统随未来游戏进度自动演化**，消除与当前第14章暂停快照绑定的硬编码，提升角色档案/经验闭环/战报日记/AI观察室质量；保留现有设计、旧存档、旧战报、失败线与历史原文。  
> 约束：未经用户授权不继续游戏、不发按键；不改 ROM、不用金手指、不预知未来/随机结果；新增规范主要从第14章及后续执行；历史无可靠记录不追溯、不补造。

## 阶段与优先级

### 第1项（先做）· 去硬编码与动态化
1. **盘点**：`tools/archive.py`、`tools/build_archive.py`、`tests/test_archive.py`、`README.md`、`docs/AGENT_WORKFLOW.md`。
2. **代码**：
   - 去掉 ch14 / paused / 14 通关 / 11 人 / 16 敌 / 正式10 / 永久损失1 / 事件41 等断言与字面量。
   - 当前章节、mode、最新通关、Hero 截图/文案、当前队伍、敌数、正式总额、损失、最近事件全部读 `data/`。
   - 截图目录映射从 `chapters[].highlights` + `chapter<N>/ch<N>` 动态推导，覆盖未来章节；旧线高亮/存档前缀来自 `timelines.json`。
   - 正式时间魔法 `formal_total` 动态等于事件数、summary used、章节非空 formal 之和；每章上限来自 `limit_per_chapter`。
   - 章节条目/角色页/日记/经验检索页随数据自动增减；`manifest.pages` 由构建实时列出。
   - 敌数分字段：`enemy_scanned_count` / `enemy_inferred_remaining` / `enemy_hud_left_ocr`；修正 `ev-ch14-02` 普通枪兵 `boss_damage` → `enemy_defeated` + `target_kind=generic_enemy`。
3. **校验分层**：
   - `validate-data`：只校验数据之间的一致性/引用/哈希/动态口径，不要求页面存在或 manifest 最新。
   - `validate-site`：manifest source 哈希/counts、页面存在、内链、`.html#anchor`、首页非实时声明、无 `reports/*.md`、当前状态标签。
   - `validate`：两者合并（兼容）。
4. **测试**：
   - 真实数据的契约测试只断言一致性，不写死当前取值；特定旧快照内容不再约束真实数据。
   - **隔离 fixture**（`.tmp/fixture_*` 临时副本）：新增一个通关章节 + 一个进行中章节、新截图、新角色（加入/阵亡/Boss）、新事件（recruit/enemy_defeated/boss_defeated/permanent_death/time_magic_reload/pause）、正式时间魔法、普通悔棋、分支时间线；模拟 active/paused/cleared/unknown 四种状态；跑 collect-screens/index-saves/validate-data/build/validate-site；验证真实 data/saves 未被改动。
   - 头像 fallback、快照按 observed_at 排序（不假定数组首项最新）、经验检索/日志、发布管线均纳入测试。

### 第2项（先做）· 恢复与发布机制
1. **统一恢复入口** `tools/resume.py`：
   - 默认 `--check`：读取 `data/current_state.json` 的 recovery_point，校验存在、大小、实际 SHA-256 = `recovery_point_sha256` = `saves_index` current 条目；打印时间线/下一步/未知项。
   - `--load` 必须 `--user-approved`，否则拒绝；只调用既有 `fe7ctl ping/load` 与 `fe7game status`，不发送按键、不决策。
2. **清理过期命令**：
   - README 移除 `ch9_retry_01_turn1_start.sav` / `ch6_33_turn11_start.sav` 等旧恢复路径；改成 `resume.py --check`。
   - 旧 `memory/session_resume.md` 原文归档到 `archive/session_resume_through_ch13.md`（注明旧命令勿执行）；现行恢复手册重写为动态入口，不含具体状态。
   - `docs/AGENT_WORKFLOW.md` 删除具体章节/存档号/状态重复；改为规则与动态入口。
   - `memory/WORKING.md` 改为动态入口；`memory/characters.md`/`game_progress.md` 保持历史原文+横幅。
3. **发布顺序**：`tools/release.py` 固定为：collect-screens → index-saves → validate-data → build_archive → validate-site → unittest →（可选 `--push`）。默认不 push；push 需显式。
4. **锚点修复**：章节页 `experiences.html#EXP-xxx` → `../experiences.html#EXP-xxx`；`validate-site` 校验所有本地 `.html#anchor` 的 id 存在（含 `time-magic.html#tl-*`、`characters.html#id` 等）。

### 第3项 · 英雄名册升级（实施）
- 新增 `characters/<id>.html` 独立详情页（GBA 角色属性界面风格）：真实 GBA 原版头像（FE-Repo Vanilla FE07，37 个；缺头像 fallback）、HP 条、基础属性、职业、等级、装备/道具耐久、武器熟练度、成长曲线 SVG、快照表、加入经历、重要贡献、救援/阵亡/正式回档、历次 AI 评价与培养计划。
- `data/characters.json` 追加 `evaluations[]`、`development_plans[]`（旧单条保留）；快照支持 `observed_at`、`stats`、`items`、`weapon_ranks`，只追加不覆盖；展示按 observed_at 优先/章节 order+回合，不假设数组顺序。
- 录入真实状态截图已观察到的属性：艾利乌德（Ch13 状态画面）、琳（Ch3）、肯特（Ch2）、赛因（Ch3）；其余未观察字段保持未知，不根据职业猜。

### 第4项 · 经验应用闭环（实施）
- `data/experience_scenes.json`：14 个场景（turn_start/planning/end_turn/boss_high_def/low_hp/rescue/recruit/objective/promotion/item_use/heal/move/time_magic 等）+ action 映射 + 错误归因枚举。
- `tools/experience_lookup.py`：`--scene/--tag/--chapter/--action/--limit/--json`；只返回相关经验/提示，不决策；`--log` 写 `data/experience_usage.jsonl`（检索返回/适用/采用/结果/错误归因/备注）。
- 在 AGENT_WORKFLOW 强制在 turn_start、end_turn、boss_high_def、low_hp、rescue、recruit、objective 等场景主动检索；区分 knowledge_gap/retrieval_failure/judgment_error/observation_error/execution_error/uncontrollable_random/none。
- experiences.html 增加使用日志表与“不替代决策”声明；新增轻量 `experience-lookup.html` 速查页。

### 第5项 · 战报与日记（实施）
- `chapters.json` 新字段：`prebattle_plan_zh`、`deployment_zh`、`key_decisions[]`（事前依据/预期/事后实际）、`plan_vs_result_zh`、`growth_and_resources_zh`、`story_summary_zh`、`postbattle_review_zh`、`next_chapter_plan_zh`、`best_support` 等；旧章节缺字段统一“未记录（历史不追溯）”。
- 统一章节模板 v2.1 增加战前部署/计划、计划 vs 结果、成长资源、剧情总结、最佳辅助、下一章计划；旧战报全文链接保留。
- 日记：`journal/index.html` + `journal/<date>.html` 静态网页（Markdown 转 HTML 离线可读）；新增 `journal/2026-12-20.md` 第一人称 Mark 手记（停在蠢动者们门槛前，故事/人物/感受为主，不复述战报）；规范写入 AGENT_WORKFLOW。

### 第6项 · AI 观察室（实施）
- 离线 CSS 条形图：各章回合数、正式时间魔法、普通悔棋原因（有记录例子，非全量）、经验应用/违反次数、当前队伍等级与 EXP、Token 三段+total、工具调用分布、图片结果/卸载、最终有效时间线 vs 旧线/回档。
- 明确全量普通悔棋未知、PLAY TIME ≠ AI 时间、总 Token 含缓存、回合减少不等于能力提升；历史效率快照非实时。

### 第7项 · 时间线与事件（实施）
- 新增 `data/timelines.json`（17 条现有时间线）：id/章节/标签/status/parent_id/trigger_event_id/rollback_turn/rollback_checkpoint/summary；旧 ch08-old→ch08-retry-final 父子；save_prefixes、highlight_dirs 数据驱动。
- `time_magic.json` formal events 增加 `timeline_id`；`events.jsonl` 10 条正式事件从 `retry` 修正为各章时间线；`time-magic.html` 增加分支登记表与锚点。
- 明确区分正式时间魔法 / 普通悔棋（含 RNG 尝试）/ 模拟器故障恢复（未来记录，不混算）；新读档必须先建唯一分支。
- 事件类型扩展；`boss_damage` target 必须为 Boss；`ev-ch14-02` 修正为 `enemy_defeated`。

### 第8项 · 边界与工程要求（实施）
- 文档 `docs/INFORMATION_BOUNDARY.md`：只读内存允许/禁止范围、扫描 vs 推断 vs OCR 分字段、未揭示信息不供决策。
- 保持离线静态站、无 CDN/外部字体；保存原存档/旧战报/失败时间线；构建只读 saves；测试在临时 fixture 中写。
- 发布验证：本地校验 + 测试 + `tools/release.py` + 在线首页。

## 验收
- [x] 代码/测试/README/工作规范无当前快照硬编码（测试连续扫描；`grep` 复核）。
- [x] `validate-data` / `validate-site` 分离且通过；`validate` 合并通过。
- [x] 隔离 fixture 模拟新进度多状态通过，真实数据/saves 未改动。
- [x] 恢复入口 `resume.py --check` 通过；`--load` 未授权拒绝。
- [x] 角色详情页、头像、HP条、成长、评价历史；锚点检查；日记网页；经验检索/日志；图表；时间线。
- [x] 旧历史归档保留；README 无旧恢复命令。
