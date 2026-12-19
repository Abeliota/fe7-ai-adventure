# 会话恢复手册（2.1 · 动态入口，不再写死具体状态）

> 本手册不保存“当前章节/存档/队伍”等容易过期的具体状态；这些只在 [data/current_state.json](../data/current_state.json) 与生成首页。  
> 旧版恢复手册（含 ch6/ch9 过期命令）已归档到 [archive/session_resume_through_ch13.md](../archive/session_resume_through_ch13.md)，**不要执行其中旧命令**。

## 唯一恢复入口

```powershell
$py = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py tools\resume.py --check
```

`--check` 是默认只读：读取 `data/current_state.json` → 显示 chapter/turn/mode/恢复点/时间线 → 检查恢复点文件存在与大小 → 对比文件实际 SHA-256、`current_state.recovery_point_sha256`、`data/saves_index.json` 中 current 条目 → 打印 next_actions/uncertainties。校验失败时**停止**，先人工核对，不要盲目加载旧检查点。

**只有用户明确允许继续游戏后**，才可执行加载：

```powershell
& $py tools\resume.py --load --user-approved
```

- 不带 `--user-approved` 时 `--load` 会拒绝执行（exit 3）。
- 工具只调用现有 `fe7ctl.py ping → load → status`，**不发送任何游戏按键、不替 AI 做决策**。
- 未获用户授权时：不运行 `--load`，不按键，不写游戏内存档。
- 如果 mGBA 未启动：先按 [旧版归档](../archive/session_resume_through_ch13.md) 中“启动模拟器/加载 Lua 桥”的排障步骤处理（只取启动与排障部分，忽略其中的旧存档路径），再运行 `resume.py --check`。日常恢复不依赖该长文。

## 恢复时读取顺序（Working Memory First）

1. `python tools/resume.py --check` 的校验结果；
2. `data/current_state.json`（当前 snapshot；`mode` 可为 paused/active/cleared/unknown，静态页面 `is_live=false`）；
3. `data/timelines.json` 中 `recovery_timeline_id` 对应时间线；
4. 按当前情境检索经验：`python tools/experience_lookup.py --scene turn_start --chapter <当前章>`；
5. 需要看旧事时再读 `data/events.jsonl`、`data/time_magic.json`、`data/chapters.json`；不要把历史 `game_progress.md` 当当前状态。

## 用户叫停 / 中断 / 读档时

- **用户叫停**：停止输入，保存新检查点到新文件名（不覆盖旧档），更新 `data/current_state.json`（mode=paused、status_label、recovery_point、recovery_point_sha256、observed_at、party、enemy 计数、uncertainties），并在 `data/saves_index.json` 重新索引；不继续按键。
- **每次读档（正式/普通/故障恢复/RNG 尝试）**：先在 `data/timelines.json` 登记唯一时间线 ID（父线、触发事件、回溯检查点/回合、状态），再写事件；不得仅靠存档文件名推断。
- **正式时间魔法**：仅“发现已阵亡→回档”计入；其余为普通悔棋/故障恢复/RNG 尝试，分别记录，不混入正式额度。
- **模拟器故障恢复**：记录为 `failure_recovery` 类别/备注，不占正式时间魔法；如无法区分，标 unknown。
- 具体字段和流程见 [AGENT_WORKFLOW.md](../docs/AGENT_WORKFLOW.md) 与 [data_schema.md](../docs/data_schema.md)。

## 发布/校验顺序

`python tools/release.py`（默认不 push）按顺序执行：采集截图 → 保存索引 → `validate-data` → 生成网站 → `validate-site` → 回归测试。需要发布时显式 `--push`；或手动按相同顺序执行。发布后在线确认首页。具体见 [AGENT_WORKFLOW.md](../docs/AGENT_WORKFLOW.md)。
