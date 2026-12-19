# FE7-AI-Adventure · 长期工作规范

> 目标：让“AI 会打赢”变成“AI 能复盘、会检索经验、错误可追踪、档案可长期维护”。本规范在每次恢复/每章结束/每轮重要决策后执行。

## 0. 当前恢复点（2026-12-20 00:36 停手）

- 状态：**第14章《蠢动者们》第1回合中途 · 暂停**（用户叫停；未继续）。
- 恢复点：`saves/states/ch14_08_t1_mid_stopped.sav`（优先加载）。
- 上一稳定回合起点：`saves/states/ch14_07_turn1_start.sav`。
- 本章已做：马库斯在(14,2)击破(14,1)拉乌斯铁枪兵（EXP86→90）；蕾贝卡到(16,2)并待机；其余多为未行动；**多尔克斯(23,5)行动状态未知**（停手时处于选择状态）。
- 当前已扫描敌人16；Boss 艾利库在(3,7) HP28。敌总数口径未定（HUD OCR读21 vs 扫描16），不把21当事实。
- 最近通关：第13章《寻求真实》Turn50 Seize(2,10)，PLAY TIME 46:14.22，11/11存活；存档 `saves/gba/FE7_ch13_clear.sav`。
- **不要**从 `ch14_07_turn1_start.sav` 重新开始本回合；**不要**在用户未说继续时发送按键或写游戏内存档。

## 1. 每次恢复会话：先读什么（Working Memory First）

1. `data/current_state.json`（唯一当前状态；看 `updated_at`、`mode`、`recovery_point`、party、acted、uncertainties）。
2. `data/manifest.json`（版本、数据计数、最近生成）。
3. 只读 `data/chapters.json` 当前章 + `data/time_magic.json` 当前章额度。
4. 按当前情境检索 `data/experiences.json`（例如 Boss 高防→EXP-002；结束回合→EXP-005；Rescue→EXP-004/015；菜单→EXP-014）。
5. 再按需看 `data/events.jsonl` 最近事件、`data/characters.json` 当前队伍快照；**不要**一上来读 69KB runtime_state/54KB game_progress；它们只是历史原文。
6. `memory/session_resume.md`、`characters.md`、`game_progress.md` 顶部有历史提示；以 `data/` 与生成页面为准。

## 2. 每次重要决策/回合（闭环）

### 战前/回合开始
- 确认章节目标、回合、实际可行动单位、未确认状态；
- 查经验：高防Boss/低命中/残血/时限/增援/地形/Rescue；
- 读取当前真实内存/存档观测（只读）；不凭上一轮对话假设光标/菜单。

### 行动前
- 必须看战斗预测（HP/Mt/Hit/Crit/攻击次数/反击）；先确认目标是否能被伤害；
- 算清结束回合时敌方攻击范围与总伤害；残血先喝药/退/rescue；
- 菜单操作以 fresh 截图/status 为准（OCR 可能漏读 Seize）；一次动作后确认是否还需 Wait；
- 不把 0 伤害、低命中赌局、高等级抢经验当默认选项。

### 行动后
- 核对 HP/EXP/位置/敌人数量是否与预测/预期一致；Miss、Miss后回档、菜单误触、用户中断都记录；
- **读档必须新建事件/时间线分支**：旧事件不覆盖；`data/events.jsonl` 追加新 id；失败线保留。
- 只有“发现已阵亡→回档”计正式时间魔法；其他类型写到 `data/time_magic.json` 的 `ordinary_undo`；每章5次正式上限。

## 3. 每章结束工作流（必须按顺序；不能先开下一章）

1. 确认通关状态（截图/存档界面/PLAY TIME/回合/目标）；保存有效游戏内存档与备份；**不覆盖**当前未完成章；保留旧失败线。
2. 保存模拟器检查点（如 `chXX_...`）并记录 SHA-256/恢复点。
3. 更新 `data/chapters.json`：结果、回合、PLAY TIME、存活/永久损失、正式时间魔法、MVP/最佳决策/最大失误/最幸运动机、旧口径注记。
4. 更新 `data/current_state.json`（如果章节结束/暂停/下一章准备）；保持 `is_live=false` 并写 `updated_at`。
5. 追加 `data/events.jsonl`：本章关键事件（加入/升级/救援/Boss/回档/永久阵亡等）；不要删除旧事件。
6. 更新 `data/time_magic.json`：正式回档与永久损失/普通悔棋；更新 `chapters_summary` 剩余额度。
7. 更新 `data/characters.json`：新增角色、当前状态、**追加快照**（不得覆盖历史快照）；按篇章记录状态。
8. 若发现新机制/地图经验：写入 `data/experiences.json`（有来源、可信度、例外）；若旧经验被违反，追加 `violations`；若被成功应用，追加 `applications`。
9. 更新 `data/lore.json`（仅已发生内容）与截图高亮：把真实截图放入 `screenshots/highlights/...` 并更新/新增 highlights.json；运行 `python tools/archive.py collect-screens`。
10. 更新/补充结构化文档：`data/metrics.json`（如新增效率快照）、`docs/audit_report.md`/`docs/upgrade_report.md` 只记新发现；不重写历史原文。
11. 运行：
    ```
    python tools/archive.py collect-screens
    python tools/archive.py index-saves
    python tools/archive.py validate
    python tools/build_archive.py
    python -m unittest discover -s tests
    ```
    确保 `validate` PASSED、测试全部 OK；确认构建前后 `saves/gba/FE7.sav` 与当前恢复点的哈希/mtime 未变。
12. 用中文写本章**新**战报/复盘（人名/地名/章节名/装备名中文；参考 `memory/translation_glossary.md`）；旧战报保留原文，不删除。更新日记 `journal/YYYY-MM-DD.md`（中文译名）。
13. `README.md` 自动状态块由 build 更新；确认其他手工文字不再声称旧“当前状态”。若新增/改页面导航，全站链接通过 validate。
14. `git add -A`、commit（说明章节/结果/存档/校验），push；若网络超时按既有重试策略；**最终确认 `git ls-remote origin refs/heads/main` 与本地 HEAD 一致**。
15. 打开在线地址确认新首页/章节档案显示；确认未继续下一章，除非用户已明确允许。

> 第13章报告/归档已按此流程完成；第14章只进行到 Turn1 中途暂停，尚未有通关战报。

## 4. 记录与命名规范

- **中文译名**：从第14章起，新日志/战报/主页正文的人名、地名、章节名、装备名全用中文；英文只留文件路径/存档名/代码标识。依据 `memory/translation_glossary.md`；不确定先查中文资料；不冒充官方（如沃夫拜尔采用 Engage 简中官方译名；章节名使用社区常见译名）。
- **不提前未来信息**：第14章只写战斗中实际观察；第15章及之后未遇到内容不写入百科/地图/经验来源。
- **真相分层**：`source`、`confidence`、`verified`、`null` 必填；不知道=未知/null，不是0；推断要注明。
- **旧规则**：序章–第7章正式时间魔法为 null；不强行按新规则折算；旧失败线保留。
- **不直接改 raw actions/logs**；高层语义事件在 `data/events.jsonl`，原始按键留 `logs/actions.jsonl`。

## 5. 网站与数据维护

- **单一事实源**：`data/*.json` + `data/events.jsonl`；网站/README 状态块/统计从它生成。不要手工改生成页（下次 build 会覆盖）；要改内容改 `data/` 或 `tools/build_archive.py`。
- **生成器**：`tools/archive.py`（只读采集/校验）、`tools/build_archive.py`（26页）、`assets/archive.css|js`。
- **旧版** `archive/handcrafted_index_through_ch13.html` 不覆盖；旧战报 md/html 不重写；新增统一档案在 `chapters/`。
- **离线**：所有页面用相对路径；不要引入 CDN/外部字体/在线数据库/服务器；CSS/JS 本地可 file://。
- **状态诚实**：首页固定显示 `is_live=false / 已暂停 / 非实时` + `observed_at`；若游戏恢复中，应改为 `mode=active/in_progress` 并在恢复/停手时更新，但网页仍是“生成时快照”，不能伪装成实时直播。
- **画廊**：只新增真实截图；原始 240×160 不修改；图注必有来源；自动类型推断只是检索辅助。
- **存档**：不删除、不移动、不改写已有 `.sav`；新增清单记录 SHA-256/purpose/timeline；去重须用户确认。

## 6. 升级后恢复命令

```powershell
$py = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py tools/archive.py status
& $py tools/archive.py validate
& $py tools/build_archive.py
& $py -m unittest discover -s tests
# 只有在用户明确要求继续游戏时才：
# & $py tools/fe7ctl.py load saves\states\ch14_08_t1_mid_stopped.sav
# & $py tools/fe7game.py status
```

## 7. 禁止/红线

- 不修改 ROM、不用金手指、不用自动通关程序代替 AI 决策、不用隐藏内存/预知 RNG/未来攻略信息。
- 不以“升级/重构”为名删除旧战报、旧失败线、旧存档或历史提交；不重写 Git 历史。
- 不在用户叫停时发送按键；不覆盖当前有效存档；不以推断/补造填补缺失数据。
- 不把效果不明确/一次暴击/一次成功总结成普遍规律；不以回合数直接宣称能力提升。


## 8. 历史未知项不追究（用户决定 2026-12-20）

- 若某项属于历史问题且当时没有可靠记录：**保留原文 + null/未知标签，不再追溯、不强行补写**。
- 新的观测只在未来游玩中自然获得时更新；不要为了填满历史数字额外翻旧档或推测。
- `null` 不等于 0；旧失败线、旧战报、旧存档不删。
