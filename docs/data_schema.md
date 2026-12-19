# 数据字典（schema 2.0.0）

所有路径相对仓库根。`data/` 是网站与统计的**单一事实源**；旧 `reports/`、`journal/`、`memory/*.md` 保留为历史叙述。生成/校验：`python tools/archive.py validate`、`python tools/build_archive.py`。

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
