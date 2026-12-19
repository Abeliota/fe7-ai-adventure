# FE7-AI-Adventure 2.1 交付报告

> 日期：2026-12-20 · 基线：2.0（26页静态档案馆）→ 2.1（动态 71页；恢复/校验/角色/经验/日记/图表/时间线全面升级）  
> 对应计划：[upgrade_plan_2.1.md](upgrade_plan_2.1.md) · 数据字典：[data_schema.md](data_schema.md) · 长期规范：[AGENT_WORKFLOW.md](AGENT_WORKFLOW.md) · 信息边界：[INFORMATION_BOUNDARY.md](INFORMATION_BOUNDARY.md)
>
> **未继续游戏**：本轮没有向 mGBA 发送按键、没有加载存档、没有修改任何 `.sav`。当前游戏状态仍由 `data/current_state.json` 记录为第14章第1回合中途暂停；恢复入口 `tools/resume.py --check` 只读校验通过。本轮新增的 `journal/2026-12-20.md` 只是 Mark 的第一人称停手日记，不是游戏推进。

## 一、修改清单（按任务项）

### 1. 硬编码移除与动态化（P0，第1项）
- `tools/archive.py`
  - 删除固定 `DIR_TO_CHAPTER`；新增 `build_dir_chapter_map`：优先 `chapters[].highlights`，否则 `chapter<N>`/`ch<N>`/`prologue` 自动映射；新章节截图目录自动识别。
  - 截图类别推断不再枚举只属于旧章节的 Boss/章节名；Boss 名从 `characters.role == boss` 动态传入。
  - 存档时间线不再 `startswith("ch8_")` 硬编码；改由 `timelines.json` 的 `save_prefixes`/`highlight_dirs` 驱动；`ch13_71_post_seize` 等章节特定判断改为关键词。
  - `_guess_turn` 移除 `ch14_` 专属分支。
  - 全部当前快照断言（`ch14`、`paused`、15章、11人、16敌、formal=10、永久损失1、41事件、≥15章、≥900存档、legacy 固定页面）删除。
  - 正式时间魔法校验改为恒等式：`formal_total = counted formal events = Σ summary.used = Σ 非空 chapter.formal`；限额来自 `limit_per_chapter`；`permanent_losses` 与 chapters 双向一致；未知保持 null。
  - 敌方数量：`enemy_scanned_count` / `enemy_inferred_remaining` / `enemy_hud_left_ocr` 分别校验；扫描数 = `enemy_positions` 长度；推断 ≤ 扫描；旧 `enemies_remaining` 兼容镜像推断；不再要求 16。
  - 恢复点：校验实际 SHA-256 = `recovery_point_sha256` = `saves_index` current 条目 SHA；校验 `recovery_timeline_id` 存在；分支时间线要求 trigger/rollback，且 `rollback_checkpoint`（save 路径）存在。
  - 新增 `sync-metrics`：从 chapters + time_magic 自动重算 `game_progress` 与 `metrics.chapters`，保留历史 `ai_efficiency_snapshot`。
  - 校验分层：`validate-data`（源数据）与 `validate-site`（生成物）；`validate` 为合并。
  - `validate-site` 检查 manifest 源文件 SHA、counts、预期页面（含 38 角色页、15 章、journal 正文/索引、experience-lookup 等）、所有本地链接、`.html#anchor` 的锚点真实存在。
- `tools/build_archive.py`（重写为 2.1 动态生成器）
  - 顶部 FIELD LOG、Hero 段落/引语/主视觉、统计卡、最近通关卡、当前队伍标题/内容、最近事件、钉板截图、诚实声明、时间魔法累计/额度/永久损失、进行中提示、存档页当前章、README 自动块全部来自 data。
  - 不再固定第13章最新通关/第13章截图/第14章当前/11人/10次/41条/1损失；最新通关取 `CLEARED[-1]`，无通关也有 fallback；最新截图取最新通关的 highlights；Hero 引语取最新通关章匹配的 lore quote（无则回退）。
  - 页面数 26 → **71**，由数据动态决定（15章档案 + 38角色详情 + 5篇日记网页 + 根页面/索引）。
  - 所有章节页的经验链接修复为 `../experiences.html#EXP-xxx`；新增全局锚点检查并通过。
- `data/`
  - 新增 `timelines.json`（17 条现有时间线）；`time_magic.formal_events` 增加 `timeline_id`；`events.jsonl` 中 10 条正式事件从错误的 `retry` 改为各自章节时间线；`ch08-old`→`ch08-retry-final` 父子关系登记。
  - `ev-ch14-02` 类型由 `boss_damage` 修正为 `enemy_defeated`，`target_kind:"generic_enemy"`，摘要明确为拉乌斯普通枪兵；`boss_damage` 现在校验 target 必须是已登记 Boss。
  - `current_state.json`：增加 `enemy_scanned_count=16`、`enemy_inferred_remaining=16`、`enemy_hud_left_ocr=21`、`enemy_count_note_zh`、`recovery_point_sha256`、`recovery_timeline_id=ch14-live`；保留旧兼容 `enemies_remaining=16`。
  - 新增 `avatars.json`（37 位真实 GBA 原版头像）、`experience_scenes.json`、`experience_usage.jsonl`（当前为空；无游戏内实际使用记录，不编造）。
  - `characters.json`：追加 `evaluations[]`/`development_plans[]`（旧单条保留）；当前快照补 `observed_at`；录入真实状态截图里的已观察属性：艾利乌德 Ch13、琳 Ch3、肯特 Ch2、赛因 Ch3；其余未记录字段保持未知。
- `README.md`：2.1 结构、动态说明、旧表标注、旧版恢复命令移除、自动状态块动态更新。
- `tests/test_archive.py`：全部重写（旧 27 条当前快照断言移除）。

### 2. 恢复与发布机制（P0，第2项）
- 新增 `tools/resume.py`：
  - 默认/`--check` 只读：从 `current_state.json` 读恢复点 → 文件存在/大小 → 实际 SHA-256 对比 current_state + saves_index → 打印 mode/chapter/turn/timeline/next_actions/uncertainties。
  - `--load` 必须 `--user-approved`（否则 exit 3，不加载）；授权后只做既有 `fe7ctl ping → load → fe7game status`，不发送按键、不决策、不写档。
- 重写 `memory/session_resume.md` 为动态恢复手册；旧原文归档到 `archive/session_resume_through_ch13.md`（含旧 ch6/ch9 命令，明确“历史原文，勿执行”）；README 中旧立即恢复区块（ch9/ch6）已替换为 `resume.py --check`；`memory/WORKING.md` 改为动态入口。
- 重写 `docs/AGENT_WORKFLOW.md`：不再写死第14章/具体存档/队伍/敌数；规定源码数据校验、生成物校验、测试、发布顺序；历史未知不追溯；新章节/读档/经验/评价规范。
- 新增 `tools/release.py`：`collect-screens → index-saves → sync-metrics → validate-data → build → validate-site → unittest →（可选 --push）`；默认不 push；push 需显式。
- 修复 `chapters/*.html` → `experiences.html#EXP-xxx` 相对路径；新增 `.html#anchor` 校验；同时修复 `time-magic.html#tl-*`、`characters.html#id`、`characters/<id>.html` 等链接。

### 3. 英雄名册升级
- 新增 `characters/<id>.html` × 38，含：真实 GBA 头像（37 个真实原版头像，1 个 fallback）、HP 条、基础属性、职业、等级、装备/道具/耐久、武器熟练度、成长曲线（SVG：等级+HP%）、按 observed_at/章节回合排序的快照表、加入经历、重要贡献事件、救援记录、阵亡/正式回档记录、AI 评价历史、培养计划历史。
- 头像来源：FE-Repo · Vanilla FE07；`assets/portraits/SOURCE.md` 记录来源/版权/移除 fallback；`helman` 无原版头像 → 文字占位，不借用其他角色。
- 新增真实属性来自 `screenshots/observations/` 的真实状态画面（`ch13_status_R.png`、`ch3_06_lyn_status.png`、`ch2_05_kent_status_after_levelup.png`、`ch3_10_sain_status.png`）；没有观察到的字段保持“未知”，不按职业推测。
- 评价/培养计划只追加：`evaluations[]` / `development_plans[]`；旧 `ai_evaluation_zh`/`development_zh` 作为历史汇总保留。

### 4. 经验应用闭环
- `data/experience_scenes.json`：14 个场景 + `action_scenes` + 错误归因/采用/结果枚举。
- `tools/experience_lookup.py`：`--scene`、`--tag`、`--chapter`、`--action`、`--limit`、`--json`、`--list-scenes`；按场景+标签+章节+行动评分返回简洁相关经验；输出明确“只检索、不替 AI 做决定”。
- `--log`：写 `data/experience_usage.jsonl`，字段含 `returned_ids`、`applicable_ids`、`adopted_ids`、`adopted`（adopted/partially_adopted/rejected/not_applicable/unknown）、`outcome`、`result_zh`、`error_category`、`error_note_zh`、`turn`、`decision_maker=AI Mark`、`tool_role=retrieval_and_logging_only`；校验枚举/ID；支持 `--adopted EXP-005` 简写或 `--adopted adopted --adopted-ids EXP-005`。
- `experiences.html` 增加使用日志表（记录号/场景/检索返回/适用/采用/结果/错误归因/章节）；新增 `experience-lookup.html` 速查页。
- 错误归因：`knowledge_gap` / `retrieval_failure` / `judgment_error` / `observation_error` / `execution_error` / `uncontrollable_random` / `none`。

### 5. 战报与日记
- 章节模板 v2.1 增加：战前计划、战前部署、计划 vs 实际结果、战中关键决策（事前依据/预期/事后实际）、成长与资源记录、剧情总结、最佳辅助、下一章计划；旧章节缺失字段显示“未记录（历史不追溯）”；旧战报全文链接保留。
- 日记：生成 `journal/index.html` + `journal/2026-12-16..20.html`（原 4 篇 + 新 1 篇），离线可读；Markdown 原文件保留；把 Markdown 转 HTML（标题、列表、引用、粗体、链接、代码块）。`journal/2026-12-20.md` 为 Mark 第一人称停手日记。
- 日记规范：故事/人物感受为主，不复述战报；客观过程/数字放章节档案；新作全中文译名。

### 6. AI 观察室
- 离线 CSS 条形图：各章回合数、正式时间魔法、普通悔棋原因（有记录例子，非全量）、经验应用/违反、当前队伍等级/EXP、Token 四值、工具调用分布、图片结果/卸载、最终时间线 vs 旧线/回档。
- 原有每章指标表、AI 效率快照与口径声明保留；强调不能以回合减少单独判断能力提升；普通悔棋全量未知不画成 0。

### 7. 时间线与事件
- 17 条已有时间线登记；字段：`id`, `chapter_id`, `label_zh`, `status`, `parent_id`, `trigger_event_id`, `rollback_turn`, `rollback_checkpoint`, `save_prefixes`, `highlight_dirs`, `summary_zh`, `source`, `confidence`。
- 校验：ID 唯一、父线存在/无环；有父线的分支必须带触发事件、回溯回合、回溯检查点；checkpoint（save 路径）存在；所有事件/正式时间魔法引用已登记时间线。
- 新增 `timeline_id` 关联到正式时间魔法；`time-magic.html` 增加分支登记表（锚点 `#tl-*`）与旧/新线说明。
- 事件类型扩展并约束：`enemy_defeated`、`enemy_defeated_by_counter` 等；`boss_damage` target 必须为 Boss；普通枪兵不再归为 Boss 伤害。
- 普通悔棋/正式/模拟器故障/RNG 尝试在规则、账本、工作规范和 UI 中明确区分；故障恢复暂未有实际记录，不编造。

### 8. 记录边界与工程
- 新增 `docs/INFORMATION_BOUNDARY.md`：允许/禁止信息、只读扫描观察层与决策层区分、敌人计数分字段、未揭示信息不供决策、头像/截图真实性。
- 保持离线静态站（无 CDN/外部字体/服务器）；不改 ROM/不用金手指；构建与测试不写 saves；旧手写长卷/旧失败线/旧存档保留。
- 新日记/角色页/经验页/体验使用日志全部纳入链接、锚点、manifest 与页面生成。

## 二、新增/修改的主要文件

新增：
- `data/timelines.json`, `data/avatars.json`, `data/experience_scenes.json`, `data/experience_usage.jsonl`
- `tools/resume.py`, `tools/experience_lookup.py`, `tools/release.py`
- `assets/portraits/`（37 PNG + `SOURCE.md`）
- `characters/`（38 详情页）
- `journal/index.html`, `journal/2026-12-16..20.html`, `journal/2026-12-20.md`
- `experience-lookup.html`
- `archive/session_resume_through_ch13.md`（旧恢复手册归档）
- `docs/INFORMATION_BOUNDARY.md`, `docs/upgrade_plan_2.1.md`, `docs/upgrade_report_2.1.md`

修改：
- `tools/archive.py`（动态校验 + sync-metrics + 截图/存档映射）
- `tools/build_archive.py`（2.1 动态生成器 + 角色/日记/图表/检索/文档链接）
- `tests/test_archive.py`（20 条：真实数据一致性 + 隔离 fixture；2.1.1 后为 21 条）
- `README.md`、`docs/AGENT_WORKFLOW.md`、`docs/data_schema.md`、`memory/session_resume.md`、`memory/WORKING.md`、`.gitignore`
- `data/characters.json`、`current_state.json`、`events.jsonl`、`time_magic.json`、`metrics.json`、`manifest.json`、`screenshots.json`、`saves_index.json`
- `assets/archive.css`（2.1 样式）、根页面与 15 章档案等生成物
- `journal/2026-12-20.md`（新增 Mark 日记）

（`saves/`、`roms/`、旧战报 md/html、旧 failure 线未修改；`saves/gba/FE7.sav` 与先前游戏检查点保持原样。）

## 三、验证结果（实际执行）

```text
tools/archive.py sync-metrics → chapters_cleared=14, in_progress=1, losses=1, formal=10, ordinary=null
tools/release.py              → 6/6 全部通过；Pipeline passed（未 push）
tools/archive.py validate-data → checks 7413, errors [], warnings [], PASSED
tools/archive.py validate-site → checks 3188, pages_expected 33, pages_in_manifest 71, errors [], PASSED
python -m unittest discover -s tests → Ran 20 tests ... OK（2.1.1 后：21 tests OK；详见 [patch_2.1.1.md](patch_2.1.1.md)）
```

### 动态测试（隔离 fixture，不写正式 data/saves）
在 `.tmp/fixture_<uuid>/` 临时副本中模拟并验证：
- 新增通关章节 `ch15`（原名 `测试·新章`），回合5、存活2/3、PLAY TIME、正式时间魔法1/5、MVP/最佳辅助/最大失误/幸运；含事前计划/部署/关键决策/计划 vs 结果/成长资源/剧情/复盘/下一章计划。
- 新增进行中章节 `ch16`（`测试·续章`），当前状态切换 `active / paused / cleared / unknown` 四种模式，四种均 build + validate-data + validate-site 通过；首页显示对应 `status_label`，始终 `非实时` + `is_live=false`。
- 新增角色 3 名：`fixture_ally`（加入、活跃、两段快照按 observed_at 排序——**数组里旧快照在前、新快照在后，页面仍正确把新快照列为最新**；含属性/装备/道具耐久/熟练度/评价/培养计划）、`fixture_lost`（永久阵亡）、`fixture_boss`（Boss）。
- 新增事件：recruit、enemy_defeated（普通枪兵，非 boss_damage）、boss_defeated、permanent_death、time_magic_reload、pause；新增正式时间魔法 `tm-fixture-01`；新增分支时间线 `ch15-old → ch15-final`（parent/trigger/rollback 校验）；普通悔棋 category + count=1。
- 新截图目录 `chapter15` 自动进入画廊与最新通关 Hero 图；新日记/角色/章节页自动生成。
- 新数据下：`formal_total` 由 10→11、永久损失 1→2、章节 15→17、角色 38→41、事件 41→47；构建/校验全通过，说明无当前快照硬编码。
- 构建前后 fixture 存档 SHA-256 与 mtime 不变；真实 `data/current_state.json`、`chapters.json`、`manifest.json`、`saves_index.json` 哈希不变。
- `resume.py --check` 在 fixture 中 PASS；`resume.py --load` 无 `--user-approved` 拒绝（exit 3）。
- `experience_lookup.py` 返回 `EXP-002`（boss_high_def+高防）；普通查询不改 usage 日志；`--log` 写入并回显于重建后的 `experiences.html`；错误枚举非法时拒绝；`tool_role=retrieval_and_logging_only`。

## 四、已知局限（如实说明）

1. **完整交互式战场地图回放仍未做**：当前为“语义事件 + 真实截图 + 快照/时间线”的时间轴；没有逐回合单位世界坐标/地形采集，不能用伪造坐标做地图回放。
2. **角色属性覆盖有限**：只有艾利乌德（Ch13）、琳（Ch3）、肯特（Ch2）、赛因（Ch3）有从真实状态画面读到的完整属性；其余角色属性、装备耐久、武器熟练度多数字段仍为未知（页面明确显示未知）。从第14章及后续须在战前/战后通过正常界面采集并追加快照；不追溯补造旧数据。
3. **头像**：37/38 位有真实 GBA 原版头像；`helman` 在 FE-Repo Vanilla FE07 中未找到匹配原版头像，使用文字占位；头像为外部粉丝仓库整理的原版素材（版权归 Nintendo/Intelligent Systems，仅非商业档案使用，`SOURCE.md` 说明可移除并自动 fallback）。若要求完全只用本机素材，可后续替换。
4. **新经验使用日志为空是真实状态**：`data/experience_usage.jsonl` 当前没有记录——本轮没有继续游戏，也不编造游戏内检索/采用记录。fixture 测试中的 usage 只存在临时目录，不会进入正式数据。工具/页面/流程已就绪，下一次实际游玩开始记录。
5. **旧历史未知不追溯**：序章–第7章正式时间魔法、普通悔棋全量、第13章 T8/T13 标签、第14章 HUD OCR 21 vs 扫描等继续保留 null/未核实；不补造。
6. **历史时间线父线有限**：`ch08-old → ch08-retry-final` 有完整父子/触发/回溯；Ch9/10/12/13 的旧父线未单独结构化，`parent_id` 为 null 并注明“不补造”；新读档按规范必须先登记分支。
7. **AI 效率数据仍是历史快照**：没有更新 `efficiency_latest.json`，也不把 2.1 升级工作计入游戏 AI 效率；观察室的 AI 时间/Token/工具图来自旧快照，非实时。
8. **头像/角色页与旧 `memory/characters.md`**：旧文保留为历史原文，不会自动同步；当前角色状态以 `data/characters.json` 与角色页为准。
9. **测试临时目录**：隔离 fixture 使用 `.tmp/fixture_*` 后删除；由于 Windows 沙箱对 `tempfile.mkdtemp` 根目录的权限限制，测试在 `.tmp/` 手工 mkdir（已加入 `.gitignore`）。另有一个空的历史临时目录 `_archive_fixture_waulseg0/` 因沙箱 ACL 无法删除（未跟踪、已加入 ignore，不影响数据/发布）；不修改其内容。
10. **在线发布**：本轮改动需 commit/push 后由 GitHub Pages 自动重建；提交后需在线确认新首页/角色页/日记页。

## 五、后续游玩记录规范（摘要）

- **恢复**：只走 `tools/resume.py --check`；用户明确允许后才 `--load --user-approved`。不要执行归档手册中的旧 ch6/ch9 命令。
- **每次重要行动前**：按场景运行 `tools/experience_lookup.py`（`turn_start`/`end_turn`/`boss_high_def`/`low_hp`/`rescue`/`recruit`/`objective`…）；AI 自己决定是否适用/采用；行动后用 `--log` 记录 returned/applicable/adopted/outcome/error_category。
- **每次读档**：先在 `timelines.json` 建唯一分支（parent/trigger/rollback_turn/checkpoint/status），写 formal/ordinary/failure_recovery 分类，更新 `current_state` 与 `saves_index`；不靠文件名推断。
- **每章**：战前记录计划/部署和角色属性快照；战中记录事前关键决策；战后填结果、MVP/最佳辅助/最大失误/幸运、计划 vs 结果、成长资源、剧情总结、复盘、下一章计划；追加角色评价/培养计划；写 Mark 第一人称日记 md；通过正常界面采集属性/装备并追加（不覆盖）。
- **发布**：`python tools/release.py`（默认不 push；发布加 `--push`）→ 在线确认首页/角色页/日记页；不手改生成 HTML。
- **红线**：不改 ROM、不用金手指、不预知未来/随机、不把未揭示内存信息用于决策；旧存档/旧战报/失败线不删；历史无记录保持未知；用户未允许不按键/不加载。
