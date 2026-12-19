# 数据字典（schema 2.1.0）

所有路径相对仓库根。`data/` 是网站与统计的**单一事实源**；旧 `reports/`、`journal/`、`memory/*.md` 保留为历史叙述。2.1 起校验分离：`python tools/archive.py validate-data`（源数据）、`python tools/build_archive.py`、`python tools/archive.py validate-site`（生成物）；`validate` 为两者合并。完整流程见 [AGENT_WORKFLOW.md](AGENT_WORKFLOW.md)。

## 稳定 ID

- 章节：`prologue`, `ch01`…`ch14`（`order` 0…14）
- 角色：`eliwood`, `marcus`, `lowen`, `rebecca`, `bartre`, `hector`, `oswin`, `serra`, `guy`, `dorcas`, `matthew`, …（38个）
- 事件：`ev-*` / 正式时间魔法 `tm-*`（在 events.jsonl 中以 `ev-*`/`tm-*` 出现）
- 经验：`EXP-001`…`EXP-016`
- 审计：`AUD-001`…`AUD-015`
- 截图：`shot-<highlight_set>-NN`
- 存档：`save-<sha1(path)[:12]>`
- 章节：见 `data/chapters.json`；`status`: `cleared` / `in_progress`（无未知冒充）

## `data/current_state.json`

`schema_version`, `id`, `updated_at`(ISO+08:00), `observed_at`, `mode` (`paused`), `status_label`, `is_live` (**必须 false 或如实说明快照**), `chapter_id`, `chapter_title_zh`, `turn`, `phase`, `objective_zh`, `progress_zh`, `recovery_point`, `previous_stable_checkpoint`, `paused_by_user`, `live_note`, `party[]`（`character_id`,`name_zh`,`pos`,`hp`,`max_hp`,`level`,`exp`,`acted` bool/null）, `enemies_remaining`, `enemy_boss`, `enemy_positions`, `next_actions_zh`, `uncertainties`, `evidence`.

**恢复优先读它**；不是实时传感，是人工/只读观测后的确认快照。

## `data/chapters.json`

数组，每章：`id`,`order`,`story` (`琳篇`/`艾利乌德篇`),`kind`,`title_zh`,`title_en`,`status`,`objective_zh`,`turns`,`turns_source`,`play_time`(累计PLAY TIME字符串或null),`survivors`,`party_total`,`permanent_losses[]`,`formal_time_magic_used`（**null=未知/旧规则，0=已确认零次**）,`formal_time_magic_limit`,`formal_ledger_note`,`report_html`,`report_md`,`highlights`,`mvp`,`mvp_basis`,`best_decision`,`biggest_mistake`,`luckiest`,`next_chapter`,`notes`.

## `data/time_magic.json`

`rule_version` (`formal-v2`), `rule_zh`, `legacy_rule_note_zh`, `limit_per_chapter` 5, `formal_total` 10, `chapters_summary[]` (`chapter_id`,`used`,`limit`,`remaining`,`closed`), `formal_events[]` (`id`,`chapter_id`,`turn`,`phase`,`character_id`,`fate`=`reloaded`,`cause_zh`,`checkpoint`,`replan_zh`,`outcome_zh`,`counted_formal`,`evidence`,`source`,`confidence`,`note_zh`), `permanent_losses[]`, `ordinary_undo` (`exhaustive`: false, `count`: null, `categories[]`), `branches[]` (旧线/最终线 status).

## `data/characters.json`

`schema_version`,`updated_at`,`characters[]`: `id`,`name_zh`,`name_en`,`aliases`,`role` (`lord`/`playable`/`npc`/`boss`),`class_zh`,`class_en`,`first_met_chapter`,`join_chapter`,`stories[]`,`biography_zh`,`current_status`,`status_note_zh`,`ai_evaluation_zh`,`development_zh`,`snapshots[]`.
快照（追加，不覆盖）：`chapter_id`,`turn`,`label_zh`,`hp`,`max_hp`,`level`,`exp`,`pos`,`equipment`,`source`,`confidence`,`note_zh`。跨篇章状态（Serra）写入 `stories`+`status_note_zh`，不要混成单线死亡/复活。

## `data/events.jsonl`

每行一个语义事件：`id`,`chapter_id`,`turn`,`phase`,`timeline_id`,`type` (`boss_defeated`,`boss_counter_kill`,`time_magic_reload`,`permanent_death`,`recruit`,`level_up`,`rescue_drop`,`item_use`,`chapter_start`,`pause`,…),`title_zh`,`summary_zh`,`actor_ids`,`target`,`before`,`after`,`rationale_zh`,`evidence` (dict: report/save/screenshot),`source`,`confidence`,`verified`。
**原始操作**在本地 `logs/actions.jsonl`（不跟踪），两者不混。

## `data/experiences.json`

`schema_version`,`updated_at`,`categories` (game_mechanic/general_tactic/map_specific/operation/hypothesis/meta),`experiences[]`: `id`,`title_zh`,`title_en`,`category`,`statement_zh`,`trigger_zh`,`source_chapter_ids[]`,`evidence[]`,`exceptions_zh[]`,`confidence`,`verification`,`applications[]` (`chapter_id`,`description_zh`,`outcome`),`violations[]` (same),`tags[]`.

## `data/screenshots.json`

由 `tools/archive.py collect-screens` 从原 highlights 归一化（原文件不改）：`id`,`chapter_id`,`highlight_set`,`timeline_id`,`file`,`caption_zh`,`why_zh`,`turn`,`category`,`character_ids[]`,`reported_names[]`,`source`,`schema_source` (`items`/`images`)。

## `data/saves_index.json`

由 `tools/archive.py index-saves` 生成：`current_recovery`,`summary`（total/tracked/unique/duplicate_groups/duplicate_wasted_bytes/by_chapter/local_backups_untracked）,`duplicate_groups[]`,`entries[]`: `id`,`path`,`kind` (`state`/`gba_save`),`sha256`,`bytes`,`chapter_id`,`turn`,`timeline_id`,`purpose` (`current_recovery`/`preparation`/`chapter_clear_or_end`/`key_event`/`turn_start`/`checkpoint`),`status` (`current`/`historical`/`superseded`),`tracked`,`observed_mtime`.

## `data/metrics.json`

`game_progress`（cleared/in_progress/final_permanent_losses/formal_time_magic_total/ordinary_undo_count=null）、`chapters[]`、`ai_efficiency_snapshot`（已移除本机路径；`token_usage_provider_verbatim` 四字段、工具、图片块、note）。

## 其它

- `data/lore.json`：`places[]`,`terms[]`,`quotes[]`,`relationships[]`（仅已遇到/已确认）。
- `data/audit_findings.json`：`findings[]`（severity/evidence/impact/status/mitigation）。
- `data/manifest.json`：`schema_version`,`generated_at`,`current_state_updated_at`,`source_data`{filename:{sha256,bytes}},`counts`,`pages`,`notes_zh`。
- 生成页：根 `index.html/campaign.html/characters.html/chronicle.html/time-magic.html/experiences.html/lab.html/gallery.html/saves.html/lore.html`；`chapters/<id>.html`；`reports/index.html`；旧手工长卷 `archive/handcrafted_index_through_ch13.html`。

---

## 2.1 新增与变更（all live data；旧历史快照仍可 null/未知）

### 稳定 ID 补充

- 时间线：`<chapter>-final`（最终线）、`<chapter>-live`（进行中）、`<chapter>-old`（废弃旧线）、`<chapter>-retry-NN`（今后读档分支）；全部在 `data/timelines.json` 登记，事件/正式回档/截图/存档/经验通过 ID 关联。
- 体验使用记录：`use-YYYYMMDD-HHMMSS-NNN`，写入 `data/experience_usage.jsonl`。
- 章节 ID 支持任意扩展 `chNN` / 外传 id（只要 `chapters.json` 有记录、order 连续）；截图目录通过 `chapters[].highlights` 或 `chapter<N>`/`ch<N>` 自动映射，不再枚举固定目录。

### `data/current_state.json`（2.1 字段）

- `mode`: `paused` / `active` / `in_progress` / `cleared` / `unknown`；静态页面一律 `is_live=false`；`status_label` 显示具体状态（当前可以在游玩时是进行中，也可以已通关/暂停/未知）。**校验不要求 mode 始终 paused。**
- `party`：动态人数（不固定 11）；每个 `character_id` 必须存在；HP 0..max。
- `enemy_scanned_count`（内存活跃槽观察数；若 `enemy_positions` 存在则长度相等）、`enemy_inferred_remaining`（推断剩余，可为 null）、`enemy_hud_left_ocr`（HUD OCR 未核实读数，可为 null）、`enemy_count_note_zh`。旧兼容字段 `enemies_remaining` 若存在等于 inferred；三者不得混用。
- `recovery_point`、`recovery_point_sha256`（必须与文件实际 SHA-256 及 `saves_index` current 条目一致）、`recovery_timeline_id`（必须在 timelines.json 中）、`timeline_id`。
- `observed_at`/`updated_at`、`progress_zh`、`next_actions_zh`、`uncertainties`。

### `data/chapters.json`（2.1 新字段；旧章节缺失保持 null，不追溯）

- 计划/事前：`prebattle_plan_zh`（list）、`deployment_zh`（list）——战前记录。
- 战中：`key_decisions`（list of `{turn, decision_zh, rationale_zh(当时依据), expected_zh, outcome_zh(事后实际)}`）。
- 战后：`plan_vs_result_zh`、`growth_and_resources_zh`、`story_summary_zh`、`postbattle_review_zh`、`next_chapter_plan_zh`、`best_support`、`best_support_basis_zh`。
- 原有 `mvp/mvp_basis/best_decision/biggest_mistake/luckiest` 继续；`formal_time_magic_used` null 表示未知/未记录（不是0）；`status` 任意合法状态且 order 0..N-1 连续；最新章可为 cleared/in_progress/planned/unknown。

### `data/timelines.json`

```json
{"schema_version":"2.1.0","timelines":[{
  "id":"ch15-retry-01","chapter_id":"ch15","label_zh":"...","status":"active|final|abandoned|failed|superseded|historical",
  "parent_id":"ch15-old 或 null","trigger_event_id":"tm-...","rollback_turn":3,
  "rollback_checkpoint":"saves/states/...sav","summary_zh":"...","save_prefixes":["..."],"highlight_dirs":["..."],
  "source":"...","confidence":"..."
}]}
```

- 有 `parent_id` 的分支必须同时有 `trigger_event_id`、`rollback_turn`、`rollback_checkpoint`；若 checkpoint 以 `saves/` 开头必须存在。
- 旧线/最终线不能同名；父子不能成环；`events[].timeline_id`、`formal_events[].timeline_id` 必须存在。
- 历史 `ch08-old`（abandoned，save_prefixes `ch8_`，highlight_dirs `chapter8`）与 `ch08-retry-final`（final，parent `ch08-old`）用于保留旧失败线；存档前缀不再写死在代码里。

### `data/characters.json`（2.1 扩展）

- `snapshots[]` 追加字段：`observed_at`（ISO 时间，可空）、`stats`（`Str/Skill/Spd/Luck/Def/Res/Move/Con/Aid`）、`items`（`[{name_zh, uses, max_uses}]`）、`weapon_ranks`（如 `{"剑":"D"}`）、`observed_at_note`。**快照只追加不覆盖**；展示按 `observed_at` 优先、否则章节 order+回合，**不假设数组第一项最新**。
- `evaluations[]`（`{id, chapter_id|null, label_zh, summary_zh, basis_zh, author, kind}`）与 `development_plans[]`（`{id, chapter_id|null, status, plan_zh, note_zh}`）：历次 AI 评价/培养计划，只追加；旧单条 `ai_evaluation_zh`/`development_zh` 保留为历史汇总。旧角色用 `chapter_id:null` 标“历史汇总，不强行归章”。
- `current_status` 可为 active/standby/enemy/defeated/dead/...；未加入不等于阵亡；跨篇章状态见 `stories` + `status_note_zh`。

### `data/avatars.json` + `assets/portraits/`

- `avatars[]`: `character_id`, `file`, `source_name`, `source_url`, `download_url`, `bytes`。来源 FE-Repo Vanilla FE07；没有头像的角色在页面 fallback 文本，不冒充；`assets/portraits/SOURCE.md` 记录来源/版权/移除方式。

### `data/experience_scenes.json` + `data/experience_usage.jsonl`

- scenes: `{scene_id: {label_zh, description_zh, exp_ids[]}}`；`action_scenes`: action→scene[]；`error_categories`、`adopted_values`、`outcome_values`。
- usage 每行：`id,timestamp,chapter_id,turn,scene,action,query_tags,returned_ids,applicable_ids,adopted_ids,adopted,outcome,result_zh,error_category,error_note_zh,notes_zh,decision_maker,tool_role`；`tool_role` 固定 `retrieval_and_logging_only`（工具不决策）。
- 旧“应用/违反”仍在 `experiences[].applications/violations`；新的实际回合检索/适用/采用/结果在 usage 日志；两者互补。

### `data/events.jsonl`（2.1 约束）

- 事件类型集合扩展：`enemy_defeated`、`enemy_defeated_by_counter`、`promotion`、`item_get`、`visit_village`、`reward`、`note` 等；`boss_damage` 的 target 必须为已登记 Boss 角色（或包含 Boss 名），普通枪兵击破使用 `enemy_defeated` + `target_kind:"generic_enemy"`。
- 正式时间魔法事件与 `time_magic.formal_events` 同 ID；每条事件 `timeline_id` 必须登记在 timelines.json；actor 必须在 characters.json。

### 生成物校验（validate-site）

- `manifest.json` 的 `source_data` 哈希必须等于当前 data 文件；counts 必须等于实际；pages 包含全部预期页面（根页面/15章/38角色/journal/体验检索页等）。
- 所有本地 `href/src` 目标存在；`href` 中 `.html#anchor` 必须在目标页面有对应 `id`/`name`（修复 `chapters/*` → `../experiences.html#EXP-xxx`）；首页不得链接 `reports/*.md`，必须含“非实时”、`is_live=false`、当前 `status_label`。
- 新增角色/章节/日记/经验使用日志自动进入页面/计数；不需要改代码。


---

## 2.1.1 小范围修复补充（章节编号 / 可选旧战报 / 引用完整性 / 经验日志）

### 章节：三个独立概念
- `id`：稳定唯一字符串（`ch14`、`gaiden13x`…），用于 URL 文件名 `chapters/<id>.html`、外键引用。
- `number`：实际章节编号字符串：序章 `"0"`、主线 `"1"`…`"14"`；外传/特殊可用 `"7x"`、`"13x"`、`"16"` 等（允许字母后缀）。**必填、全表唯一**。
- `order`：连续整数 `0..N-1`，只用于排序与时间线排序；**不代表实际编号**，也不要求与 number/id 数值一致。
- 显示：`kind=="prologue"` 或 number `"0"` → “序章”；普通 → “第{number}章”；`kind=="side"|"gaiden"` 或 number 含字母 → “外传 · 第{number}章”。
- 截图目录：优先 `chapters[].highlights`；否则目录 `chapter<number>` / `ch<number>` 通过 number→id 映射（如 `chapter13x` → 编号 13x 的章节，`prologue`/`chapter0` → 序章）。
- 存档文件名：`ch<number>_...` 通过 number→id 映射（如 `ch13x_03_t3_start.sav` → 该外传章节、回合3）；`ch8r_...` 等字母 r 重试前缀回退到数字映射；未知/未登记外传号返回 `chapter_id=null`，不错误归入主线。
- 章节变更后需 `sync-metrics` + `index-saves` + `collect-screens` + `build_archive`。

### `report_html` 为可选
- 已通关章节的**正式战报**是自动生成的 `chapters/<id>.html` 统一章节档案；`report_html`/`report_md` 是可选旧式/额外叙事链接。填了就必须存在；未填时 cleared 仍合法，`reports/index.html` 显示“以统一章节档案为正式战报（无旧式 HTML）”。

### 时间线 / 存档 / 恢复点引用
- 有 `parent_id` 的分支：必须 `trigger_event_id`、`rollback_turn`、`rollback_checkpoint`；`trigger_event_id` 必须在 `events.jsonl` 中存在且其 `timeline_id` 等于该分支 id、`chapter_id` 同章；`rollback_checkpoint` 若以 saves/ 开头必须存在。
- 所有事件：`timeline_id` 必须存在且 `timeline.chapter_id == event.chapter_id`；`actor_ids` 必须在角色表；`boss_damage` target 必须是已登记 Boss；formal 事件同 ID 必须出现在 events。
- 存档：`saves_index.current_recovery == current_state.recovery_point`；current 条目唯一且 sha256 = current_state.recovery_point_sha256；current 条目 `timeline_id == current_state.recovery_timeline_id`；所有存档 timeline 若为特定时间线（非 main/in_game）必须存在且 chapter 与存档 chapter 一致。
- `current_state.recovery_timeline_id` 必须在 timelines 中且其 chapter_id == current_state.chapter_id。
- `tools/resume.py --check`：实际恢复文件 SHA-256 == current_state.recovery_point_sha256 == saves_index current 条目 SHA。

### `experience_usage.jsonl`（新增引用字段与逻辑）
- 字段：`id,timestamp,chapter_id,turn,scene,action,query_tags,returned_ids,applicable_ids,adopted_ids,adopted,outcome,result_zh,error_category,error_note_zh,notes_zh,decision_maker,tool_role,timeline_id,trigger_event_id,save_id,recovery_point`。
- 集合/状态逻辑：所有 ID 存在于 experiences；`applicable_ids ⊆ returned_ids`；`adopted_ids ⊆ applicable_ids`；`adopted` ∈ `adopted/partially_adopted/rejected/not_applicable/unknown`；`adopted`/`partially_adopted` 必须有 adopted_ids；`rejected`/`not_applicable`/`unknown` 不得有 adopted_ids；`not_applicable` 时 applicable_ids 为空；`outcome` ∈ `success/partial/failure/unknown/not_applicable`；`error_category` ∈ 场景文件枚举；`scene` 为单场景（log 时），`action` 若填写需在 action_scenes；`tool_role == retrieval_and_logging_only`。
- 引用：`timeline_id` 若填写必须存在且同章；`trigger_event_id` 若填写必须存在、同章，若指定 timeline 则必须属于该时间线；`save_id` 若填写必须存在且同章，若指定 timeline 且存档有特定时间线则必须一致；`recovery_point` 若填写必须存在、在 saves_index 中，若指定 save_id 则路径一致。记录当前章节时工具自动带当前时间线与当前恢复点；历史章节可省略这些可选引用。
- 校验在 `archive.py validate-data` 中执行；非法/被篡改的日志会报错。
