> **历史原文归档**：以下是截至 2.0 时代的恢复手册原文（含已过期的 ch6/ch9 存档命令）。**不要执行其中的旧命令**，仅作历史与排障参考。现行恢复入口见 [memory/session_resume.md](../memory/session_resume.md) 与 `tools/resume.py --check`。

# 会话恢复与操作手册

> **⚠ 历史文档 · 已过期，仅保留原文**（最后更新 2026-12-17 22:30，当时进度为 Chapter 8 / Kent 阵亡旧线，已不代表当前）。
> 当前权威状态：[data/current_state.json](../data/current_state.json)（第14章第1回合暂停，恢复点 `ch14_08_t1_mid_stopped.sav`）；结构化角色：[data/characters.json](../data/characters.json)；首页：[index.html](../index.html)。本文件只作为当时的操作手册与教训原文保留。

最后更新：2026-12-17 22:30（Asia/Hong_Kong）

## 一眼看懂当前状态

- 游戏：**Fire Emblem: The Blazing Blade**，欧洲英文版 ROM 
oms/FE7.gba（16,777,216 字节；SHA-256 6F2C30823AB0237310B138739CCFAD879F1A07C4A782A9CBB92317D60D03CEE9）。
- 模拟器：mGBA **0.10.5** Windows 64 位便携版，emulator/mGBA-0.10.5-win64/mGBA.exe；portable.ini 存在，配置为便携模式。
- **最新进度：序章、第 1–7 章均已通关（Chapter 7 用 37 回合，7x 未解锁）。当前 Chapter 8: Vortex of Strategy — 进行中，Turn 3 玩家回合起点；Kent 在 Turn 2 敌方阶段阵亡（HP0/22），其余 8 人存活。** 最新检查点：saves/states/ch8_18_turn3_player_stable.sav；游戏内存档仍是 Chapter 7 通关（尚未在 Chapter 8 存档）。
- **Chapter 7 通关**：Boss Heintz HP22 @(7,10) 在 Turn 37 敌方阶段被 Sain 的反击击破。最终时间线 0 人阵亡、0 损失。Sain HP13/21 EXP63；Erk Lv2 HP9/17 EXP65；Lyn HP20/20；Kent HP6/22；Dorcas HP30/30；Florina HP6/17；Wil HP22/22；Serra HP17/17；Nils HP14/14；Lucius HP16/18。Rath、Matthew 未上场。
- **最新模拟器检查点**：saves/states/ch8_18_turn3_player_stable.sav（Chapter 8 Turn 3 玩家回合起点，Kent 已阵亡）；ch8_15_turn2_mid.sav、ch8_09_turn2_start.sav、ch8_03_turn1_start.sav、ch7_82_ch8_preparations.sav；Ch7 通关检查点 ch7_78_turn37_sain_hit_boss.sav 等保留。Chapter 8 地图参考：screenshots/observations/ch8_map_reference.png / ch8_map_grid.png（15×18）；	ools/tmp/where8.py 计算 Chapter 8 世界坐标，	ools/tmp/ch8_do.py 是小步移动助手。
- 游戏内存档：saves/gba/FE7.sav 于 **2026-12-17 22:18:08** 更新（Chapter 7 通关；32768 字节）；副本 saves/gba/FE7_ch7_clear.sav；SHA-256 E1E92BF39415EEB589BDBB15348994F18052CD23EF03E4967AFF5BE3803FBDB0。存档画面：Ch. 7: Siblings Abroad，PLAY TIME 21:01.33。
- 当前游戏在 mGBA 中保持运行，停在 **Chapter 8 准备画面**；自动输入队列为空，没有按住的键。mGBA 约 60 fps；若手动接管先看窗口标题的 fps。
- 重要教训：Chapter 7 北桥 (13,5) 的南面 (13,6) 是 Mountain，不能向南；真正通路是东侧绕行 (16,3)→(17,3)→(17,4) Bridge→(17,5)→(16,5)→(16,6)→(15,7)→(15,8)→(13,9)→(12,9)→(11,9) Bridge→(10,9) Fort→(9,9)→(7,11)。Sain 在这条线上每回合只能走 1 格。不要再用 Erk 单独贴近 Boss（Mt5/Hit51 是送死）。

## 正常恢复（mGBA 仍在运行）

```powershell
$py = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py tools\fe7ctl.py ping            # 应返回 "pong"
& $py tools\fe7game.py status         # 结构化观察，不读图给模型
& $py tools\fe7game.py status   # 当前应为 Chapter 6 尾声对白（dialogue）或章节结束；按 A 继续
& $py tools\fe7game.py press A --wait 60 --status   # 读当前对白；若已到地图，再选择单位
```

若 `ping` 失败但 mGBA 窗口还在：打开 **工具(T) → 脚本... → 提示框输入**

```lua
dofile("F:/autoFE/tools/mgba-bridge/fe7_bridge.lua")
```

然后点“运行”。应当看到 `[fe7-bridge] listening on 127.0.0.1:8765`。

如果窗口已关闭，需要重新启动：

1. 用 Computer Use `cua.getApp('F:\\autoFE\\emulator\\mGBA-0.10.5-win64\\mGBA.exe')` 启动（不要用 shell 另起一个无头实例）。
2. 主窗口按 `Ctrl+O`，在“选择 ROM”对话框填入 `F:\autoFE\roms\FE7.gba` 并打开。当前配置已把存档目录指到 `F:/autoFE/saves/gba`，初次启动不会存档报错。
3. 主窗口菜单 **工具(T) → 脚本...**，在脚本窗口提示框粘贴上面的 `dofile(...)`，点“运行”。
4. 加载检查点：`& $py tools\fe7ctl.py load saves\states\ch6_33_turn11_start.sav`（第 6 章 Turn 11 起点；Rath 准备踩第三踏板）；若要回看 Boss 战，加载 `ch6_31_bool_defeated.sav` 或 `ch6_26_second_trigger_done.sav`；若要回看第 5 章最后一击前，加载 `ch5_09_turn7_start.sav`。
5. `& $py tools\fe7game.py status` 验证屏幕与 OCR 文本符合预期。

> 脚本窗口可以一直开着；不要关闭它，否则 8765 端口的桥会停止。直接重启脚本会失败，因为旧服务器仍占端口；要先退出整个 mGBA 再重来。

> **卡顿处理（2026-12-17 实测）**：mGBA 窗口被最小化到屏幕外后曾掉到约 14 fps、占满一个 CPU 核心；此时先 `fe7ctl.py save` 当前状态，退出 mGBA（窗口关闭按钮），再用 CUA 重新启动 mGBA → Ctrl+O 加载 `roms/FE7.gba` → 工具(T) → 脚本... → `dofile("F:/autoFE/tools/mgba-bridge/fe7_bridge.lua")` → 运行 → `fe7ctl.py load` 最新检查点。重启后回到约 59 fps；用户后来开启了快进（约 178 fps）。如果只是快进导致太快，按 Shift+Tab 切回。
>
> **越玩越卡的根因与修复（2026-12-17 傍晚）**：mGBA 从 60 fps 降到 35.5 fps。`netstat -ano | Select-String ':8765'` 显示 41 条 CLOSE_WAIT；`fe7ctl.py` 每次调用新建 TCP 连接，LuaSocket 没可靠检测 FIN，`fe7_bridge.lua` 的 `clients` 表只增不减，frame 回调每帧遍历所有死连接。已在 `fe7ctl.py` 关闭前发 `bye`、`fe7_bridge.lua` 收到后关闭并移除客户端；重启后 0 条 CLOSE_WAIT、60.6 fps。以后若再掉帧，先查 8765 端口是否堆积 CLOSE_WAIT。

## 手动接管 / 暂停 / 恢复

自动操作只是通过 Lua 在 mGBA 里调用 `emu:setKeys()`。只要不再发指令，人可以直接在 mGBA 窗口里用键盘接管：

- 方向：方向键；A = `X`；B = `Z`；Start = `Enter`；Select = `Backspace`；R = `S`；L = `A`（mGBA 默认 QT 键位，见 `config.ini`）。
- 暂停 / 继续：`Ctrl+P`（游戏工具栏的“暂停”）。
- 暂停时单帧前进：`Ctrl+N`。
- 快进：按住 `Tab`；或按 `Shift+Tab` 切换持续快进（当前一次切换后约 950 fps；我们的脚本用帧数计时，不靠真实秒数）。
- 当前没有按住的键。如果担心，先 `& $py tools\fe7ctl.py wait` 等到输入队列排空。
- 要正式交还控制权：停止我的调用即可；想继续用自动化前，再检查 `fe7game.py status`，不要假设光标或菜单还在原处。

> 注意：`Shift+Tab` 的快进状态可能影响手动阅读剧情的节奏，手动接管时可以先按一次 `Shift+Tab` 回到 60fps。截图 `emu:screenshot` 不受快进影响，仍是原始 240×160。

## 工具地图

| 文件 | 用途 |
|---|---|
| `tools/fe7ctl.py` | 低层 TCP 客户端／命令行：ping、info、press、steps、shot、save、load、read、wait |
| `tools/fe7game.py` | 高层玩家接口：status、cursor、dialogue、wait-player、cursor-move、update-state、metrics |
| `tools/fe7vision.py` | 本地 OCR + 缓存、四角光标检测、界面分类、像素差 |
| `tools/session_metrics.py` | 从 DSH 会话日志读取真实 Token/工具/图片指标 |
| `tools/advance_dialogue.py` | 早期简陋版对白抓取器；已被 `fe7game dialogue` 取代 |
| `tools/mgba-bridge/fe7_bridge.lua` | 注入 mGBA 的本地桥（只读内存；无写入/金手指接口） |
| `tools/mgba-bridge/fe7_bridge.lua` 依赖的 `json.lua` | 随 mcp-mgba 参考实现带来的 JSON 库 |
| `tools/pylibs/` | 项目本地 Python 依赖（zstandard、OpenCV、onnxruntime、RapidOCR、winsdk 等） |

> `fe7ctl.py` 的 `read` 只是给调试/校验用的只读检查；目前游戏决策没有使用内存数据（隐藏敌军、未来增援、随机数等一律没有读取）。如果未来考虑用只读内存辅助，需先向用户说明方案与收益再启用。

## 目录约定

- `screenshots/observations/`：临时观察帧和原始记录；`_live.png` 是当前观察帧，会被覆盖；不要依赖它做长期收藏。
- `screenshots/highlights/<章节>/`：精选原始游戏截图，附 `highlights.json`。
- `reports/`：每章战报 Markdown + HTML。
- `journal/`：实时中文日记。
- `memory/`：进度、角色、机制、教训、本手册、效率报告。
- `saves/states/`：模拟器检查点（`.sav`），是快速恢复用；`saves/gba/`：游戏内 `FE7.sav` 及其备份。
- `logs/dialogue/`：对白 OCR 转录（`.txt` + `.json`，含每页 SHA1 和页数）。
- `logs/actions.jsonl`：高级接口调用日志；`logs/bridge_rpc.jsonl`：桥 RPC 调用日志，用于效率统计。
- `tools/cache/ocr/`：按截图 SHA1 缓存的 OCR JSON，可随时重建。

## 常用操作速查

```powershell
# 结构化观察（这个给模型看，不消耗图片 Token）
& $py tools\fe7game.py status

# 看当前已保存精彩图目录/元数据
Get-Content screenshots\highlights\prologue\highlights.json -Encoding utf8

# 让对白自动推进并把逐页 OCR 存到 logs/dialogue/<tag>.txt
& $py tools\fe7game.py dialogue --tag ch1_xxx --max 80

# 光标移到相对当前格 (dx, dy) 的位置（单位：格）；带相机卷动补偿
& $py tools\fe7game.py cursor-move --dx -1 --dy 0

# 模拟器检查点
& $py tools\fe7ctl.py save saves\states\my_checkpoint.sav

# 读真实会话指标
& $py tools\session_metrics.py --out memory\efficiency_latest.json
```

## 恢复前自检

1. `fe7game.py status` 的 `ocr_text` 是否和 `memory/game_progress.md` 的“当前画面”一致？不一致时以实时状态为准，先更新进度。
2. 光标若为 `null`：可能正好处在光标脉冲的非白点相位，或当前不是地图选格状态。`fe7game.py cursor` 会自动重试 10 次；还不行就 `status --full` 看界面分类，不要盲按。
3. 如果画面停在 `unknown` 且 OCR 为空：可能是转场、黑屏、或只有省略号的对白；先 `wait-frames 80` 再 `status`，不要直接连按 A。
4. 如果游戏已进入章节过场存档界面（`save_menu`），不要把它当章节标题；用 `--` 手动按 A 按提示保存/退出，或在状态分类里确认。
5. 游戏存档和模拟器检查点都要在每章结束备份；备份目录命名 `saves/backups/<时间戳>/`。

---

## Chapter 8 通关补记（2026-12-18 02:11）

- **Chapter 8: Vortex of Strategy — CLEAR**：Defeat enemy，**Turn 43**，8 人存活（Kent 阵亡），PLAY TIME **23:50.15**。
- 最终手：**Erk 的 Fire**（Mt10×2 / Hit98，Boss 无法反击）先在 Turn 41 从 (11,14) 对 (12,15) 的 Boss Yogi 打出 20（HP25→5）；Boss 逃到 (14,17)，Turn 43 Erk 从 (13,16) 再 Fire 收尾（Left 1→0）。
- **Lyn 的 Mani Katti 对 Axereaver Yogi 只有 1×2**（Boss Mt14/Hit23），6 HP 的 Lyn 不能硬拼；**Florina 的 Slim lance 对 Boss 是 0 伤害**。
- 路线要点：桥 (8,14) 不能直接向东，需 **向北** `(8,14)→(8,13)→(9,12)→(10,12)`；Serra 由 `(3,3)→(2,5)→(2,8)` 南下；(1,5) 是 Cliff。
- 真实存档：`saves/gba/FE7.sav`（2026-12-18 02:11:17，32768 B）；副本 `saves/gba/FE7_ch8_clear.sav`；下一章准备画面：`saves/states/ch9_01_preparations.sav`（Chapter 9: A Grim Reunion，目标 Seize gate）。
- 过关时存活：Lyn HP6/20、Sain HP9/22、Florina HP18/18、Wil HP22/22、Dorcas HP30/31、Erk HP1/18、Serra HP7/17、Rath HP3/26；Kent 阵亡（Turn 2 被两名 Cavalier 集火）。
- 相关文件：`reports/chapter8.md`、`reports/chapter8.html`、`screenshots/highlights/chapter8/`（8 图 + highlights.json）、`journal/2026-12-18.md`。
