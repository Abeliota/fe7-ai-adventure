# Chapter 11: Taking Leave — Eliwood 篇开篇通关

> **结果：Turn 25，Eliwood 在 (3,7) 的 Seize gate 选择 Seize，Chapter 11 通关。**
> **6 / 6 存活：** Eliwood、Marcus、Lowen、Rebecca、Bartre、Dorcas 全员存活。
> PLAY TIME **41:25.49**；通关存档写入 `saves/gba/FE7.sav`，备份 `saves/gba/FE7_ch11_clear.sav`，状态 `saves/states/FE7_ch11_clear.sav`。
> 正式时间魔法：**Chapter 11 0/5**（无阵亡、无因阵亡回档；途中的路径误走/读档均属悔棋，不计入）。

## 一、章节概况

Chapter 11 是 Eliwood 篇的第一战。初始 4 人（Eliwood、Marcus、Lowen、Rebecca），Turn 2 起 Dorcas 与 Bartre 自动加入。地图 18×12，Boss **Groznyi** 是 Brigand，HP25，站在 **(3,7)** 的 gate 上；[Fire Emblem Wiki · Taking Leave](https://fireemblemwiki.org/wiki/Taking_Leave) 确认该格就是本章 Seize point。胜利条件为 **Seize the gate**，失败条件为 Eliwood 阵亡。

初始敌军为 9 名 Bandit 加 Boss；MVP 是 **Marcus**：Steel sword 的高命中双击几乎包办了整章的主要击杀。

## 二、清场记录（Turn 1 – Turn 9）

- **Turn 1**：Marcus 从 (14,11) 上到 (15,6)，Steel sword 击杀 (15,5) Bandit；四人与后来加入的 Dorcas/Bartre 一同向西北推进。
- **Turn 2**：Dorcas 攻击 (15,4) 失手并被反击到 20 HP；Marcus 补刀击杀（EXP 7）。Lowen、Rebecca、Eliwood 跟上；敌方阶段 Dorcas 被打到 **12/31**。
- **Turn 3**：Marcus 到 (14,5)，Iron bow 的 Bandit 被 18×2 击杀（EXP 11）。
- **Turn 4**：Bartre 到 (14,3) 用 Iron axe 命中 (13,3)（20→6，EXP10）；Lowen 到 (13,4) 收头（EXP30）；Marcus 到 (11,5) 击杀 (10,5)（21×2，EXP14）；Eliwood 到 (14,7)。
- **Turn 5**：Marcus 前进到 (8,5) 待机。
- **Turn 6**：Marcus 到 (5,8)，击杀 (4,8) Bandit（EXP21）；敌方阶段 (2,8) 的 Bandit 攻击 Marcus，被反击击杀（EXP26）。
- **Turn 7**：Marcus 到 (5,9)，击杀最后的普通敌人 (4,9)（EXP29）——**普通 Bandit 全灭**；此后 Dorcas 被停在 (8,3)、Eliwood 绕到 (14,8)。
- **Turn 8**：Marcus 从 (5,9) 到 (4,8)，接近 Boss。
- **Turn 9**：Marcus 从 (4,8) 绕到 **(3,8)**，从 Boss 正下方攻击 Groznyi。预测：**Marcus HP31 / Mt18×2 / Hit95 / Crit6**；Boss HP25 / Mt4 / Hit38。实战两击带走 **Boss HP25→0**，Marcus HP31、**EXP78**。Boss 台词：“What? Pheraen knights? But that's impossible!” → **全图敌人清空**。

## 三、Eliwood 的长距离行军与山崖

击杀 Boss 后只剩 Eliwood 走到 (3,7)。这段路远比预想复杂：地图中央与右侧有大量 **Cliff/Mountain**，直接向西的短路线多次不可达。

- Turn 10–15 的第一次尝试：Eliwood 沿 (14,10)→(12,10)→(12,11)→(11,11)→(12,10)→(12,9) 行进；在 (12,9) 左/上均被山崖阻挡，改走右边 (13,9)。
- Turn 16 走到 (15,6)；Rebecca 从 (14,5) 移到 (15,4) 让出通路。
- Turn 17：Eliwood 沿 (15,6)→(15,5)→(14,5)→(13,5 Forest)→(12,5)；Marcus 让出 (3,8)，其余人跟进待命。
- Turn 18–21：Eliwood 沿上侧通道 (12,5)→(8,5)→(5,5)→(4,5)→(3,5)，从城堡北侧绕行。到 (3,5) 后向下被城墙阻挡。
- **最终绕行**（按用户提示“绕过去就行”）：(3,5)→(2,5)→(1,6)→(1,8)，再 (1,8)→(3,8)→(3,7)。
- **Turn 25**：Eliwood 抵达 **(3,7)**，菜单变成 **Seize | Item | Wait**；选择 **Seize**，触发通关对话。

> 途中曾把 Eliwood 带进 (13,8) 山崖死路、并从 (3,5) 直下失败；这些都是同一回合内的路径错误，读档/重走不计入时间魔法。真正的通路是**绕到城堡西侧再南下**。

## 四、Turn 17 的界面中断与恢复

一次被中断的工具调用让 mGBA 退出；使用 Computer Use 重新启动 mGBA，Ctrl+O 打开 `roms/FE7.gba`，在“工具(T) → 脚本…”里运行 `dofile("F:/autoFE/tools/mgba-bridge/fe7_bridge.lua")` 后，重新加载 Turn 17 起点 `ch11_33_turn17_route_start.sav` 并重做该回合。恢复后一切正常。

## 五、用户反馈与调整

- 用户指出：**“你是不是有时候让一些角色停在原地，不做行动就结束回合了？”** —— 确实如此，尤其是 Turn 10–16 只顾 Eliwood 赶路。已承认并调整：有需要时让其他角色一起动、补伤害或收人头，保证他们也能获得经验；若没有移动必要，也可以不动。
- 之后不再机械地强求全员移动，但会在有 EXP 机会时让候补角色参与补刀/收头；本章的主要 EXP 由 Marcus 的击杀与 Lowen 的收头构成，Dorcas 12/31 HP 在后期保持安全。

## 六、最终状态

| 单位 | 位置 | HP | EXP |
|---|---:|---:|---:|
| **Eliwood** | **(3,7) Seize gate** | 18/18 | 0 |
| **Marcus** | (4,8) | 31/31 | 78 |
| **Lowen** | (13,6) | 23/23 | 30 |
| **Rebecca** | (15,5) | 17/17 | 0 |
| **Bartre** | (13,4) | 29/29 | 10 |
| **Dorcas** | (8,6) | 12/31 | 52 |

- **全员存活 6/6；正式时间魔法 Chapter 11 = 0/5。**
- 通关存档画面：`Ch.11: Taking Leave`，PLAY TIME **41:25.49**。
- 通关后存档并继续，进入下一章剧情；Eliwood 向 Lahus 出发寻找父亲 Elbert 的线索。

## 七、文件

- 通关存档：`saves/gba/FE7_ch11_clear.sav`；模拟器状态：`saves/states/FE7_ch11_clear.sav`
- 关键状态：`saves/states/ch11_52_saved.sav`（通关存档后）、`saves/states/ch11_51_clear_save_screen.sav`（通关存档画面）、`saves/states/ch11_50_turn25_start.sav`（Seize 前）
- 高亮：`screenshots/highlights/chapter11/`（4 张 + `highlights.json`）
- 关键截图：`ch11_01_clear_save_screen.png`、`ch11_02_marcus_vs_groznyi.png`
