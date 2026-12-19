# 交互优化报告：让程序感知，把注意力留给战术

更新于 2026-12-17 00:20（Asia/Hong_Kong）  
依据：本会话真实运行日志、`logs/actions.jsonl`、`logs/bridge_rpc.jsonl`、`memory/efficiency_baseline_before_opt.json`、`memory/efficiency_latest.json`、`memory/screen_classifier_benchmark.json`。

## 1. 实际效率瓶颈（不是理论猜测）

优化前（从 23:22 左右到 00:04:25）我做了 333 条 assistant 消息、341 次工具调用。按 DSH 当前会话日志的真实 `usage` 字段统计：

| 指标 | 优化前（约 32.6 分钟） |
|---|---:|
| assistant 消息 / 模型回合 | 333 |
| 工具调用总数 | 341 |
| `read_image` 调用 | 96 |
| 进入模型上下文的图片块 | 113 |
| 工具调用 / 每条 assistant 消息 | 1.02 |
| `read_image` / 每条 assistant 消息 | 0.288 |
| 图片块 / 每条 assistant 消息 | 0.339 |
| provider `inputTokens` | 712,390 |
| provider `outputTokens` | 124,494 |
| provider `cacheReadTokens` | 59,458,176 |
| provider `totalTokens` | 60,295,060 |
| 自动图片卸载（image/offload） | 7 次，覆盖 70 个旧图片出现位置 |

**真实瓶颈不是模拟器慢，而是“看”的粒度太细。** 序章里大量画面是重复或模板化的：

- 每按一次 A 或移动一格就再读一张完整截图；很多截图只在等同样的菜单、同样的提示文字。
- 初期的对话、教学、战斗预测、战斗开场都是“截图→模型读图→决定下一键”的串行循环，一次简单移动/翻页也要一个模型回合。
- 视觉内容会持续占据上下文；优化前图片预算已超限，DSH 运行时自行卸载了 10 张较旧图片（之后累计卸载 7 次、70 个出现位置）。这属于运行时保护，不是我的主动整理。
- 我会重复看几乎不变化的界面，例如同一张地图在选格与取消选格之间来回切换。
- 历史截图和已读过的长对白长期留在会话里，虽然多数由缓存承担，但仍占上下文窗口，接近 44 万 token 的当前调用规模。

## 2. 设计原则

1. **程序负责感知与机械操作，模型负责思考、决策与体验。** 不写自动选敌/自动加点/自动走最优路线的“代玩”逻辑。
2. **先尝试本地低层算法，失败/不确定才回退视觉模型。** 画面是 240×160、字体/窗口高度模板化，适合 OCR + 像素特征 + 规则状态机。
3. **获取截图、保存截图、提交模型理解是三件事。** 本地可以高频截图做检测和取证；提交给模型的只是少量有意义的图。
4. **不编造，不越界。** 仍只用正常 GBA 按键；没有内存写入、金手指或 ROM 修改。只读内存接口保留用于调试，但战术决策没有用内存数据。

## 3. 交付的接口与能力

### 3.1 高级操作接口（`tools/fe7game.py`）

| 能力 | 调用 | 状态 / 说明 |
|---|---|---|
| 结构化观察 | `fe7game.py status` | ✅ 截一张 `_live.png` → OCR（按 SHA1 缓存）→ 光标 → 分类；默认输出短 JSON，不向模型发图 |
| 光标位置 | `fe7game.py cursor` | ✅ 四角白色小点检测；自动重试 10 次覆盖光标脉冲相位；只做检测 |
| 移动光标到指定格 | `fe7game.py cursor-move --dx/--dy` 或 `--to x y` | ✅ 逐格 D-pad；每次核对屏幕位移；把相机卷动补偿到目标坐标；异常中止（光标丢失/响应不合理/超步数） |
| 自动推进对白 + 转录 | `fe7game.py dialogue --tag ...` | ✅ 等画面稳定 → OCR → 按 A → 再稳定；识别章节标题、全“……”页、Yes/No 选项；写 `logs/dialogue/<tag>.txt/.json`；到达地图/菜单/战斗时停止 |
| 等待玩家回合 | `fe7game.py wait-player` | 🧪 已编写；先用廉价光标检测轮询、不逐帧 OCR，遇到对白交还、带超时；第 1 章敌回合实测尚待进行 |
| 真实帧采集 | `fe7game.py record-event --tag ... --press A` | ✅ 第 1 章已实战 4 次（Sain 首战、Kent 交手、Lyn 收尾、Sain 换剑）。在按确认键之前启动独立线程抓帧，按 SHA1 去重写入 `screenshots/observations/events/<tag>/`；已修：全局去重、220 帧上限、输出摘要而非完整 manifest。 |
| 状态记录 | `fe7game.py update-state --set key=value` | ✅ 更新 `memory/runtime_state.json` |
| 指标读取 | `fe7game.py metrics` 或 `session_metrics.py` | ✅ 从 DSH 会话日志读取真实 Token、工具、图片数 |

底层仍保留 `tools/fe7ctl.py` 的 `press` / `steps` / `shot` / `save` / `load` / `read`，用于校验和特殊情况。

**已在本轮实战使用的路径：**

- `fe7game.py cursor-move` 在序章、第 1 章多次实战；第 1 章暴露并修复了三类边界：左/右夹边只剩一对角点（加 fallback）、底缘 y=150 被旧阈值漏检（放宽至 8..154）、橙色攻击范围格不是可停留格（按 A 被教程拒绝）。
- `fe7game.py press A --status` 完成了菜单逐层确认（Attack → weapon → forecast → battle）。
- `fe7game.py dialogue` 读到第 1 章开场 38+40 页（Sain 搭讪、山贼袭击、蓝方加入）与武器相克/地形教学的 22 页；长对白单次读取是 75–126 秒，会超过默认 120s 工具预算，需放到后台 job 并等完成（`job_output`）。第 1 章还补充了短感叹句（“Gah!”“Hm?”）的对话识别规则。
- `fe7game.py record-event` 4 次实战：首战 499 条记录→391 个全局唯一帧；后续因循环动画每场都到 220 帧上限。9 秒截止时战斗有时尚未完全结束，结尾需另用 `wait-frames`/`status` 确认。采集本身可工作、能抓到“MISS!”“HP13”等关键帧。
- `fe7game.py wait-player`：**第 2 章已实战 5 次，全部成功**（6.25、1.73、10.46、11.76、12.89 秒）。第 1 章教程明说**所有蓝方行动完后自动进入敌方回合**，不再需要寻找 `End Turn`；因此不另造 `end-turn`。
- 尚未封装成单命令的“自动选角色/自动选择攻击目标”：目前的行动由这些原子接口按玩家决策组合；下一步在第 1 章实战后视情况封装 `attack-adjacent` 等。**不把未测试的自动化写成已完成。**

### 3.2 低成本感知（`tools/fe7vision.py`）

- **OCR**：RapidOCR（ONNX Runtime，离线模型，随 wheel 安装到 `tools/pylibs`）。直接处理原生 240×160 图，约 0.4–1.0 秒/张；结果按截图 SHA1 缓存在 `tools/cache/ocr/*.json`。常见误读有 `lron→Iron`、`ltem→Item`、`Affin→Atkn` 等后处理；保留 raw_text。
- **四角光标检测**：光标脉冲时四个角会出现 2×2 的近白小点。阈值 `R,G,B≥232` → 连通域 → 找 11–26 × 9–24 像素的近似矩形四角；返回屏幕像素、估算格坐标与置信度。不抽帧/不识别状态时约几毫秒。失败时 `get_cursor` 会重试。**第 1 章补丁**：屏幕左/右边界只剩竖直一对白点时按边夹模型推算中心（如 x≈7.5 时输出 `edge:"left_clipped"`）；y 范围放宽到 8..154（底缘 y=150 的完整四角也可识别）。27 张真实截图回归仍为 27/27（自建非留出集）。
- **界面状态分类**：基于 OCR 文本 + 奶油色对话框像素计数 + 行动菜单词表，区分：
  `map` / `dialogue` / `menu` / `inventory` / `battle_animation` / `battle_forecast` / `phase_banner` / `chapter_title` / `save_menu` / `character_setup` / `main_menu` / `level_up` / `unknown`。
  带 `flags`（message_box、menu、battle_forecast、map_hud 等）、objective、terrain、hp、cursor、menu_options、OCR 全文。
- **误差与修复记录**：
  - 地图 HUD 的 `AVO.` 末尾句点一度被误判成对白 → 调整短句阈值并让 map_hud 优先。
  - Batta 预测行被 OCR 拆散、漏掉 `HP`/`Hit` 标签，曾被误判成对白 → 改用 `Crit` + 武器/角色名/×2 的组合，并排除 inventory。
  - 全“……”对白页 OCR 为空 → 增加上方奶油色窗口像素计数（≥1800）作为对白信号。
  - 存档页因含“Prologue: …”标题曾被当成 chapter_title → 增加 `save_menu` 识别。
  - 对白屏幕上的装饰亮斑曾造成假光标 → 现在光标只在 `screen_type=="map"` 对外暴露。
  - 修完后自建 27 张真实截图回归集：**27/27 分类正确**（见 `memory/screen_classifier_benchmark.json`）。这是**同分布、人工标注的回归集**，不代表未见章节 100% 泛化；新 BOSS/升级/商店等界面仍需持续补充。
- **还没做的感知**：自动识别每个可见单位的坐标/是否已行动/完整 ASCII 地图，以及完整战斗数值 OCR。目前这些场景仍按需读图；`ocr_text` 只作为辅助，不假装已经解决。

### 3.3 截图管理

- 三个过程分开：`Bridge.screenshot()` 获取 → `screenshots/observations/` 临时保留或 `events/<tag>/` 去重采集 → 只有关键图片用 `read_image` 提交模型。
- OCR 缓存按内容寻址，同一像素永不重复 OCR。
- 画面稳定检测：`wait_until_stable` 比较相邻截图的显著变化像素数（忽略小于 32 像素的箭头闪烁/光标呼吸）；用于对白等待。
- 精彩截图：收藏在 `screenshots/highlights/<章节>/`，**原生 240×160 原始 PNG**，附 `highlights.json`（人物、事件、理由、关联战报/日记）。HTML 中仅用 CSS `image-rendering: pixelated` 显示放大，不改写图片。
- 临时观察帧与长期收藏分开；`_live.png` 会被覆盖，不作为收藏引用。
- 本轮教训：早期把 “Good work, Mark!” / “Good morning, Mark!” 原始图误删，只剩文字；已如实记在 `screenshots_index.md`。新的 `record-event` 就是为防再次错过瞬间。

### 3.4 事件驱动的视觉理解

- 普通光标移动、已知菜单操作、推进对白、等待回合、战场位置验证：**不调用 `read_image`**，只看结构化文本/JSON。
- 本轮在序章第 2 回合后只读了 8 张图：战场站位/威胁检查（含 1 张局部放大）、Batta 战斗预测、伤害面板取证、局部裁剪；其中 2 次左右是本地识别未知（全“……”对白、存档提示）时的视觉回退。其余对白全部由 OCR 转录阅读。
- 重要剧情/人物互动：由 `dialogue` 返回逐页文字并存入 `logs/dialogue/*.txt`，我在日记/战报中引用；只有 1 张关键画面（Good work / Good morning）曾在当时被读图，但后续均以文字处理。
- 未知界面/本地识别失败：回退 `read_image`，再把新例子加入分类规则/回归集。
- 视觉模型路由：当前 bohr 配置里有多种视觉模型，但本轮没有新增付费服务或额外视觉模型调用；本地 RapidOCR 足够处理文字。是否引入独立视觉模型，等遇到本地 OCR 无法解决的复杂画面再评估。

## 4. 优化前后真实指标

**基线**：`memory/efficiency_baseline_before_opt.json`，快照于 2026-12-17 00:04:25，覆盖环境搭建 + 序章前 2/3。

**阶段性快照 A**：00:19:47，距基线 15.37 分钟。这个“优化后”窗口**不是纯净对照**：它同时包含优化开发、测试、序章收尾、第 1 章开场阅读、文档与报告撰写。部分成果（如战报/记忆）会持续产出；所以下面的数字只说明这段时间真实发生了什么，不宣称严格因果。

| 指标 | 优化前窗口 | 基线→快照 A 窗口 | 变化 / 说明 |
|---|---:|---:|---|
| 实际经过时间 | 32.58 分钟 | 15.37 分钟 | 后者含开发与写作，不可直接比“速度” |
| assistant 消息（模型回合） | 333 | 89 | 每回合的上下文越来越长 |
| 工具调用总数 | 341 | 88 | 其中很多是写代码/文件，不是游戏操作 |
| `read_image` | 96 | **8** | **这是最明确的变化** |
| 图片块 | 113 | **8** | 其中 17 个是优化前的 CUA/早期图；优化后无 CUA 新图 |
| `read_image` / assistant 消息 | 0.288 | **0.090** | 约 -69% |
| 图片块 / assistant 消息 | 0.339 | **0.090** | 约 -73% |
| `read_image` / 分钟 | 2.95 | **0.52** | 约 -82%（以实际时间计，含写代码） |
| 工具调用 / assistant 消息 | 1.02 | 0.99 | 没明显下降（开发期间有大量连续写入操作） |
| provider outputTokens | 124,494 | 98,841 | 绝对量下降，但窗口不同/含代码 |
| provider cacheReadTokens | 59,458,176 | 32,105,472 | 窗口更短、回合更少 |
| provider totalTokens | 60,295,060 | 32,448,428 | 窗口不同，不能推出“总成本减半” |
| **每个 assistant 消息的总 Token** | 约 181k | **约 365k** | 反而上升：会话历史增长，单回合携带更重上下文 |
| 自动图片卸载 | 7 次 / 70 目标 | 8 次 / 80 目标 | 图片预算保护持续生效；compaction 尚未触发 |
| 货币费用 | 日志无价格表，**不可用** | 同左 | 不编造金额 |

**刷新快照 B（含第 1 章实战）**：`memory/efficiency_latest.json` 现为 measured_at 00:50:50 的数据。距基线 46.41 分钟，期间完成了优化收尾、序章/第 1 章文档、并实际游玩了第 1 章至第 1 回合中盘（4 场战斗录帧、多张战术预测与边界调试读图）。基线起累计：assistant 585 条、工具 592 次、`read_image` 120 次、图片块 138 个、自动图片卸载 9 次/90 目标；provider totalTokens 165,297,699（其中 cacheRead 162,981,504、output 324,560）、总经过 78.99 分钟。

| 指标（均为基线→快照 B 的增量窗口） | 优化前基线窗口 | 刷新窗口增量 | 变化 / 说明 |
|---|---:|---:|---|
| 实际经过时间 | 32.58 分钟 | 46.41 分钟 | 含大量写文档与实战 |
| assistant 消息增量 | 333 | 252 | — |
| 工具调用增量 | 341 | 251 | 其中很多是写作/调试，不是游戏操作 |
| `read_image` 增量 | 96 | 24 | 主要来自第 1 章战术图、未知界面与边界核对 |
| 图片块增量 | 113 | 25 | 优化后未新增 CUA 新图（早期 CUA 图在基线内） |
| `read_image` / assistant 消息 | 0.288 | **0.095** | 约 -67% |
| 图片块 / assistant 消息 | 0.339 | **0.099** | 约 -71% |
| `read_image` / 分钟 | 2.95 | **0.52** | 约 -82% |
| 工具调用 / assistant 消息 | 1.02 | 1.00 | 基本持平 |
| 每个 assistant 消息的增量总 Token | 约 181k | 约 417k | 会话历史变长；不能宣称总成本下降 |

刷新快照的读图增量比例与快照 A 接近：**第 1 章实际游玩并没有把读图频率拉回优化前水平**，但绝对读图数仍随游玩增加（24 次），而且边界调试/地图阅读确实是必要的视觉回退。总 Token 因会话变长而上升；本报告只声称“读图密度下降、重复 OCR 减少”，不声称“总 token/花钱更少”。

**刷新快照 C（第 1 章通关后）**：`memory/efficiency_latest.json` 更新为 measured_at **2026-12-17 01:52:37**。累计 assistant 833 条、工具 839 次、`read_image` 149 次、图片块 167 个、自动图片卸载 9 次/90 目标、总经过 140.77 分钟；provider totalTokens 248,269,807（cacheRead 245,366,784、output 496,138）。相对基线增量：assistant +500、`read_image` +53、图片块 +54、时间 +108.19 分钟。增量密度：`read_image`/消息 **0.106**（基线 0.288，约 -63%）、图片块/消息 **0.108**（基线 0.339，约 -68%）、`read_image`/分钟 **0.49**（基线 2.95，约 -83%）。第 1 章后半（多次读图核对地图、卡关、升级与结算截图、Caelin 长对白转录）读图密度比快照 B 略升（0.095→0.106），但仍远低于优化前；总 Token/绝对读图仍在上升，不能宣称“省钱/省总 Token”。`wait-player` 仍未实战（下章验证）。

**刷新快照 D（第 2 章通关后）**：`memory/efficiency_latest.json` 更新为 measured_at **2026-12-17 03:36:31**。累计 assistant 1140 条、工具 1145 次、`read_image` 198 次、图片块 216 个、自动图片卸载 10 次/100 目标、总经过 244.68 分钟；provider totalTokens 351,439,591（cacheRead 347,250,944、output 680,160）。相对基线增量：assistant +807、`read_image` +102、图片块 +103、时间 +212.10 分钟。增量密度：`read_image`/消息 **0.126**（基线 0.288，约 -56%）、图片块/消息 **0.128**（基线 0.339，约 -62%）、`read_image`/分钟 **0.48**（基线 2.95，约 -84%）。相对快照 C，第 2 章期间增加 assistant +307、`read_image` +49、图片块 +49、时间 +103.91 分钟：增量密度约 0.160 次读图/消息、0.47 次/分钟。**这比快照 C 的 0.106 高**——第 2 章有较多地图/预测/菜单核对、Kent 状态页与章节大图核验，且长对白主要靠 `dialogue` 自动推进；但累计增量仍远低于基线。`wait-player` 在本章 5 次实战全部成功（6.25、1.73、10.46、11.76、12.89 秒）；`record-event` 新增 8 场事件（220/220/220/220/63/103/107/220 个唯一帧）。仍然不能宣称“省钱/省总 Token”：绝对 Token、图片与时间都随游玩继续增加。

### 结论（诚实版）

- **成功**：以增量窗口计，视觉读取密度显著下降（刷新快照读图/消息 0.095、读图/分钟 0.52，仍远低于基线 0.288/2.95）；对白阅读从“每页一张图”变成一次调用读取多页文本；光标移动不再靠看图；对白、预测和状态可以结构化审计；截图有去重与收藏分层。第 1 章实战后这一结论仍成立。
- **未证明**：总 Token 成本没有因为本轮优化而下降（单回合上下文更大、开发产生了更多文本）；实时快照的累计 totalTokens 已到 1.65 亿，绝对读图也累积到 120 次。不能把“读图密度低”说成“总成本下降”。
- **未完成**：`wait-player` 尚无实战；`end-turn` 已确认不需要（教程：所有蓝方行动完后自动进敌回合）；自动选目标/攻击的单命令封装未做；单位位置/行动状态/完整战场 ASCII 未自动识别。
- **安全**：所有游戏操作仍由模型决策，没有自动选敌/自动加点的战术 AI；未使用隐藏信息或内存写入。

## 5. 上下文管理检查（DSH 0.3.0-rc.3）

检查依据（只读，不修改 profile/插件）：

- `cordis_inspect` 的 Host Runtime `getVersion` → **0.3.0-rc.3**。
- 安装包 `docs/subsystems/compaction.md`、`docs/config-catalog.md` 等；profile 位于 `%USERPROFILE%\.dsh\profiles\desktop`。
- 本会话日志 `%USERPROFILE%\.dsh\sessions\…\session.v4.jsonl.zstd`（具体会话ID已脱敏） 的 `assistant/message.usage`、`tool/result`、`image/offload` 事件。

能力与本次观察：

| 能力 | 结论 |
|---|---|
| 自动上下文压缩 | DSH 有 compaction 能力（`compactIfNeeded` pressure/context-overflow；手动 `compactNow`）；本会话日志里**尚未出现** `compaction/*` 事件，当前 provider 窗口 1,000,000，最近一次调用 total 约 44.9 万，尚未到阈值。未修改配置。 |
| 历史图片卸载 | 生效：本会话已有 8 次 `image/offload`，累计 80 个旧图片出现位置；原因是 route image budget 超限。 |
| 工具结果裁剪/压缩 | 文档提到可选 tool-result-pruner；我未依赖它，避免旧对话内容被截断后影响追溯；我的策略是把长期事实写入 `memory/`，减少后续需要回看大段工具输出。 |
| Token 统计 | 可用且真实：每个 `assistant/message` 带 usage；由 `session_metrics.py` 汇总。`inputTokens` 是非缓存输入，`totalTokens` 还包含 cacheRead 和 output，报告已按原字段展示。 |
| 上下文缓存 | 观察到大量 cacheReadTokens（最新窗口约 3210 万），prompt 缓存生效；它不解决上下文窗口增长与注意力分散。 |
| 独立视觉模型 / 辅助路由 | bohr provider 配置了多个支持 image 的模型；DSH 允许按子任务选择模型。但本地 RapidOCR 已覆盖文字，不额外付费调用；不假定未验证的功能。 |
| 新会话 / 恢复 | `memory/session_resume.md` + `game_progress.md` + 最新检查点可重建上下文；即使会话被压缩，也能据此继续。 |

**我实际采取的管理措施：**

- 每个重要阶段写 `memory/`、日记、战报和转录文件，避免上下文压缩后丢失剧情/判断依据。
- 不把每张图留在模型消息里；截图落到磁盘、按需引用。HTML/战报复用已保存图，不重新读图。
- 每章结束核对存档 + 日记 + 记忆，再让自动压缩自然发生（如有）。
- 本轮没有删除 DSH 日志或改 profile；只读取指标。

## 6. 复现方式与文件

```powershell
$py = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py tools\fe7game.py status                     # 只看结构化事实
& $py tools\fe7game.py dialogue --tag demo --max 20
& $py tools\fe7game.py cursor-move --dx -1 --dy 0
& $py tools\fe7game.py record-event --tag battle_x --press A --seconds 8
& $py tools\benchmark_screen.py                   # 分类回归 27/27
& $py tools\session_metrics.py --out memory\efficiency_latest.json
```

关键文件：

- 指标：`memory/efficiency_baseline_before_opt.json`、`memory/efficiency_latest.json`
- 分类回归：`tools/benchmark_screen.py`、`memory/screen_classifier_benchmark.json`
- 日志：`logs/actions.jsonl`、`logs/bridge_rpc.jsonl`、`logs/dialogue/`
- 操作手册：`memory/session_resume.md`

## 7. 计划与完成情况（第 2 章后更新）

1. ✅ `record-event`：第 1 章 4 场 + 第 2 章 8 场，共 12 场实战（最大 220 唯一帧/场；打墙 63/103 帧；`ch2_lyn_vs_bandit` 因 8 秒截止未录完结尾，之后用等待确认战果）。后续可再压到关键帧。
2. ✅ `wait-player`：第 2 章 5 次实测全部成功，正确返回玩家回合/地图；不需要 `end-turn`。
3. ⏳ “可见单位/已行动状态”的轻量识别尚未做；仍靠 `cursor` + 读图/OCR，不读隐藏信息或内存。
4. ✅ 已有真实的 3 个快照（A 基线 / B 第 1 章中盘 / C 第 1 章通关 / D 第 2 章通关），可按阶段统计读图密度；详见上文“刷新快照”各段。
5. ✅ 第 1 章、第 2 章战报与日记已写完（`reports/chapter1.*`、`reports/chapter2.*`、`journal/2026-12-17.md`）。第 3 章尚未开始；`memory/` 与首页保持当前进度。
6. ⏳ 新发现但尚未修的感知问题：菜单 OCR 会漏项（Seize 未被 `menu_options` 读出）；小型气泡对白（“Oof!”“Um…”“……”）会被分类为 unknown 而需手动按 A 推进；`battle_forecast` 偶尔被 `status` 读成 dialogue/map。均已在战报/日记中记录，未据此假装自动。
