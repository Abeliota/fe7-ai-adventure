# 游戏进度快照

> **⚠ 历史进度日志 · 顶部“当前进度”已过期**（顶部最后更新 2026-12-18 16:30；后文为逐章追加）。
> 当前权威状态见 [data/current_state.json](../data/current_state.json)、[data/chapters.json](../data/chapters.json) 与自动生成的 [index.html](../index.html)。原文不删，作为历史记录保留。

最后更新：2026-12-18 16:30（Asia/Hong_Kong）

## 当前位置

- **模式**：Lyn's Story（琳篇，普通难度，欧洲英文版）
- **已完成**：Prologue（Seize）；Chapter 1（Rout，3:15.39）；Chapter 2（Seize throne，7:35.19）；Chapter 3（Defeat enemy，Left 9→0，13 回合）；Chapter 4（Protect Natalie，7 回合，PLAY TIME 11:30.41）；Chapter 5（Defeat enemy，Left 7→0，7 回合，PLAY TIME 13:16.01）；Chapter 6: Blood of Pride（Hit switches，11 回合含教学，10 人存活 0 损失，PLAY TIME 16:13.30）；Chapter 7: Siblings Abroad（Defeat Heintz，37 回合，0 损失，PLAY TIME 21:01.33）；**Chapter 8: Vortex of Strategy — TIME MAGIC RETRY，Turn 36 通关，9/9 全员存活（含 Kent）**。
- **当前章节**：**Chapter 9: A Grim Reunion — Turn 1 起点（player phase；目标 Seize gate；10 名出战单位满血）**。Chapter 8 旧线 Turn 43 / 8 人存活（Kent 阵亡）已被时间魔法改写：从 `ch8_09_turn2_start.sav` 重打，三次读档（Turn 2 救 Kent；Turn 5 救 Serra；Turn 14 放弃 Sain 的 47% 赌局、改喝药退守），最终 **Turn 36 全员无损通关**。
- **最新模拟器状态**：`saves/states/ch9_retry_01_turn1_start.sav`（Chapter 9 Turn 1 起点，稳定地图）；`ch8r_76_turn36_start.sav`（Lyn 6/20 在 (12,12)，Left 2）；`ch8r_77_chapter8_clear_save_menu.sav`（通关存档界面）；`ch8r_78_chapter8_clear_after_save.sav`；`ch9_retry_00_prep.sav`。新时间线全套 `ch8r_*` 存档保留；旧线 `ch8_*` 与 `ch9_09_turn3_start.sav` 仅作历史对照。
- **Chapter 7 游戏内存档**：saves/gba/FE7.sav 于 **2026-12-17 22:18:08** 更新（32,768 字节）；副本 saves/gba/FE7_ch7_clear.sav；SHA-256 E1E92BF39415EEB589BDBB15348994F18052CD23EF03E4967AFF5BE3803FBDB0；存档画面 Ch. 7: Siblings Abroad，PLAY TIME 21:01.33。
- **Chapter 7 通关结果**：37 回合，Boss **Heintz**（Black Fang Shaman Lv5，HP22/22，Flux，固定 (7,10)）在 **Turn 37 敌方阶段被 Sain 的反击击破**（Sain 在 (7,11)，Iron sword 12 点；Boss 两次 Flux 均 miss；第一击后 Heintz 22→10）。普通敌人全部清除。最终时间线 **0 人阵亡、0 损失**；中途有两条失败支线里 Erk 两次阵亡（ch7_26、ch7_35），均已读档撤销并保留为反面教材。
- **Chapter 7 最终存活队伍**：Lyn Lv6 EXP54 HP20/20；Sain Lv6 HP13/21 EXP63（MVP：击破 Brigand(14,3)、Shaman(9,10)，并在敌方阶段反击击破 Heintz）；Kent Lv5 HP6/22；Florina Lv1 HP6/17；Wil Lv4 HP22/22；Dorcas Lv4 HP30/30；Erk Lv2 EXP65 HP9/17；Serra Lv1 HP17/17；Nils Lv1 HP14/14；Lucius Lv3 HP16/18。Rath、Matthew 未上场。
- **Chapter 7 关键路线**：北桥 (13,5) 南面 (13,6) 是 **Mountain**，不能南下；东侧绕行 (16,3)→(17,3)→(17,4) Bridge→(17,5)→(16,5)→(16,6)→(15,7)→(15,8)→(13,9)→(12,9)→(11,9) Bridge→(10,9) Fort→(9,9)→(7,11)→Heintz。Sain 沿这条线每回合基本只能走 1 格，耗时约 17 回合。
- **Chapter 7 新单位**：**Nils**（Bard Lv1，HP14/14，Vulnerary；Play 只对正交相邻且已行动的我方可用；被 Play 后可再动；不战斗）；**Lucius**（Monk Lv3，HP16/18，Lightning 35 次；Light 克 Dark，对 Shaman 10×2）。**7x 未解锁**。
- **Chapter 8 当前进度（Turn 3 起点）**：Left 12；我方：Lyn (1,4) HP20/20；Sain (3,6) HP22/22；Florina (1,2) HP17/17；Wil (2,5) HP22/22；Dorcas (3,8) HP30/30；Erk (2,6) HP17/18 EXP19（Lv2→3?已升）；Serra (2,2) HP7/17；Rath (7,7) HP15/26；Kent (2,7) HP0/22 已阵亡。敌人仍在 (1,7)/(2,8) 的两名 Cavalier 各 HP15，另有 (4,9)/(5,9) Soldier HP21、(9,8) Archer/ballista HP18、(9,4) Mage HP16、(7,6) Mage HP16?、(6,10) HP18、(14,11) HP21、(11,14) HP20、(11,16) HP18、(13,14) HP20，以及 Boss Yogi (12,15) HP25 Knight/Axereaver。Turn 3 需先处理两名残血 Cavalier（可集火，或让 Lyn 用 Mani Katti 打骑乘特效），再推进南桥（7-8,14）与清理右路敌人。
- **第 6 章新增**：**Rath**（Nomad Lv7→8，Short bow + Vulnerary）自动加入；**Matthew**（Thief Lv2，Iron sword + Lockpick）由 Lyn 访问北边红顶屋加入。道具：**Angelic Robe**（Turn 2 宝箱）、**Armorslayer**（Turn 8 宝箱）、两把 Door Key（中央 Village + Steal）。Boss **Bool**（Knight Lv5，HP26、Steel lance、DEF10、RES0）由 Rath 的 Short bow 在 (13,2) 两格外三回合击破（26→20→8→0）。
- **第 6 章游戏内存档**：`FE7.sav` 于 **2026-12-17 19:02:21** 更新（32768 字节）；副本 `FE7_ch6_clear.sav`、`FE7_ch7_start.sav`；SHA-256 `6E61E1BC8D324B2A71064D734624C46F829797C3DDF25BCAA9BDEDB5AA1821D3`。存档画面 `Ch. 6: Blood of Pride`，`PLAY TIME 16:13.30`。
- **桥接修复**：`fe7ctl.py`/`fe7_bridge.lua` 增加 `bye` 清理；修复前 8765 端口 41 条 CLOSE_WAIT、35.5 fps，修复后 0 条 CLOSE_WAIT、60.6 fps。

## 最新存档

| 类型 | 路径 | 说明 |
|---|---|---|
| 最新模拟器检查点 | `saves/states/ch6_33_turn11_start.sav` | **第 6 章 Turn 11 起点**（Rath 准备踩第三踏板；全队状态见上） |
| 第 6 章 Boss 击破后 | `saves/states/ch6_31_bool_defeated.sav` | Bool 已倒下，第三踏板出现；Rath HP23/26 |
| 第 6 章 第二踏板触发后 | `saves/states/ch6_26_second_trigger_done.sav` | Florina 在 (16,7)；Bool 与弓手现身 |
| 第 6 章 南门打开 | `saves/states/ch6_14_south_door_open.sav` | 南门 (16,9) 已开；第二踏板 (16,7) 可见 |
| 第 6 章 起点 | `saves/states/ch6_01_map_start.sav` | Turn 1，Lyn 在村庄，未访问 |
| 第 5 章通关/第 6 章开场 | `saves/states/ch5_10_ch5clear_ch6opening.sav` | 第 5 章通关状态（保留） |
| 第 4 章开场教学 | `saves/states/ch4_01_tutorial.sav` | 第 4 章开场（保留） |
| 第 3 章 Boss 最后一箭前 | `saves/states/ch3_17_turn13_start.sav` | Migal HP4/25；Wil 在 (215.5,38) Ruins，一箭可杀 |
| 第 3 章 Migal 第三箭后 | `saves/states/ch3_16_turn12_start.sav` | Migal HP11/25；Wil 四箭流程中 |
| 第 3 章 Migal 第二箭后 | `saves/states/ch3_15_turn11_start.sav` | Migal HP18/25；准备第二箭 |
| 第 3 章 Migal 第一箭前 | `saves/states/ch3_14_turn10_start.sav` | Left1；Wil 在 (183.5,70)；准备到 Ruins 射位 |
| 第 3 章剩 Migal 时 | `saves/states/ch3_13_turn9_start.sav` | Left1；Wil 已到 (215.5,38) Ruins 附近；准备四箭 |
| 第 3 章清掉最后斧兵/剑士后 | `saves/states/ch3_12_after_enemy_phase.sav` | Left1；Lyn 16/19、Sain 19/20、Wil 18/20、Kent 18/20、Florina 17/17 |
| 第 3 章 Turn 7 开始 | `saves/states/ch3_11_turn7_start.sav` | Left3；Sain 19/20、Lyn 16/19；准备清斧兵与剑士 |
| 第 3 章 Turn 6 开始 | `saves/states/ch3_10_turn6_start.sav` | Left4；Lyn 16/19；Sain 19/19；准备收掉 9 HP 弓兵 |
| 第 3 章 Turn 5 开始 | `saves/states/ch3_09_turn5_start.sav` | Left4；Lyn 6/19（必须先喝药） |
| 第 3 章 Turn 4 开始 | `saves/states/ch3_08_turn4_start.sav` | Left6；Lyn 18/19；准备第二名斧兵 |
| 第 3 章 Turn 3 开始 | `saves/states/ch3_07_turn3_start.sav` | Left7；Lyn 18/19、Wil 18/20、Sain 19/19、Kent 18/20、Florina 17/17 |
| 第 3 章 Turn 2 开始/弓教学后 | `saves/states/ch3_06_after_bow_tutorial.sav` | 教学结束、Turn 2 玩家回合；准备处理逼近的弓兵 |
| 第 3 章教学结束 | `saves/states/ch3_05_after_tutorials.sav` | 三户/要塞式教学结束、Wil 入队、Florina 已击破北侧山贼 |
| 第 3 章地图起点 | `saves/states/ch3_03_map_start.sav` | 开场长对白结束、目标 Defeat enemy、Left 9 |
| 第 3 章开场对白 | `saves/states/ch3_01_opening_after_read.sav` / `ch3_01_opening_started.sav` | 读到“Lyndis”后小气泡 / 开场起点 |
| 第 3 章开场起点 | `saves/states/ch3_01_opening_started.sav` | 标题卡过后、第 3 章开场对白开始前 |
| 第 3 章标题卡 | `saves/states/ch2_11_ch3_title.sav` | Chapter 2 通关并保存后，Ch.3:Band of Mercenaries 标题卡 |
| 第 2 章存档后即景 | `saves/states/ch2_10_saved_after_ch2.sav` | Save 完成、Mani Katti/Lundgren/Taliver 结尾旁白之后，Chapter 3 标题前 |
| 第 2 章通关存档画面 | `saves/states/ch2_09_save_screen.sav` | Ch.2: Sword of Spirits；PLAYTIME 7:35.19；槽位 1 |
| 第 2 章王座前 | `saves/states/ch2_08_lyn_on_throne_menu.sav` | Lyn 站在王座、行动菜单显示 Seize/Item/Trade/Wait（OCR 漏了 Seize） |
| 第 2 章 Boss 战前 | `saves/states/ch2_07_sain_glass_forecast.sav` / `ch2_07_lyn_glass_forecast.sav` | Sain vs Glass 预测 / Lyn vs Glass 预测 |
| 第 2 章第 7 回合开始 | `saves/states/ch2_07_turn_start.sav` | Glass HP20、守卫在 Pillar HP12/20；Lyn 18/18、Sain 15/19、Kent 20/20 |
| 第 2 章裂墙破开 | `saves/states/ch2_06_wall_broken.sav` | 第二枪后墙变 Floor；Sain 15/19，Lyn/Kent 准备进殿 |
| 第 2 章第 6 回合开始 | `saves/states/ch2_06_turn_start.sav` | 墙 HP15；可第二枪破墙 |
| 第 2 章第 5 回合开始 | `saves/states/ch2_05_turn_start.sav` | 森林山贼 HP3/20；Kent 20/20；将升级 |
| 第 2 章第 4 回合开始 | `saves/states/ch2_04_turn_start.sav` | 山贼 HP9/20、Sain 15/19；Kent 20/20 |
| 第 2 章第 3 回合开始 | `saves/states/ch2_03_turn_start.sav` | 山贼 HP11/20 在 (39.5,70)；Lyn 18/18 |
| 第 2 章第 2 回合开始 | `saves/states/ch2_02_turn_start.sav` | 三户民家/要塞教程结束后的首个自由回合 |
| 第 2 章地图起点 | `saves/states/ch2_01_map_start.sav` | 第 2 章地图、目标 Seize throne、教程开始前 |
| 第 1 章通关保存后 | `saves/states/ch1_08_saved_ch2_intro.sav` | 历史检查点：Chapter 2 开场旁白处 |
| 第 1 章通关后（存档前） | `saves/states/ch1_08_ending_done.sav` / `ch1_08_save_screen.sav` | 读完 65 页结尾处 / 第 1 章存档界面（3:15.39） |
| 第 1 章最终战前 | `saves/states/ch1_07_start.sav` / `ch1_07_lyn_zugu_forecast.sav` | 第 7 回合开始 / Lyn 对 Zugu 预测画面 |
| 第 1 章胜利瞬间 | `saves/states/ch1_07_victory.sav` | Zugu 败北台词后、结尾长对白前 |
| 第 1 章第 6 回合 | `saves/states/ch1_06_start.sav` / `ch1_06_before_endturn.sav` | 只剩 Zugu；Lyn 17/18、Sain 19/19、Kent 20/20 |
| 第 1 章第 5 回合 | `saves/states/ch1_05_start.sav` / `ch1_05_before_endturn.sav` | 自由推进；Sain/Kent 入森林，Lyn 前压；山贼攻击 Lyn 并触发升级 |
| 第 1 章教程结束 | `saves/states/ch1_03_tutorial_done.sav` | 交易/用药/再动/任务目标教程结束，自由控制开始；Sain 19/19 |
| 第 1 章中盘旧检查点 | `saves/states/ch1_01_after_sain_sword_tutorial.sav` | 第 1-2 回合教程中，Sain 13/19、Left 4 |
| 第 1 章地图开始检查点 | `saves/states/ch1_01_map_start.sav` | 序章后进入第 1 章地图、教程要求选 Sain 处 |
| 第 1 章攻击前检查点 | `saves/states/ch1_01_sain_attack_menu.sav` / `ch1_01_lyn_attack_menu.sav` | Sain / Lyn 攻击前的行动菜单 |
| 首杀后检查点 | `saves/states/ch1_01_after_first_kill.sav` | Lyn 击破中央山贼后（之后教程又让 Sain 再动） |
| 最新游戏内存档 | `saves/gba/FE7.sav` | **2026-12-17 06:58:21 更新**；第 3 章通关/第 4 章开场存档（32768 字节）；未读到槽位内的章节/用时文本 |
| 游戏内存档备份 | `saves/gba/FE7_ch3_clear.sav` / `FE7_ch4_start.sav` | 第 3 章通关（=第 4 章开场）存档的复制备份 |
| 游戏内存档旧备份 | `saves/gba/FE7_ch2_clear.sav` | 第 2 章通关存档的复制备份（保留） |
| 游戏内存档旧备份 | `saves/gba/FE7_ch1_clear.sav` | 第 1 章通关存档的复制备份（保留） |
| 游戏内存档旧备份 | `saves/gba/FE7_ch1_start.sav` | 第 1 章开场时存档的复制备份（保留） |
| 第 1 章开场检查点 | `saves/states/ch1_01_opening.sav` | 第 1 章开场「Mark! Over here!」处 |
| 序章结束检查点 | `saves/states/after_prologue_good_morning.sav` | 序章结束后、清晨对话「Good morning, Mark!」处 |
| 序章压制前检查点 | `saves/states/prologue_before_seize.sav` | 击败 Batta 后、Seize 前 |
| 序章第 2 回合检查点 | `saves/states/prologue_after_heal.sav` | 使用伤药后、迎战 Batta 前；优化前留下的恢复点 |

> 注意：第 1 章开场时的 `FE7.sav` 槽位标签曾显示「Prologue: A Girl from the Plains」；**通关后的存档界面明确显示 `Ch.1: Footsteps of Fate`、时间 `3:15.39`**。以后以实际加载后的场景为准；若要从头重玩，需要新开档而不是覆盖这一通关档。

## 已完成章节摘要

### Prologue: A Girl from the Plains

- 我方：Lyn（唯一出战）；无人员损失。
- 敌人：普通山贼 ×1、Batta the Beast ×1；均被击败。
- 我方回合：3（按操作与回合切换计数，画面无常驻回合号）。
- 关键事件：Lyn 初战山贼，受反击降到 6/16 HP；从数值反推第二剑为 3% 会心补刀。随后用伤药回满，击败 Batta，升级（确认最大 HP 16→17，其余成长未知），最后 Seize 门格。
- 战报：`reports/prologue.html` / `reports/prologue.md`。
- 日记：`journal/2026-12-16.md`。

## 第 1 章完成情况

（全部完成 ✅）通关存档、10 张高亮、`highlights.json`、`reports/chapter1.md`、`reports/chapter1.html`、`journal/2026-12-17.md` 补记、首页与 README、角色/机制/教训/截图索引已更新。

## 第 2 章完成情况

（全部完成 ✅）通关存档（`FE7.sav` 03:25:30，副本 `FE7_ch2_clear.sav`）、10 张高亮 + `highlights.json`、`reports/chapter2.md`、`reports/chapter2.html`、日记续记、首页/README、角色/机制/教训/截图索引已更新；8 场 `ch2_*` 战斗/打墙 event 帧已录。

## 第 2 章摘要（Sword of Spirits）

- **剧情**：Lyn 想去祭坛；Glass 逼老祭司交出 Mani Katti，被圣剑拒绝后扬言拆坛。三户民家指路；胜后 Mani Katti 认 Lyn 为主。Castle Caelin：Lundgren 承认在给兄长下毒。之后旁白提到 Taliver 山贼与 Lyn 西行 Lycia。
- **我方**：Lyn（18/18→10/18，Mani Katti 持有者）；Sain（19→15→12→6/19，Iron lance 命中裂墙两次、对 Glass 11 伤害）；Kent（20/20 全程，Lv.2 EXP20；Str 6/Skill 7/Spd 7/Luck 2/Def 5/Res 1）。
- **敌方**：初始 6 名 = Glass（HP20，Iron sword，Throne DEF2/AVO20）+ 5 山贼；击破 Glass + 3 山贼；2 山贼未击破。
- **关键**：裂墙 (135.5,54)，Wall HP30，Sain 从 (119.5,54) 两次 Iron lance 15×2 破开；Glass 先被 Sain 打成 9 HP，再由 Lyn 的 6×2 收掉；Turn8 Lyn 到 throne (183.5,22) 选 **Seize**。
- **时间线**：Turn1 三户民家/要塞教程；Turn2 接敌站位；Turn3 Lyn 杀 11 HP 山贼；Turn4 Sain/Kent 各杀一山贼；Turn5 Kent 升级、Sain 打墙 30→15；Turn6 墙破、Lyn/Kent 进殿；Turn7 Sain 11 伤害 + Lyn 补刀；Turn8 Seize。
- **战报**：`reports/chapter2.html` / `reports/chapter2.md`；高亮 `screenshots/highlights/chapter2/`；日记 `journal/2026-12-17.md` 续记。
- **待确认/未知**：Kent 逐项成长；Glass 掉落物（攻略称 Vulnerary，未在物品栏核对）；部分逐剑伤害/剩余 HP；2 名未击破山贼的最终 HP。

## 第 3 章完成情况

（全部完成 ✅）通关存档 `FE7.sav` 06:58:21（副本 `FE7_ch3_clear.sav` / `FE7_ch4_start.sav`）、10 张高亮 + `highlights.json`、`reports/chapter3.md`、`reports/chapter3.html`、日记续记、首页/README、角色/机制/教训/截图索引更新；`ch3_*` 战斗 event 共 14 场（含 4 箭击破 Migal）。已进入第 4 章开场教学并将检查点存为 `ch4_01_tutorial.sav`。

## 第 3 章摘要（Band of Mercenaries）

- **剧情**：Taliver 山贼夜袭毁村；Lyn 一行遇 Florina 与 Migal 一伙；下村 Wil 加入，北村 2000G；Migal 死前称 Ganelon 山贼不会罢休；长结尾后转第 4 章开场（堡垒/教学）。
- **我方**：Lyn 16/19（Lv.5；Turn2 杀弓兵后 18/19、Lv5 EXP7；Turn4 敌回合被打到 6/19，Turn5 喝药回 16）；Wil 18/20（Iron bow 初始45；本章6次攻击；最后一箭前显示40，射完未再读应为39；4 箭杀 Migal）；Sain 19/20（Lv.2 EXP3；HP 19→20；Str9/Skill4/Spd6/Luck4/Def7/Res0）；Kent 18/20；Florina 17/17（Slim lance 30→29；杀 1 名山贼；两村访问）。0 损失。
- **敌方**：初始 9（3 斧 Brigand、3 剑 Mercenary、2 弓 Archer、Boss Migal HP25/Steel axe）；按顺序击破：剑 (Wil+Florina) → 弓 (Wil+Lyn) → 斧 (Lyn) → 斧 (Lyn) → 剑 (Turn4 敌回合，Left5→4) → 弓 (Sain 9+Sain 9) → 斧 (Sain 12) → 剑 (Lyn Mani Katti 11×2) → Migal (Wil Mt7/Hit92 ×4, 25→18→11→4→0)。`Left 9→0`。
- **关键**：Migal 在废墟上方，Lyn/Sain/Kent 的地面格走不到他身边；Wil 站 (215.5,38) Ruins 以 2 格弓无反击磨死。Florina 对斧兵预测 (Mt5×2/Hit77 对 HP21/Mt9/Hit67) 因会死而取消攻击。Lyn 6 HP 先喝药。
- **战报**：`reports/chapter3.html` / `reports/chapter3.md`；高亮 `screenshots/highlights/chapter3/`；日记 `journal/2026-12-17.md` 续记。
- **待确认/未知**：游戏内章节总用时与完整结算画面；Sain 的升级逐项加点；Migal 除 HP25/Steel axe 外的完整面板；Chapter 3 结尾对话全文；Armory 价格/资金总数；Turn4 敌回合是哪名持剑山贼倒下（推断）。

## 第 4 章摘要（In Occupation's Shadow，已通关）

- **目标/结果**：**Protect Natalie for 7 turns**。HUD `Protect`、`Turn 1/7` … `Last Turn`；撑过第 7 回合敌方阶段后山贼撤退（“Curses! They're not human!” → “Retreat! Pull back!”）。**不是**击破 Boss，也没有 Left 计数。最终路线 **0 损失**；全员存活，Natalie 存活。
- **新同伴**：**Dorcas**（Fighter，HP30/30，Handaxe / Iron axe / Vulnerary）；第 2 回合 Lyn 走到相邻格选 **Talk** 后加入；他说“I'd like to fight for you. You helped my wife… I owe you.”。
- **关键布防**：正门是**两格宽**——Kent 站 `(87.5,102)`、Sain 站 `(103.5,102)`，两格同时堵住；Wil 站左侧内墙 `(71.5,54)`，Turn 3 移到 `(103.5,86)` 用 Iron bow 从上方射 9 HP 山贼（Hit90，无反击，击破）；Florina 留中央 `(135.5,54)`；Lyn 守东门 `(167.5,38)`，Dorcas 加入后守东门旁。
- **最后回合**：Turn 7（Last Turn）Lyn 喝药 14→20；**Florina 飞到 `(119.5,38)`**——Natalie 房间下方唯一入口——Wait；其余人不动，地图菜单 End。Florina 堵门后 Natalie 不再可被山贼近战到。
- **最终全员（第 7 回合敌方阶段前，`ch4_13_final_party_list.png`）**：Dorcas Lv3 EXP91 HP30/30；Wil Lv3 EXP95 HP15/21；Kent Lv4 EXP11 HP7/21；Sain Lv3 EXP55 HP19/20；Lyn Lv6 EXP15 HP20/20；Florina Lv1 EXP30 HP17/17。
- **伤药 4 次**：Sain（Turn3 11→20）、Kent（Turn6 9→19）、Dorcas（Turn6 20→30）、Lyn（Turn7 14→20）。Lyn 与 Kent 在 Turn6 期间升级（Lv6/Lv4）；升级画面与逐项加点未采集。
- **失败与重试**：第一次未封正门 → Natalie 被杀的 Game Over；第二次只堵 `(103.5,102)`、漏掉 `(87.5,102)` → 再次 Game Over；中途还有一次 Florina 留在左墙 `(71.5,38)` 被弓手/山贼打到 7 HP 后阵亡的读档。最终路线才用 Kent+Sain 并排封两格正门并让 Florina 留中央。失败尝试不计入战绩。
- **战报/高亮**：`reports/chapter4.html` / `reports/chapter4.md`；`screenshots/highlights/chapter4/`（14 张 + `highlights.json`）；日记 `journal/2026-12-17.md` 续记（11:49）。
- **存档**：`FE7.sav` 于 **2026-12-17 11:43:19** 更新（32,768 字节）；副本 `FE7_ch4_clear.sav`、`FE7_ch5_start.sav`；SHA-256 `74E9F7633A26181ABB9759F00B89866F53CDD76639117D5A44E90849F110A47E`。存档画面：`Ch. 4: In Occupation's Shadow`，`PLAY TIME 11:30.41`。
- **当前**：游戏停在 **Chapter 5 开场对白**（OCR：`The next morning comes too quickly.`）；检查点 `saves/states/ch4_37_ch4clear_ch5opening.sav`。尚未继续阅读第 5 章。
- **待确认/未知**：第 4 章单章用时；最终敌方阶段后的逐人 HP（仅确认全员存活/Natalie 存活）；Lyn/Kent 升级逐项加点；Boss Carjiga 的完整面板与是否被击破；全图敌人总数；早期失败尝试的完整逐回合记录。

## 冒险时间线

- 2026-12-16 23:22：开始检查环境、下载 mGBA 0.10.5、构建 Lua 桥。
- 2026-12-16 23:30–23:44：完成序章开场、对话与教学阅读；首战；伤药。
- 2026-12-16 23:44–23:57：击败 Batta、升级、Seize；序章通关；保存 `prologue_after_heal.sav` 等。
- 2026-12-16 23:57–2026-12-17 00:06：按用户要求进行系统性交互优化（OCR、光标检测、高级接口、指标）。
- 2026-12-17 00:06–00:11：用新接口推进序章收尾，确认序章通关并保存；进入第 1 章开场。
- 2026-12-17 00:12–00:17：读完第 1 章开场叙事；游戏内存档；到达「Mark! Over here!」；整理序章战报、日记与记忆。
- 2026-12-17 00:17–00:28：第 1 章开场对白（Bulgar、Sain 搭讪、Kent 制止、山贼追杀）与教学；进入第 1 章地图（Left 5）。
- 2026-12-17 00:29–00:34：Sain 首次攻击：Iron lance 对山贼 miss，被反击命中，Sain 19→13 HP；事件帧采集器成功录下 391 个唯一帧（后精简为唯一帧集）。
- 2026-12-17 00:34–00:38：Kent 用 Iron sword 攻击（预测伤害 9），自己未受伤（20/20）；Lyn 接棒用 Iron sword 出手击败该山贼（`Left 5→4`），Lyn 17/17。逐剑伤害未单独核对，仅确认战果与 HP。
- 2026-12-17 00:38–00:46：教程讲解武器相克与森林地形；Sain 换用 Iron sword 从下方攻击林中山贼，再次 miss；教程进入地形篇并要求“Select Kent”。保存中盘检查点。
- 2026-12-17 00:47–01:03：继续教程；卡在 Lyn 的高亮森林格（试错多格、光标假阳性），查脚本与攻略后逐格尝试，最终把 Lyn 移到 (87.5, 70) 森林并通过。
- 2026-12-17 01:03–01:12：交易教程（Sain 得到 2 用伤药并用至 19/19）、move again/Wait、任务目标教学；教程结束。
- 2026-12-17 01:12–01:22：自由控制；Kent 击破南侧残血山贼（Left 4→3），Lyn 击破北侧山贼（Left 3→2）；第 4 回合向东推进。
- 2026-12-17 01:22–01:30：第 5 回合 Sain/Kent 进森林、Lyn 前压；山贼攻击 Lyn，Lyn 升级（最大 HP 17→18，HUD 17/18），山贼剩 5 HP；第 6 回合 Lyn 收掉，Left 2→1；Sain/Kent 就位。
- 2026-12-17 01:30–01:35：第 7 回合 Lyn 对 Zugu 预测（Zugu 23 HP/Mt 11/Hit 38；Lyn 17 HP/Mt 8×2/Hit 100/Crit 3）并击破；Zugu 败北台词、Lyn “That's the last of them!”；第 1 章通关（Left 0，0 损失）。
- 2026-12-17 01:35–01:45：读完 65 页结尾对白（Caelin、Madelyn、Lundgren 真相）；到达通关存档界面（Ch.1，3:15.39）；选择 Save 写入 `FE7.sav`；进入 Chapter 2 开场旁白。
- 2026-12-17 01:45–01:55：整理第 1 章高亮、`highlights.json`、`reports/chapter1.md/html`，更新日记/记忆/首页；保存 `ch1_08_saved_ch2_intro.sav`。
- 2026-12-17 01:55–02:21：Chapter 2 开场/祭坛剧情；完成三户民家（Lyn/Sain/Kent）与要塞教程；首个自由回合（Turn2）站位接敌。
- 2026-12-17 02:21–02:36：Turn3–4 击破三名山贼（Lyn 杀 11 HP；Sain 杀 9 HP；Kent 打残楼梯山贼）；`wait-player` 首次成功（6.25s）。
- 2026-12-17 02:36–02:46：Turn5–6 Kent 击破森林山贼并升级 Lv.2；Sain 找到裂墙 (135.5,54) 两枪破开；Lyn/Kent 进殿；`wait-player` 1.73s/10.46s/11.76s。
- 2026-12-17 02:46–02:57：Turn7 Sain 对 Glass 11、Lyn 6×2 补刀；Glass 败北；道具掉落教学；敌回合 Sain 被守卫打到 6/19。
- 2026-12-17 02:57–03:25：读完 Mani Katti / Caelin / Taliver 结尾；Turn8 Lyn 到王座 Seize（OCR 漏 Seize 插曲）；Save 槽位 1：Ch.2 7:35.19，03:25:30 写入 `FE7.sav`；`wait-player` 12.89s。
- 2026-12-17 03:25–03:33：备份 `FE7_ch2_clear.sav`；Chapter 3 标题卡；保存 `ch2_11_ch3_title.sav`。
- 2026-12-17 03:33–03:40：第 2 章 10 张高亮、`highlights.json`、`reports/chapter2.md/html`、日记续记与记忆/首页整理完成；链接校验 217 links missing 0。
- 2026-12-17 03:40–03:43：Chapter 3 标题卡已过；读开场对白 9 页（Taliver 山、被毁村庄、夜袭、幸存者不到十人、“Lyndis”）；当前停在小气泡（OCR `111`）；保存 `ch3_01_opening_after_read.sav`，更新状态与恢复手册。
- 2026-12-17 03:45–04:16：读完 Chapter 3 长开场（约 60+ 页；Florina 登场、Migal 一伙、Lyn 一行出手）；进入地图：Defeat enemy、Left 9。
- 2026-12-17 04:16–04:35：Lyn 访问下村 → Wil 入队；Wil 弓射北侧持剑山贼（16→7）；Florina 飞至 (71.5,70) 击破之（Left 9→8）；Sain/Kent 推进；教学结束。
- 2026-12-17 04:35–04:48：Turn 2 开始；弓兵摸到南侧射伤 Kent（20→18）；Wil 与弓兵对射（Wil 18/20，弓兵 HP9），Lyn 用 Mani Katti 击破弓兵（Left 8→7；Lyn Lv.5 EXP7、HP18/19）。
- 2026-12-17 04:48–05:02：Florina 访问北村获 2000G + 武器耐久教学；Sain 移到 (103.5,102)、Kent 在 (71.5,118)；Turn 2 结束，Turn 3 开始；保存 `ch3_07_turn3_start.sav`，更新状态与记忆。
- 2026-12-17 05:05–05:30：Turn 3–4：Lyn 用 Mani Katti 连续击破两名 20 HP 斧兵（Left 7→6→5）；Sain/Kent/Wil/Florina 向东推进；Turn 4 敌方回合 Lyn 被打到 6/19，同时 Left 5→4。
- 2026-12-17 05:30–05:50：Turn 5：Lyn 喝 Vulnerary 6→16；Sain 以 Iron sword 打弓兵 9（18→9）。Turn 6：Sain 收弓兵并升 Lv.2 EXP3，HP19/20；Left 4→3。取消 Florina 对斧兵的冒险攻击。
- 2026-12-17 05:50–06:20：Turn 7–9：Clearing 斧兵 (Sain 12 伤害，Left3→2) 与右侧剑士 (Lyn Mani Katti 11×2，Left2→1)；Wil 到 (215.5,38) Ruins；只剩 Migal HP25。
- 2026-12-17 06:20–06:40：Turn 10–13：Wil 四箭 25→18→11→4→0，Migal 倒下；Chapter 3 通关。`FE7.sav` 06:58:21 更新（32768 字节），复制 `FE7_ch3_clear.sav` / `FE7_ch4_start.sav`；长结尾后进入第 4 章开场教学（堡垒地图），保存 `ch4_01_tutorial.sav`。
- 2026-12-17 06:40–07:10：第 3 章 10 张高亮 + `highlights.json`、`reports/chapter3.md/html`、日记/角色/机制/教训/恢复记录/首页/README 更新。
- 2026-12-17 07:10–11:43：第 4 章（In Occupation's Shadow）教学与多次读档重试；最终用 Kent `(87.5,102)` + Sain `(103.5,102)` 封住两格正门，Wil 左侧射箭、Florina 中央机动；Turn 7 让 Florina 守 Natalie 房门，撑过 7 回合后山贼撤退。存档画面 `Ch. 4: In Occupation's Shadow`、`PLAY TIME 11:30.41`；`FE7.sav` 11:43:19 更新（32768 字节），复制 `FE7_ch4_clear.sav` / `FE7_ch5_start.sav`。进入 Chapter 5 开场对白。
- 2026-12-17 11:43–11:55：第 4 章 14 张高亮 + `highlights.json`、`reports/chapter4.md/html`、日记续记（11:49）、角色/机制/教训/截图索引/恢复手册/首页/README/运行状态更新；备份 `saves/backups/20261217-1155-ch4clear-final/`。
- 2026-12-17 11:55–13:31：第 5 章（Beyond the Borders）教学（Lyn→Serra Talk；Serra Heal Erk 10→17；Erk Fire 收 2 HP 弓兵）；7 个玩家回合击破 6 名山贼 + Boss Bug（HP29、Steel axe）；Turn 6 曾让 Florina 对 9 HP Boss 冒险攻击（Hit74 失手，被反击到 1 HP），读回 `ch5_08_turn6_start.sav` 重排，由 Sain Mt9/Hit100 在 Turn 7 收尾。`FE7.sav` 13:31:16 更新（32768 字节），复制 `FE7_ch5_clear.sav` / `FE7_ch6_start.sav`。进入 Chapter 6 开场旁白。

## 第 5 章摘要（Beyond the Borders，已通关）

- **目标/结果**：`Defeat enemy`，`Left 7→0`；**7 个玩家回合**；最终路线 **0 损失**。Boss **Bug**（HP29/29、Steel axe、Plain）在 Turn 7 被 Sain 的 Iron sword（Mt9 / Hit100）击破。
- **新同伴**：**Serra**（Cleric，Lv1，HP17/17，Heal；不能装备武器）与 **Erk**（Mage，Lv1，HP17/17，Fire 40 次；初始 HP10/17，被 Serra 治疗到 17/17）。第 1 回合 Lyn 到 (87.5,102) 与 Serra（在 (103.5,102)）Talk，两人一起加入。
- **教学**：Serra 用 Heal 治疗 Erk 10→17；Erk 用 Fire 从 2 格外击破 2 HP 的 Iron bow 弓兵（Left7→6）；之后讲解 R 键/单位列表、魔法可近可远、法师低 HP/低防御，以及“靠近弓手上方 1 格攻击”。第 1 回合仍有教程引导；完成后可自由行动。
- **Turn 1 敌方阶段**：一名山贼在攻击时被反击击破（Left6→5；未逐帧确认具体是谁的反击）；我方无人掉血。Turn 2 开始全员满血。
- **击破顺序**：Turn1 Erk 击破 2 HP 弓兵（Left7→6）；Turn1 敌阶段 1 名山贼被反击击破（Left6→5）；Turn2 Lyn（Mani Katti 18 伤害，19→1）+ Florina 收掉 19 HP Iron sword 剑士（Left5→4）；Turn3 Sain 把山顶 20 HP Iron axe 山贼（C）打到 10，敌阶段其反击被 Sain 击破（Left4→3）；Turn4 Sain 11 + Kent 7 把 20 HP Iron bow 弓手 D 打到 2，Florina 收掉（Left3→2）；Turn5 Erk Fire 19→9，Lyn Mani Katti 击破 19 HP Iron sword 敌人 E（Left2→1）；Turn7 Sain 击破 Boss Bug（Left1→0）。
- **Boss 数据与最后一击**：Bug HP29/29、Steel axe；Turn5 Dorcas Handaxe（Mt6/Hit62）命中 →23；Turn6 Sain Iron sword（Mt9/Hit100）后，Dorcas Handaxe（Mt6/Hit64）命中 →9；Turn7 Sain 对 9 HP Bug：Sain HP19、Mt9、Hit100、Crit1；Boss Mt8、Hit19、Crit0。Sain 命中，Bug 倒下（“Blaaaaah. Scum. You're all scu...”）。
- **Boss 前的读档**：Turn6 曾让 Florina 从 (231.5,118) 飞到 (215.5,150) 用 Slim lance 攻击 9 HP Boss（Mt9/Hit74，Boss Mt16/Hit63）；**74% 失手**，被反击 17→1 HP。立即读回 `ch5_08_turn6_start.sav`，让 Florina 留 (231.5,118) Wait；Sain/Dorcas 照常削到 9，Boss 敌阶段攻击 Sain 未中；Turn7 Sain 必中收尾。此读档不计入最终战绩。
- **Turn 5 单位列表读数**：Lyn Lv6 EXP37 HP20/20；Dorcas Lv3 EXP93 HP24/30；Wil Lv3 EXP95 HP21/21；Serra Lv1 EXP11 HP17/17；Erk Lv1 EXP31 HP17/17；Kent Lv4 EXP61 HP21/21；Sain Lv4 EXP24 HP19/21；Florina Lv1 EXP93 HP17/17。Sain 在第 3–4 章之间升到 Lv4（升级画面/加点未采集）；最终通关后的逐人面板未再次读取。
- **故事要点**：Serra/Erk 在边境被山贼纠缠，Erk 已受伤；Lyn 一行出手相救，二人加入。Erk 称 Serra 是“雇主”；Serra 自称“I'm Serra. I serve House Ositia.”。结尾 Serra/Erk 感谢并告别；Sain 搭讪 Serra，Serra 得知 Lyn 是 Caelin 侯爵的孙女后决定加入；另一边 Lord Lundgren 得知 Lyn 越过边境，命令“Hold nothing back! Do anything to finish this now!”并吩咐把毒药加倍，“Once the girl is gone, Caelin is mine.”。
- **存档**：`Ch. 5: Beyond the Borders`，`PLAY TIME 13:16.01`；`FE7.sav` **13:31:16** 更新（32768 字节），副本 `FE7_ch5_clear.sav` / `FE7_ch6_start.sav`；SHA-256 `D7839DB893510F9151E9F75B5817FA7D912A5B87F44D964C90ED65D20F70EE51`。检查点 `ch5_10_ch5clear_ch6opening.sav`；`ch5_09_turn7_start.sav`、`ch5_08_turn6_start.sav`、`ch5_07_turn5_start.sav` 保留。
- **当前**：停在 **Chapter 6: Blood of Pride 开场旁白**（OCR 片段“At long last, Lyn arrives in the land...”），尚未继续阅读。
- **待确认/未知**：第 5 章单章用时；通关后的逐人最终面板（仅有 Turn5 列表）；Sain 的升级加点；Turn1 敌阶段被反击击破的山贼具体由谁反击；全图敌人总数（按 Left 7 和画面清点记录）；早期失败尝试/读档的完整逐回合记录。


## 第 6 章摘要（Blood of Pride，已通关）

- **目标/结果**：`Hit switches`（3 个蓝色踏板各 Wait 一次）；**11 个玩家回合**（含教学）；**0 损失**，10 人全员存活；通关后全员满血。
- **新同伴**：**Rath**（Nomad，Lv7→Lv8，HP25→26，Short bow + Vulnerary；开场自动加入）· **Matthew**（Thief Lv2，HP18/18，Iron sword + Lockpick；Lyn 访问北边红顶屋后加入）。
- **三块踏板（世界坐标）**：① col8,row1 — Turn 1 Rath Wait；② col16,row7 — Turn 8 Florina 飞上 Wait；③ col12,row1 — Turn 11 Rath Wait（Boss Bool 原本站的格）。
- **Boss Bool**：Knight Lv5，HP26/26、Steel lance、DEF10、RES0、MOV4；Turn 8 Rath Short bow 6 → 20；Turn 9 12 → 8；Turn 10 6×2 → 0（Rath 在 (13,2)，两格外，Bool 无反击）。Rath 升至 Lv8，HP26/26，EXP13。
- **敌方 7 人全部击破**：两名 Bandit 佣兵（其中一名 Turn 2 由 Erk Fire → Wil miss → Sain 收掉；另一名前期被击破，具体过程未逐帧记录）；Armorslayer 房守卫（Turn 4 Rath Short bow 两箭）；南门下方守军（Turn 7 Kent Iron lance Mt10×2，Kent 16/21）；第二踏板守卫（Turn 8 Sain Iron sword Mt15×2，Sain 18/21）；弓手（Turn 8 敌阶段攻击 Rath，被反击击破，Rath 23/26）；Bool。
- **道具**：Angelic Robe（Turn 2 宝箱，未使用）；Armorslayer（Turn 8 宝箱，未使用）；Door Key ×2（Kent 村庄、Matthew Steal；Kent 用一把开南门）；两把钥匙的另一把在 Matthew 处。
- **关键**：南门在 (16,9)，门前 (16,10) 有守军；第二踏板在 (16,7)；右上 Armorslayer 房不是第二踏板房（Turn 4 误开，但拿到可选武器）。Turn 8 Kent 用 Door Key 开南门；Sain 穿过 Kent 清掉踏板守卫；Florina 从 (15,11) 飞过墙到 (16,7) Wait；Matthew 开 Armorslayer 宝箱；Rath 到 (13,2) 射 Bool。
- **坐标教训**：光标/截图是屏幕坐标；用 `ch6_map_reference.png` 模板匹配求镜头偏移（16px 步长），世界坐标 = 屏幕坐标 + 偏移；Turn 6 起点 (16,0)，下移后 (48,48)。`ch6_map_grid.png` 已带列/行网格。
- **桥接修复**：`fe7ctl.py` 关闭前发 `bye`，`fe7_bridge.lua` 收到后关闭并移除客户端；修复前 8765 端口 41 条 CLOSE_WAIT、mGBA 35.5 fps，修复后 0 条 CLOSE_WAIT、60.6 fps。
- **存档**：`Ch. 6: Blood of Pride`，`PLAY TIME 16:13.30`；`FE7.sav` **2026-12-17 19:02:21** 更新（32768 字节）；副本 `FE7_ch6_clear.sav` / `FE7_ch7_start.sav`；SHA-256 `6E61E1BC8D324B2A71064D734624C46F829797C3DDF25BCAA9BDEDB5AA1821D3`。检查点 `ch6_33_turn11_start.sav`、`ch6_31_bool_defeated.sav`、`ch6_26_second_trigger_done.sav`、`ch6_25_turn8_start.sav`。
- **最终队伍**：Lyn Lv6 EXP54 HP20/20；Sain Lv5 EXP68 HP21/21；Kent Lv4 EXP80 HP21/21；Florina Lv1 EXP93 HP17/17；Wil Lv4 EXP19 HP22/22；Dorcas Lv4 EXP17 HP30/30；Erk Lv1 EXP61 HP17/17；Serra Lv1 EXP11 HP17/17；Rath Lv8 EXP13 HP26/26；Matthew Lv2 EXP25 HP18/18。
- **当前**：Chapter 7: Siblings Abroad 待启程；`FE7.sav` 已是第 6 章通关存档。
- **待确认/未知**：第 6 章单章用时；第二名称 Bandit 的具体击破过程；Turn 8 后段/最终回合的逐帧经验值（仅记录 Rath EXP 41→50→Lv8 EXP13）；Angelic Robe/Armorslayer 的实际使用者尚未决定。

- 2026-12-17 13:55–19:02：第 6 章（Blood of Pride）从开场旁白推进至通关：Matthew 加入；三块踏板（Rath/Florina/Rath）；Kent 用 Door Key 开南门，Sain 清踏板守卫；Rath Short bow 三回合击破 Bool；11 个玩家回合、0 损失。中途修复 Lua 桥 CLOSE_WAIT 累积导致的掉帧（35.5→60.6 fps）。`FE7.sav` 19:02:21 更新，复制 `FE7_ch6_clear.sav` / `FE7_ch7_start.sav`。第 6 章 16 张高亮、`highlights.json`、`reports/chapter6.md/html` 已生成。

## 第 7 章进行中摘要（Siblings Abroad，Turn 5 中途）

- **目标**：Defeat Heintz。**必须在 15 回合内通关**才能解锁外传 Chapter 7x: The Black Shadow；当前已完整结束 Turn 1–4，Turn 5 中途。
- **新单位/剧情**：Ninian 被 Black Fang 绑架，弟弟 **Nils** 向 Lyn 求助；**Lucius**（Elimine 的 Monk）主动加入；Nils 是 Bard（Play 让我方再动一次），Lucius 是 Monk（Light 魔法克 Shaman 的 Dark 魔法）。已读完 Chapter 7 开场/教学对白（`logs/dialogue/ch7_opening_a.txt`、`ch7_tutorial.txt`、`ch7_nils_tutorial*.txt`、`ch7_nils_play.txt`）。
- **部队**：出战 8 人为 Lyn/Sain/Kent/Florina/Wil/Dorcas/Erk/Serra（Rath、Matthew 教练席，255）。Nils、Lucius 自动加入。初始 11 名敌人；Boss Heintz 在 (7,10) 固定不动，Slots 位于 `0x0202CEC0`（比 0x11B8 的普通敌人早 0x48*1，之前扫描 0x11B8 起漏掉了 Boss；`0x0202BD50+0x1170`）。
- **Turn 1**：Lucius 对 (5,5) Shaman 用 Lightning（Mt10/Hit100/Crit8，命中一次 → 22→12，被反击 2，HP18→16），Nils 为 Lucius 演奏（Play）让他再动，Lucius 再攻击（10×2）击破 Shaman。之后 Florina 飞到 (10,3) 探路；其余人推进/待机；Walk 结束 Turn1。敌方阶段 Archer 从 (10,1) 射 Florina（17→6/17）。
- **Turn 2**：Kent 从 (10,2) 以 Iron sword 对 (11,2) Archer 7×2（Hit69）→ 4 HP；Sain 从 (11,1) 移 (11,1) 邻接，切换目标到 Iron bow 的 Archer，以 Iron sword 击杀（EXP+?；Sain 之后升级）。Florina 撤退到 (4,2)；Serra 无法穿过山脊治疗；Nils 无法 Play（未行动的我方不能被 Play；需正交相邻且已行动）。
- **Turn 3**：Kent 从 (10,2) 攻击 (11,2) 的 13 HP Brigand lv2（Iron sword Mt8/Hit80）：命中 8 → 5 HP，被反击 6 → Kent 21→?；**Kent 升 Lv5 HP22 EXP7**。Sain 从 (11,1) 对 5 HP Brigand 以 Iron sword（Mt13/Hit100）收掉 → **Sain 升 Lv6 EXP5，HP21/21**。Erk 从 (8,3) 移到 (9,2) Wait。Turn3 后段因误触地图菜单的 End，直接进入敌方阶段：Merc (13,2?) 攻击 Kent（Kent 19/22），被 Kent 反击至 11 HP；Turn4 开始。
- **Turn 4**：Sain 以 Iron sword Mt12/Hit57 击杀 (11,2) 的 11 HP Merc（EXP→18）；Kent 从 (10,2) 移到 (12,2)，以 Iron sword（Mt10/Hit100）攻击 (13,2) 的 20 HP Brigand → 10 HP，被反击 5 → Kent 14/22（EXP→25）；Erk 从 (9,2) 移到 (11,2)，用 Fire（Mt10/Hit93，2 格无反击）击杀 10 HP Brigand → EXP→91。Lyn 移到 (8,3)，Dorcas 移到 (8,2)；其余待机/未动。End Turn4；敌方阶段无伤。
- **Turn 5（进行中）**：Kent 从 (12,2) 移到桥头 **(13,5)** Wait；Sain 从 (11,1) 移到 **(13,4)** Wait；Erk 尝试到 (12,4) 失败（山），仍未行动；其余未动。已保存 `ch7_12_turn5_mid.sav`（Turn 5 中途，未结束回合）。
- **剩余敌人**：Merc (13,7) HP18；Shaman (12,12) HP22；Brigand (18,6) HP20；Mage (14,8) HP16；Shaman (5,11) HP22；Boss Heintz (7,10) HP22。我方 HP：Kent 14/22、Florina 6/17、Lucius 16/18，其余满/接近满。
- **下一回合计划**：Turn 5 余下可让 Lyn/Dorcas/Erk 靠近桥、Serra 跟上；Turn 6 过桥清 Merc/Mage，沿东侧南下至 (10,9) 桥，再向西到城堡 (7,10) 打 Heintz；Lucius 对 Heintz 有 Light 克制（每次约 7），但需先解决路上敌人；15 回合限制还剩约 10 回合。
- **工具**：`tools/tmp/where.py` 自动读取 status + 模板匹配，打印光标世界坐标；`fe7game.py cursor-move --dx/--dy` 以世界坐标相对移动（会处理镜头滚动）；`fe7ctl.py read 0x02000000 0x10000` 每次最多 64KB，Boss slot 在 0x0202CEC0（`tools/tmp/iwram_*.bin` 中有内存快照）。`screenshots/observations/ch7_map_grid.png`（20×14）、`ch7_map_reference.png`、`ch7_castle_zoom.png`、`ch7_river_zoom.png` 为地图参考。

---

## Chapter 8 通关补记（2026-12-18 02:11）

- **Chapter 8: Vortex of Strategy — CLEAR**：Defeat enemy，**Turn 43**，8 人存活（Kent 阵亡），PLAY TIME **23:50.15**。
- 最终手：**Erk 的 Fire**（Mt10×2 / Hit98，Boss 无法反击）先在 Turn 41 从 (11,14) 对 (12,15) 的 Boss Yogi 打出 20（HP25→5）；Boss 逃到 (14,17)，Turn 43 Erk 从 (13,16) 再 Fire 收尾（Left 1→0）。
- **Lyn 的 Mani Katti 对 Axereaver Yogi 只有 1×2**（Boss Mt14/Hit23），6 HP 的 Lyn 不能硬拼；**Florina 的 Slim lance 对 Boss 是 0 伤害**。
- 路线要点：桥 (8,14) 不能直接向东，需 **向北** `(8,14)→(8,13)→(9,12)→(10,12)`；Serra 由 `(3,3)→(2,5)→(2,8)` 南下；(1,5) 是 Cliff。
- 真实存档：`saves/gba/FE7.sav`（2026-12-18 02:11:17，32768 B）；副本 `saves/gba/FE7_ch8_clear.sav`；下一章准备画面：`saves/states/ch9_01_preparations.sav`（Chapter 9: A Grim Reunion，目标 Seize gate）。
- 过关时存活：Lyn HP6/20、Sain HP9/22、Florina HP18/18、Wil HP22/22、Dorcas HP30/31、Erk HP1/18、Serra HP7/17、Rath HP3/26；Kent 阵亡（Turn 2 被两名 Cavalier 集火）。
- 相关文件：`reports/chapter8.md`、`reports/chapter8.html`、`screenshots/highlights/chapter8/`（8 图 + highlights.json）、`journal/2026-12-18.md`。

---

## Chapter 8 无损重打结果（2026-12-18 16:30，最终采用）

- **Chapter 8: Vortex of Strategy — CLEAR WITH 9/9 ALIVE**：Turn 36，Left 2→1→0。九人：Lyn、Sain、Kent、Florina、Wil、Dorcas、Erk、Serra、Rath，全部存活（Kent 也在）。
- **天意的大手发动了时间魔法：3 次读档重排**：
  1. Turn 2 起点（`ch8_09_turn2_start.sav`）：旧线 Kent 被两名 Cavalier 集火阵亡 → 重排 Kent 退 (5,2) Forest、Serra 退 (2,2)，九人进入 Turn 3。
  2. Turn 5 起点（`ch8r_09_turn5_start.sav`）：Serra 留在 (3,6) 治疗后阵亡 → 重排 Serra 退 (2,3)，Turn 6 起点 9/9 存活。
  3. Turn 14 起点（`ch8r_33_turn14_start.sav`）：Sain 的 Iron lance 对 4 HP 敌人 Hit47 落空，被反到 4 HP，Dorcas 只剩 8 HP → 重排 Dorcas 喝 Vulnerary 8→18/31，Sain 退 (8,12)；敌方阶段无人倒下。
- **最终手**：Turn 35→36 敌方阶段 Lyn 在 (12,12) 被最后 Knight 的 Swordreaver 砍到 6/20，但 Mani Katti 反击击破它，Left 2→1。Turn 36 Lyn→(12,14)，对 Boss Yogi（HP25，Mt14，Hit23，Axereaver）：Mani Katti **Mt15×2 / Hit100 / Crit23**；第一击 25→10，Yogi 反击 MISS，第二击 10→0。
- **Turn 36 存活状态**：Lyn 6/21（EXP38，升级到 HP 上限 21）、Sain 10/22、Kent 22/22、Florina 17/17、Wil 1/23、Dorcas 11/31、Erk 13/18、Serra 7/17、Rath 11/26。
- **关键节点**：Turn 8 Wil 升级（HP 上限 23）；Turn 11 Wil 击破 Iron bow 敌人（Left 5→4）；Turn 13 Dorcas 桥头斩 Axereaver，升到 HP 上限 31（Left 4→3）；Turn 21 Dorcas Rescue 1 HP Wil；Turn 22 背着 Wil 的 Dorcas 击破 4 HP Lancereaver（Left 3→2）；Turn 26–35 Lyn 从 (1,4) 走到 (12,12)（只有她走得上 (11,12)/(12,12)）。
- **存档**：`ch8r_76_turn36_start.sav`、`ch8r_77_chapter8_clear_save_menu.sav`、`ch8r_78_chapter8_clear_after_save.sav`；真实存档 `saves/gba/FE7.sav`（32768 字节，2026-12-18 14:41 更新）；下一章检查点 `saves/states/ch9_retry_01_turn1_start.sav`。
- **文档**：`reports/chapter8.md` / `reports/chapter8.html` 已按新时间线重写；`screenshots/highlights/chapter8_retry/`（8 图 + highlights.json）；`journal/2026-12-18.md` 已追加第三节时间魔法与通关心得；主页 `index.html` 更新为 Chapter 8 无损通关 / Chapter 9 Turn 1。
- **Chapter 9: A Grim Reunion — Turn 1 起点**：目标 Seize gate；10 人出战、HP 全满。Lyn(1,8)21/21；Sain(2,6)22/22；Kent(2,11)22/22；Florina(0,9)17/17；Wil(3,7)23/23；Dorcas(3,6)31/31；Erk(1,10)18/18；Serra(2,10)17/17；Rath(1,7)26/26；第十位 (3,9) HP18/18（需要下一步确认姓名）。已见敌人 (16,14)21、(18,14)21、(13,3)17、(10,9)20；地图比第 8 章宽。

---

## Chapter 9 通关（2026-12-18 19:02，最终采用）

- **Chapter 9: A Grim Reunion — CLEAR WITH 11/11 ALIVE**：**Turn 25，Seize gate (17,13)**，PLAY TIME **26:29.20**。全员：Lyn、Sain、Kent、Florina、Wil、Dorcas、Erk、Serra、Rath、Matthew、**Wallace（General）**。
- **最终手**：Lyn 从 (17,14) 上到 Gate (17,13)，菜单出现 **Seize**，按 A；过场“General Eagler has been defeated.” → 存档界面 Ch. 9 → Chapter 10: The Distant Plains 准备界面（13/13）。
- **正式时间魔法（仅阵亡回档计入；悔棋不计，每章 5 次）**：Chapter 8 **2/5**（Kent、Serra）、Chapter 9 **2/5**（Erk、Florina）、Chapter 10 **1/5**（Lucius 于 Turn13 敌方阶段阵亡 → 回 `ch10_retry_30_t13_lyn102.sav`，先让 Serra 治疗他）；Chapter 10 仍有 4 次：
  - **#4 Turn 6**：Erk 在 (1,10) 打掉 (1,11) 后，因连按 A 跳过对白/敌方阶段而阵亡 → 回 `ch9_retry_18_t6_sain_rescued.sav`，改让 Erk 退 (0,10) Wait。
  - **#5 Turn 8**：Florina 在 (2,9) 被骑兵击倒（“Aaaiieee!!!! / Florina!”）→ 回 `ch9_retry_30_t8_dorcas_safe.sav`，改让 Florina 背 Kent 飞回 (0,10)；Turn 9 全员存活但 Dorcas 仅 1 HP、仍背 2 HP 的 Sain。
- **关键节点**：
  - Turn 1-3：Wallace 用 Knight Crest 转职 General；Lyn→(3,8)、Sain→(6,3)、Kent→(7,10)、Lyn→(4,10)；雾战教学。
  - Turn 4-6：Kent 5 HP；Serra Heal Kent 5→17；**Erk Fire 杀 (1,11) 9HP**；Sain 退 (3,4)；**Dorcas Rescue Sain**、**Florina Rescue Kent**（Canto 后按 B→固定位移→Wait）；Lyn Rescue Serra→(3,10)。
  - Turn 7：Matthew 杀 (2,10)9HP；Erk 远射杀 (4,10)2HP；Lyn 用 **Vulnerary 2→12**；Wallace 杀 (3,7)17HP（Mt22×2 Hit100）。
  - Turn 9：**Wil Iron bow 对 (3,6) 弓兵 Mt10×2 Hit97**（自己 19/23）；**Wallace 对 (2,7) 弓兵 Mt19 Hit97**；Dorcas Vulnerary 1→11。
  - Turn 9-24：一路清残敌；全图最终只剩 (13,3) 17HP。探路：山顶城堡 (7,6)=Peak、(7,5)=Fort；右侧黄建筑 (14,7)=Fort；**真正 Gate=(17,13) Gate DEF2 AVO20**（紫顶建筑底部中央）。
  - Turn 23：Lyn 用最后一瓶 Vulnerary 12→21；敌方 (15,12)1HP 枪兵打回 12，被 Mani Katti 反击击破，EXP 82→96。
  - Turn 24：Lyn 从 (15,11) 绕到 (17,14)；Eagler 过场，HP 上限 21→22；Turn 25 上 Gate。
- **通关时 HP**：Lyn 12/22（EXP96）、Sain 2/23、Kent 9/22（被 Florina 背）、Florina 10/17（EXP78）、Wil 14/23、Dorcas 11/31、Erk 8/18、Serra 8/17（被 Lyn 背）、Rath 26/26、Matthew 18/18、Wallace 30/34。
- **存档**：`saves/gba/FE7.sav`（32768 字节，2026-12-18 19:02:52）；备份 `saves/gba/FE7_ch9_retry_clear.sav`；准备界面 `saves/states/ch9_retry_74_ch10_prep.sav`；关键状态：`ch9_retry_69_t23_lyn_healed.sav`、`ch9_retry_71_t24_start.sav`、`ch9_retry_72_t24_lyn_1714.sav`、`ch9_retry_73_t25_start.sav`。
- **文档**：`reports/chapter9.md` / `reports/chapter9.html`；`screenshots/highlights/chapter9_retry/`（9 图 + highlights.json）；journal 追加 23:15 通关条目。
- **当前章节**：**Chapter 10: The Distant Plains — 准备界面**（13/13 出击位；尚未配置出击）。


## Chapter 10 通关（2026-12-19，Lyn 篇终章）

- **Chapter 10: The Distant Plains — CLEAR（Turn 118，Seize gate (2,16)）**；PLAY TIME **28:59.08**；结算界面 `Ch.10: The Distant Plains`；通关后出现 “Here ends Lyn's story.” 与存档询问。
- **12/13 存活**：Serra 在 Turn 79 敌方阶段被 Flux 击杀（HP0，flags 0500）；其余 12 人均存活。Wallace 最终 25/36 EXP58；Lyn 7/23 EXP44。
- **正式时间魔法（仅阵亡回档）Chapter 10 = 4/5**：
  - #1 Lucius Turn13 阵亡 → 读回 `ch10_retry_30_t13_lyn102.sav`；
  - #2 Serra Turn71d 被 Flux 击杀 → 读回 `ch10_retry_151_turn63b_start.sav`；
  - #3 Lyn Turn105 被 Boss 击杀（GAME OVER）→ 读回 `ch10_retry_277_t105_lyn_crit_boss20.sav`；
  - #4 Wallace Turn107 被 Boss Javelin 击杀 → 读回 `ch10_retry_282_t107_start.sav`。
  - 其余菜单误触/不可达移动/预防性回退均属悔棋，不计入。
- **关键节点**：Wallace 从 (11,11) Bridge 过桥→ (8,11)/(8,13)/(6,13)/(4,13)/(4,15)/(4,16) → Turn 82 Boss 对话 → (2,17) Turn 83 首次命中 Boss（35→29）；Turn 84 Boss 25→18、Wallace 20→11；敌阶段 Boss18→14、Wallace11→2；Turn 85 撤退。Lyn 从 (16,5) 沿 (16,6)/(16,7)/(14,7)/(12,7)/(10,7)/(10,8)/(10,9)/(9,9)/(9,10)/(9,12)/(8,12)/(8,13)/(7,13)/(6,13)/(6,14)/(5,14)/(4,15)/(4,16)/(4,17)/(2,17) 于 Turn105 抵达；Mani Katti 暴击15（Boss35→20，Lyn→7HP）；GAME OVER 后读档，Wallace Rescue Lyn。Fort (5,16) 每回合+7 回血（8→15→22→29→35）；Drop Lyn 到 (5,17)。Turn115 Wallace 34→33 攻击 Boss 35→28，敌阶段 Boss→10；Turn116 Boss→1，敌阶段反击击杀 Boss（Wallace25/36 EXP58）。Turn117 Lyn→(3,17)，Wallace 让开；Turn118 Lyn→(2,16) Seize。
- **存档**：`saves/states/FE7_ch10_clear.sav`（清除时 RAM）；`saves/gba/FE7.sav`（2026-12-19 09:40:10 更新，32768 B）；备份 `saves/gba/FE7_ch10_clear.sav`；`saves/states/ch10_retry_309_t118_lyn_gate_seize_ready.sav`（Lyn 在 Gate 上，菜单 Seize）与 `310_here_ends_lyn_story.sav`。
- **文档**：`reports/chapter10.md` / `reports/chapter10.html`；高亮 `screenshots/highlights/chapter10_retry/`（8 张 + highlights.json）；README/index/journal 已更新；继续游戏会进入 Chapter 11: Eliwood 篇（本次目标为 Lyn 篇 Chapter 10 通关，未继续 Eliwood 篇）。


## Chapter 11: Taking Leave 通关（2026-12-19，Eliwood 篇开篇）

- **Chapter 11: Taking Leave — CLEAR（Turn 25，Eliwood 在 (3,7) Seize gate 选择 Seize）**；PLAY TIME **41:25.49**。
- 队伍 6/6 存活：Eliwood 18/18、Marcus 31/31 EXP78、Lowen 23/23 EXP30、Rebecca 17/17 EXP0、Bartre 29/29 EXP10、Dorcas 12/31 EXP52。
- **正式时间魔法 Chapter 11 = 0/5**；无阵亡；路径探索的读档/悔棋不计。
- Boss Groznyi (3,7) HP25 于 Turn 9 被 Marcus 从 (3,8) 两击杀（Steel sword，EXP78）；9 名普通 Bandit 于 Turn 7 全清。
- Eliwood 长距离绕行：经 (15,6)→(12,5)→(8,5)→(5,5)→(3,5)，再从城堡西侧 **(2,5)→(1,6)→(1,8)→(3,8)→(3,7)**，Turn 25 按下 Seize。
- 已生成 `reports/chapter11.md` / `.html`、`screenshots/highlights/chapter11/`、`saves/gba/FE7_ch11_clear.sav`、`saves/states/FE7_ch11_clear.sav`；README/journal/runtime_state 已更新。
- 下一步：继续 Chapter 12（Eliwood 篇）。


## Chapter 12: Birds of a Feather 通关（2026-12-19，Eliwood 篇）

- **Chapter 12: Birds of a Feather — CLEAR（Turn 11，Defeat enemy，全 15 敌击破）**；PLAY TIME **43:51.21**。
- 队伍 8/8 存活：Eliwood 18/18、Marcus 31/31 EXP78、Lowen 25/25 Lv4 EXP46、Rebecca 17/17、Bartre 30/30 Lv3 EXP38、Hector 20/20 Lv2 EXP26、Oswin 28/28 Lv9 EXP27、Dorcas 31/31 Lv6 EXP80。
- **正式时间魔法 Chapter 12 = 1/5**：Turn 8 Bartre 阵亡 → 读回 `ch12_28_t8_bartre_hit.sav`；Lowen Rescue Bartre 成功；重排后全员存活。累计正式时间魔法 9 次（Ch8 2、Ch9 2、Ch10 4、Ch11 0、Ch12 1）。
- Hector、Oswin 于 Turn 4 加入；村庄 (1,8) 取得 Secret Book；Hector 升 Lv.2、Lowen Lv.3→Lv.4、Bartre Lv.2→Lv.3、Dorcas Lv.5→Lv.6。
- 已生成 `reports/chapter12.md` / `.html`、`screenshots/highlights/chapter12/`、`saves/gba/FE7_ch12_clear.sav`、`saves/states/FE7_ch12_clear.sav`；README/index/journal/runtime_state 已更新。
- 下一步：Chapter 13（Eliwood 篇）。


## Chapter 13: In Search of Truth 通关（2026-12-19）

- **Chapter 13: In Search of Truth — CLEAR（Turn 50，Seize gate (2,10)）**；PLAY TIME **46:14.22**；通关存档画面 `Ch. 13: In Search of Truth`。
- **11/11 全员存活**：Eliwood 18/18 EXP0；Marcus 1/32 Lv2 EXP86（背 Rebecca HP3）；Lowen 7/28 **Lv7** EXP1（背 Hector HP1）；Rebecca 3/17 EXP21；Bartre 30/30 EXP38；Hector 1/20 Lv2 **EXP89**；Oswin 28/28 EXP27；Serra 8/17 EXP36；Dorcas 31/31 EXP80；Matthew 18/18 EXP40；Guy 18/21 Lv3 EXP45。
- **正式时间魔法 Chapter 13 = 1/5**：Turn 8 Rebecca 被 Guy 追击阵亡 → 读回 `ch13_27_t13_start.sav`；之后 Lowen Rescue Hector、Marcus Rescue Rebecca、Serra 治疗。累计正式时间魔法 **10 次**（Ch8 2、Ch9 2、Ch10 4、Ch11 0、Ch12 1、Ch13 1）。
- **说得 Guy**：Turn 17 Matthew (16,6) Talk Guy (16,7)，Guy 加入；敌方 7→6，我方 11 人。
- **普通敌人清空**：Turn 19 Guy 击杀 (17,9) Iron bow Bandit（EXP10→45）；Turn 26 Lowen (5,11) Iron sword 两击杀 (5,10) Bandit，升 Lv5→6；Turn 27 击杀 (3,6) Bandit 并反击击杀最后普通敌人，升 Lv6→7。Turn 27 结束只剩 Boss Boies (2,10) HP27。
- **Boies 高防**：Lowen Mt0；Guy Killing Edge Mt0 / Hit55 / Crit34；Marcus Steel sword Mt7 / Hit49（Miss→读回）。最终方案：Turn 34 Lowen 在 (2,11) Drop Hector 到 (1,11)；Turn 35 Hector Vulnerary HP4→14；Turn 36–37 Hector Wolf Beil（Mt14 / Hit71）两击 27→13→1，Boss 反击后 Hector HP1；Lowen Rescue Hector 保命；Turn 38 Marcus 在 (2,11) 用 Steel lance 攻击 Miss 两次（悔棋不计；Boss 结算 HP3），结束回合后 **Boies 攻击 Marcus，被 Steel lance 反击击破**。敌方全灭。
- **Seize**：Eliwood 从 (12,5) 经 (17,5)→(17,8)→(17,12)→(15,13)→(11,12)→(11,13)→(10,15)→(7,15)→(6,14)→(7,13)→(5,11)→(2,10)，Turn 50 在 gate 选 Seize；Helman 临终告知去 Laus 找 Darin，提防 Black Fang。
- **存档**：`saves/gba/FE7.sav`（2026-12-19 23:37:03，32768 B）→ 备份 `FE7_ch13_clear.sav`；RAM `saves/states/FE7_ch13_clear.sav`；通关存档画面 `saves/states/ch13_71_post_seize.sav`；Eliwood 站上 gate `saves/states/ch13_70_t50_eliwood_at_gate.sav`；Boss 击破后 `saves/states/ch13_69_t39_seize_ready.sav`。
- **文档**：`reports/chapter13.md` / `reports/chapter13.html`；高亮 `screenshots/highlights/chapter13/`（5 张 + highlights.json）；README/index/journal/runtime_state 已更新。
- **下一步**：Chapter 14（Eliwood 篇，尚未开始；请先载入存档画面状态 `ch13_71_post_seize.sav` 继续）。
