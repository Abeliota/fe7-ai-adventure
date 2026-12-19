# FE7-AI-Adventure 2.1.1 小范围检查与修复

> 日期：2026-12-20 · 范围：不强推新功能，保留现有网站风格/架构；修复经验日志、章节编号/外传、旧战报可选、引用完整性与记录轻量化。  
> **未继续游戏**：没有加载存档、没有发送按键、没有推进游戏；真实 `data/experience_usage.jsonl` 仍为空（fixture 的日志只在临时目录，不写入正式记录）。

## 1. `experience_lookup.py`：`--adopted` 枚举 / 经验 ID 逻辑 / 引用关联

### 已修复
- `--adopted` 支持五种状态：`adopted`、`partially_adopted`、`rejected`、`not_applicable`、`unknown`。
- `--adopted-ids` 明确列出实际采用的经验 ID；`--adopted` 未指定但有 `--adopted-ids` 时自动推导为 `adopted`；无采用字段默认 `unknown`；兼容旧简写 `--adopted EXP-005`（等价 `--adopted adopted --adopted-ids EXP-005`）。
- 集合/状态校验（工具与 `validate-data` 双重）：
  - 所有 `returned/applicable/adopted` ID 必须存在于 `experiences.json`；同一列表无重复。
  - `applicable_ids ⊆ returned_ids`。
  - `adopted_ids ⊆ applicable_ids`。
  - `adopted` / `partially_adopted` 必须有 adopted IDs；`rejected` / `not_applicable` / `unknown` 不得带 adopted IDs。
  - `not_applicable` 时 `applicable_ids` 必须为空。
  - `scene` 必须是单个有效场景（检索可逗号多场景，日志一个主场景）；`action` 若填必须在 `action_scenes`；`outcome`/`error_category` 枚举校验。
- 轻量引用：`--timeline`、`--event`、`--save-id`、`--recovery-point` 可选；记录当前章节时自动取当前 `recovery_timeline_id` 与当前恢复点（无需每次手写）。若填写则校验存在、同章节、事件/时间线/存档一致。
- 保留原有 `returned_ids/applicable_ids/adopted_ids/adopted/outcome/error_category/result_zh` 等字段；新增 `timeline_id/trigger_event_id/save_id/recovery_point`。
- `experiences.html` 使用日志表新增“引用（时间线 / 事件 / 存档）”列。

### 测试
fixture 中实际覆盖：
- 五种 adopted 状态各记录一次；`--adopted-ids` 单独使用自动 adopted；旧简写 `--adopted EXP-005`；默认 unknown；不传 `--returned` 时使用本次检索结果。
- 负向：非法状态、非法 ID、`applicable` 不在 `returned`、`adopted-ids` 不在 `applicable`、采用类缺 IDs、rejected/unknown 带 IDs、not_applicable 带 applicable、未知 timeline/event/save、跨章节 event、缺失 recovery-point、非法 outcome/error-category；失败均不追加日志。
- 直接篡改 `experience_usage.jsonl` 后 `validate-data` 必须报错（applicable 子集、未知 timeline）；恢复后通过。
- 重建 `experiences.html` 后日志、采用经验、自动关联时间线均显示。

## 2. `report_html`：统一章节档案 = 正式战报（不强制旧式 HTML）

- 原先 `validate-data` 强制 cleared 章节必须 `report_html`；与 AGENT_WORKFLOW“可设为 null”不一致；已统一为：
  - **正式战报 = 自动生成的 `chapters/<id>.html` 统一章节档案**。
  - `report_html` / `report_md` 仅可选旧式或额外叙事链接；填了必须存在；cleared 不再强制。
- `build_archive.py`：
  - 章节页无 `report_html` 时显示绿色“正式战报：本页统一章节档案……”说明，不显示旧式链接。
  - 旧战报链接文案改为“旧版完整战报（HTML）”；战役卡改为“旧版战报”。
  - `reports/index.html`：已通关但无旧式 HTML → “以统一章节档案为正式战报（无旧式 HTML）”；不再误标“尚未通关”；高亮元数据仅在存在时链接。
- `docs/AGENT_WORKFLOW.md` 同步新规则；`validate-data` 仍校验“若填则存在且非空”。
- fixture 的清关章节 `report_html=null`，验证 `validate-data`、`build_archive`、`validate-site` 通过，且 reports/index 显示统一档案为正式战报。

## 3. 章节：实际编号 / 稳定 ID / 排列顺序分离（含外传、特殊编号）

- `chapters.json` 新增 `number`（实际编号）：
  - 现有：序章 `"0"`，ch01..ch14 为 `"1"`..`"14"`。
  - `id`：稳定唯一（`ch14`、可 `gaiden13x` 等）。
  - `order`：连续整数 0..N-1，仅排序；与 number/id 独立。
- 展示：`chapter_display()` 使用 number/kind：序章→“序章”；普通→“第{n}章”；side/gaiden 或带字母编号→“外传 · 第{n}章”。所有页面（Hero、卷宗、档案、编年史、观察室、画廊、reports/index）不再用 `order` 当编号显示。
- 截图目录映射：`chapters[].highlights` 优先；否则按 `chapter<number>` / `ch<number>` 经 number→id 映射（`chapter15x`、`chapter13x`、`prologue`/`chapter0` 等）。
- 存档文件名映射：`ch<number>_...` 经 number→id 映射（如 `ch15x_03_t3_start.sav` → 外传章节、回合3）；`ch8r_...` 等历史重试前缀回退到数字映射；未登记的外传号（`...x`）返回 `chapter_id=null`，不错误归到主线。
- 隔离 fixture 实际模拟：
  - 外传章节：`id=gaiden<n>x`，`number="<n>x"`，`order=n`，`kind=side`，`report_html=null`，**不写 `highlights` 字段**；截图目录自动建 `screenshots/highlights/chapter<n>x/`（启发式映射）；
  - 下一主线进行中：`id=ch<n+1>`，`number="<n+1>"`，`order=n+1`；
  - 存档 `ch<n>x_03_t3_start.sav` 映射到外传章节、回合3；`ch<n+1>_02_t2_start.sav` 映射到主线章节、回合2且为 current；
  - 断言 `id != number`、`order` 与 `number` 独立、页面显示“外传 · 第<n>x章”。
- 说明：实际编号带字母/外传的章节可追加到 `chapters.json`；`order` 按实际叙事顺序手动排（不强制等于 number）。`sync-metrics` 与 `index-saves` 会随新章节自动重算/映射。

## 4. 引用完整性（经验日志 / 时间线 / 事件 / 存档 / 恢复点）

`archive.py validate-data` 新增：
- 时间线：
  - `trigger_event_id` 必须在 `events.jsonl` 存在；
  - 该事件的 `timeline_id` 必须等于该分支时间线 id；
  - 该事件 `chapter_id` 必须与时间线章一致；
  - `rollback_checkpoint`（saves 路径）存在；
  - 父线存在、无环。
- 事件：
  - `timeline_id` 必须已登记，且 `timeline.chapter_id == event.chapter_id`。
- 存档：
  - 所有存档 `timeline_id` 必须在 `{main, in_game}` 或已登记时间线；若为特定时间线，chapter 必须一致；
  - current 条目唯一，path/sha256 匹配 current_state；**current 条目 timeline_id == current_state.recovery_timeline_id**（`index-saves` 对当前恢复点自动写入该时间线）；
  - current_state.recovery_timeline_id 的 chapter == current_state.chapter_id。
- 恢复点：文件存在、实际 SHA-256 == current_state.recovery_point_sha256 == saves_index current 条目 SHA；`resume.py --check` 同样校验。
- usage：见 §1；引用的 timeline/event/save/recovery 全部校验存在与章节/时间线一致性。
- 负向 fixture 验证：
  1. 分支 trigger 事件指向别的时间线 → 报 “trigger event …”；
  2. 事件 timeline 与 chapter 不一致 → 报 “timeline/chapter mismatch”；
  3. current 存档 timeline 改 main → 报 “current save timeline_id …”；
  4. recovery hash 改错 → validate-data 失败、`resume --check` FAIL；
  5. usage 子集/时间线篡改 → validate-data 失败；
  - 每次恢复后重新 validate 通过。

## 5. 经验记录轻量化

- 工具只在 `--log` 时写日志；检索/看预测/普通移动不产生记录。
- 只为**重要决策**记一行：回合开始/结束、高防 Boss、残血/救援、招募、任务/外传节点、读档/时间魔法、发生错误或新教训；**不为每次普通光标移动/菜单翻页写人工分析**。
- 记录当前章节时自动带当前 timeline/save；`--returned` 默认本次检索结果；`--applicable`/`--adopted-ids` 按需；旧简写保留。
- `AGENT_WORKFLOW.md` 已写入轻量原则；usage 为空不虚构。

## 修改文件

- 代码：`tools/experience_lookup.py`、`tools/archive.py`、`tools/build_archive.py`
- 数据：`data/chapters.json`（新增 `number`）、`data/metrics.json`（sync）、`data/saves_index.json`（current 时间线/编号映射）、`data/manifest.json`；`data/experience_usage.jsonl` 保持空（未游戏）
- 测试：`tests/test_archive.py`（20 → **21** 条；扩展经验日志覆盖、外传/编号 fixture、引用负向测试）
- 文档：`README.md`、`docs/AGENT_WORKFLOW.md`、`docs/data_schema.md`、`docs/upgrade_report_2.1.md`、本文件
- 生成物：根页面/章节页面/reports/index 等重新生成（旧网站风格与离线架构不变）

## 验证结果

```text
tools/release.py                 → 6/6 通过；Pipeline passed（未 push）
tools/archive.py validate-data   → checks 8686, errors [], PASSED
tools/archive.py validate-site   → checks 3188, pages_manifest 71, errors [], PASSED
python -m unittest discover -s tests → Ran 21 tests ... OK
```

## 已知局限（不变）

- 完整交互式战场地图回放未做；角色完整属性仅 4 位（其余未知，待真实游玩补采）。
- 37/38 头像来自 FE-Repo Vanilla FE07（`helman` fallback）；素材版权说明见 `assets/portraits/SOURCE.md`。
- 真实 `experience_usage.jsonl` 为空；本轮没有继续游戏，不编造实际检索/采用记录。
- 历史未知不追溯（序章–7章正式账本、普通悔棋全量、第13章标签、HUD OCR 等保持 null/未知）。
- 历史 Ch9/10/12/13 旧父线未结构化（parent null + 说明）；Ch8 old→final 完整。
- AI 效率数据仍是历史快照；不把 2.1.1 维护工作计入游戏效率。
- 外传/特殊章节仅以隔离 fixture 验证；真实游玩出现新外传时按其**实际编号**填 `number`、按叙事位置填 `order`，不要用 order 当编号。
