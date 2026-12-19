# Working Memory · 动态入口（2.1）

> 本页不再写死“现在第几章 / 哪个回合 / 哪些人 / 哪个存档”。当前状态只有一处：`data/current_state.json`；恢复点校验只有一处：`tools/resume.py --check`。

## 恢复先读

```powershell
$py = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py tools\resume.py --check
```

输出包含：当前 mode/状态标签、章节与回合、恢复点、时间线 ID、文件存在性与 SHA-256 校验、next_actions、uncertainties。

## 然后读

1. `data/current_state.json`：当前快照（静态、非实时直播；`mode` 可为 paused/active/cleared/unknown）。
2. `data/timelines.json`：`recovery_timeline_id` 对应的时间线分支。
3. `python tools/experience_lookup.py --scene turn_start --chapter <当前章>`：按场景检索经验。
4. 需要时再读 `data/events.jsonl`、`data/time_magic.json`、`data/characters.json`、`data/chapters.json` 与 `docs/AGENT_WORKFLOW.md`。

## 不要

- 不要读旧 `memory/game_progress.md` / `runtime_state.json` 的旧“当前状态”当事实；
- 不要在用户未允许时运行 `tools/resume.py --load` 或发送按键；
- 不要为历史无可靠记录的数据补写/追溯（保持 null/未知）。

恢复/停止/读档/发布流程见 [AGENT_WORKFLOW.md](../docs/AGENT_WORKFLOW.md)。
