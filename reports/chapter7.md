# 第 7 章战报 · Siblings Abroad（异乡兄妹）

> “I'll protect you. I promise.”
>
> **Chapter 7: Siblings Abroad**　·　Lyn's Story　·　Defeat Heintz　·　2026-12-17

## 章节档案

| 项目 | 记录 |
|---|---|
| 章节 | Chapter 7: Siblings Abroad（异乡兄妹） |
| 胜利条件 | **Defeat Heintz**：击破盘踞在南部城堡前的黑牙萨满 Heintz |
| 外传条件 | **15 回合内通关** 才能解锁 Chapter 7x: The Black Shadow |
| 通关结果 | ✅ **已通关**，但用了 **37 回合**（大量绕路）；**0 人阵亡、0 损失**（最终采用的时间线）；**Chapter 7x 未解锁** |
| 新同伴 | **Nils**（Bard，Lv1，HP14/14，Vulnerary，EXP10；初始自动加入）· **Lucius**（Monk，Lv3，HP16/18，Lightning 35 次，EXP32；教学后加入） |
| Boss | **Heintz**（Black Fang Shaman，Lv5，HP22/22，Flux，固定 (7,10)）；最终在 **Turn 37 敌方阶段**被 Sain 的反击击破 |
| 出战 8 人 | Lyn · Sain · Kent · Florina · Wil · Dorcas · Erk · Serra；Rath、Matthew 未上场 |
| 最终全员（通关时） | Lyn Lv6 EXP54 HP20/20 · Sain Lv6 HP13/21 EXP63 · Kent Lv5 HP6/22 · Florina Lv1 HP6/17 · Wil Lv4 HP22/22 · Dorcas Lv4 HP30/30 · **Erk Lv2 EXP65 HP9/17** · Serra Lv1 HP17/17 · Nils Lv1 HP14/14 · Lucius Lv3 HP16/18；Rath、Matthew 教练席 |
| 游戏内存档 | `FE7.sav` 于 **2026-12-17 22:18:08** 更新（32,768 字节）；副本 `saves/gba/FE7_ch7_clear.sav`；SHA-256 `E1E92BF39415EEB589BDBB15348994F18052CD23EF03E4967AFF5BE3803FBDB0` |
| 存档画面 | `Ch. 7: Siblings Abroad`；`PLAY TIME 21:01.33`；其余槽位 `--NO DATA--` |
| 最新检查点 | `saves/states/ch7_82_ch8_preparations.sav`（Chapter 8 准备画面）· `ch7_78_turn37_sain_hit_boss.sav`（Boss HP10）· `ch7_77_turn37_sain_at7_11.sav` · `ch7_76_turn37_start.sav` · `ch7_73_turn35_sain_fort.sav`（Sain 到 (10,9) Fort） |
| 下一章 | **Chapter 8: Vortex of Strategy**（已进入 Preparations 准备画面） |

> 坐标均为**世界格坐标 (列, 行)**，地图 20×14 格。回合数以 HUD 与存档追踪；`PLAY TIME 21:01.33` 是存档显示的总游戏时间，不是第 7 章单章用时。Final timeline：0 损失；中途两条支线里 Erk 曾两次阵亡，均通过读取棋盘存档撤销，相关存档作为反面教材保留。

## 故事：异乡的兄妹，与黑牙的魔导书

Chapter 6 结束时，Lyn 一行离开 Araphen，继续前往 Caelin。途中，他们在山道上遇到一位带着神秘气息的舞者 **Nils** 和他的妹妹 **Ninian**；黑牙（Black Fang）的追兵正沿着血迹寻找他们。Nils 加入队伍，Lucius 也在附近同行。Lyn 决定帮助这对异乡兄妹，而此时黑牙的萨满 **Heintz** 已经占据了前方的城堡。

本章的标题 **Siblings Abroad** 指的就是 Nils 与 Ninian 这对流亡在外的兄妹。地图上，Boss Heintz 守在南部城堡前 (7,10)，他的 Flux 与黑牙的 Shaman 们组成了本章的主要魔法威胁。由于我们在前面花了太多回合找路，15 回合的外传时限早在 Turn 16 就已越过——**Chapter 7x: The Black Shadow 因此没有解锁**。这是本局最明确的一次战略失败，但也留下了宝贵的地图与行军教训。

## 新机制：Nils 的 Play 与 Lucius 的 Light

| 新单位 / 机制 | 说明 |
|---|---|
| **Nils** | Bard Lv1，HP14/14，自带 Vulnerary；不能战斗。特技 **Play**：只能对**正交相邻且本回合已行动（灰色）** 的我方使用，被 Play 的队友可以再次行动；对角相邻或未行动的队友不行。 |
| **Lucius** | Monk Lv3，HP16/18，Lightning 35 次。**Light 克 Dark**：教学对 (5,5) 的 Shaman 时，Lucius 10×2 / Hit100；Flux 只反 2 点伤害；第二击把 Shaman 击破。 |
| **Heintz** | Black Fang Shaman Lv5，HP22/22，Flux，固定在 (7,10)。Flux 为 1–2 格射程魔法，命中约 67–69，单发伤害 7–9；在我方 HP 仅 9 的 Erk 面前是致命的。 |
| **15 回合限制** | 只在通关时结算；超过 15 回合仍然可以继续打并通关，只是拿不到 Chapter 7x。 |

**本章最重要的一条战术教训**：不要把脆皮法师单独送到 Boss 的 2 格射程内。Erk 在 (9,10) 时对 Heintz 的预测是 **Mt5 / Hit51**，而 Heintz 的 Flux 是 **Mt7 / Hit69**——51 命中的 5 点伤害既打不死 22 HP 的 Boss，又会让自己在敌方阶段被反杀。第一次尝试阵亡后我们读档悔棋，第二次又在 (10,9) 被 Shaman 击杀，再次读档。最终让 21 HP 的 Sain 站在 Boss 身后 (7,11) 用 Iron sword 打：**Mt12 / Hit66**，两击即可击杀，而且即使被 Flux 命中也能吃下一次（13−9=4）。

## 地图突破：那个“被山堵死的桥”

Chapter 7 一开始，最直觉的路线是让 Kent、Sain、Erk 从北边冲到桥 (13,5)，然后南下到城堡。我们确实这样做了：Kent 抢到桥头，Sain 跟上，Erk 在桥上杀掉了 Mage (14,6)。但随后发现：

- (13,6) 是 **Mountain**，Sain 从桥面向南全部走不通；
- (14,5)、(15,5)、(16,4)、(15,4) 是 **River**，也不能走；
- (13,6)、(12,6)、(12,7)、(11,6) 全是 **Mountain**。

这就是为什么 Sain “站在桥上一格也动不了”：不是行动力不够，而是桥南是一整片山。真正的通路在更东边：

`(16,3) → (17,3) → (17,4) Bridge → (17,5) → (16,5) → (16,6) → (15,7) → (15,8) → (13,9) → (12,9) → (11,9) Bridge → (10,9) Fort → (9,9) → (7,11) → Heintz`

**发现方法**：用光标逐格读取 `status.terrain`，把 (14,6)/(14,7)/(16,3)/(16,5)/(16,6)/(15,7)/(15,8)/(18,7)/(18,8)/(17,10) 等格子逐一确认成 Plain、Bridge 或 Fort，然后才让 Sain 上路。这条东侧路线绕了大约 17 个回合，但它是把队伍送到 Boss 身边唯一实际可行的路。

## 三十七回合：从北桥到王座前

### Turn 1–4 · 教学与北桥桥头

- **Turn 1**：Lucius 教学战，以 Lightning 10×2 击破 (5,5) 的 Shaman；Nils 的 Play 让 Lucius 再动一回合；Florina 飞到 (10,3)，其余人推进。敌方阶段 Archer 射 Florina（17→6/17）。
- **Turn 2**：Kent 在 (10,2) 用 Iron sword 7×2 打 (11,2) Archer 至 4 HP；Sain 换 Iron sword 收掉。Florina 撤到 (4,2)。
- **Turn 3**：Kent 对 (11,2) Brigand Lv2 打 8，吃反击后 **升 Lv5**；Sain 收掉并升 Lv6。Erk 到 (9,2)。不小心误触地图 End，提前结束了本回合。
- **Turn 4**：Sain 杀 11 HP Merc；Kent 移到 (12,2) 打 (13,2) Brigand 20→10，吃伤 5；Erk 到 (11,2) 用 Fire 10/Hit93 无反击收掉 (13,2) Brigand，EXP 大增至 91。

### Turn 5–7 · 桥头清场：Brigand 与 Mage

- Turn 5：Kent 到 (13,5) 桥头，Sain (13,4)，Erk (13,3)，Lyn (10,2)，Dorcas (11,2)。
- Turn 6：Kent 在 (13,5) 用 Iron sword 7/Hit59 命中，把 (13,6) 的 Merc 打到 4 HP（吃反击 2）；Erk 找不到收 Merc 的位置。敌方阶段 Merc 逃到南边桥 (10,9)，Mage 移到 (14,6)。
- Turn 7：**Sain** 到 (14,4) 用 Iron sword 14×2/Hit88 击破 Brigand(14,3)；Kent 退到 (13,4) 保命（HP6/22）；**Erk** 到 (13,5) 用 Fire 9×2/Hit97 击破 Mage(14,6)，被反击 2 后 HP15/17，**升 Lv2（EXP28）**。

### Turn 8–17 · 山路与迷宫：桥南是山

- Turn 8：先把 Erk 从 (13,7) 南移让路，Sain 踏上桥面 (13,5)；Kent 退到 (13,3)。
- Turn 9–10：Erk 在 (13,7) 用 Fire 收掉一个 HP6 的 Shaman(13,10)（EXP65，HP9/17）；随后发现 (13,6) 是 Mountain，Sain 从桥上无法南下。
- Turn 11–17：尝试让 Erk 沿 (12,9)→(10,9) 的路线对 Boss 施压，结果在敌方阶段被 Heintz 的 Flux 击杀（第一次阵亡）；**读档悔棋**至 Turn 12 起点。随后 Erk 又到 (10,9) Fort，仍被靠近的 Shaman 击杀（第二次阵亡）；再次**读回 Turn 17 起点**，Turn 17 直接结束回合，这次安然进入 Turn 18。**7x 此时已超过 15 回合。**

### Turn 18–34 · 东侧大绕行

- 确认东侧路线后，**Sain** 从 (13,5) 出发，逐格移动到 (16,3)（Turn 18），然后 **每回合基本只能走 1 格**（更远的目标都会被拒；部分是森林/丘陵的移动消耗）：
  `(16,3) → (16,6) → (16,5) → (17,5) → (17,6) → (17,7) → (18,7) → (18,8) → (18,9) → (18,10) → (18,11) → (17,10) → (16,10) → (15,10) → (14,10)`。
- Turn 30–31 之间，一名 Black Fang 在敌方阶段攻击 Sain，Sain 以满血存活。
- 这段路共耗去 17 个回合；Erk、Lyn、Kent、Dorcas 等人一直留在原地，没有参与，但也因此没有受伤。

### Turn 34–37 · 过南桥，Sain 斩 Boss

- **Turn 34**：先把 Erk 从 (12,9) 挪到 (13,8)，腾出桥头；Sain 从 (13,10) 经 (13,9) 到 **(12,9)**。结束回合后进入 Turn 35。
- **Turn 35**：Sain 从 (12,9) 经 (11,9) Bridge 踏到 **(10,9) Fort**（DEF2 / AVO20），HP21/21，Wait。
- **Turn 36**：Sain 从 Fort 到 (9,9)，攻击相邻的 Shaman (9,10)：预测 **Sain HP21 / Mt12 / Hit100 / Crit2**；Black Fang HP22 / Mt8 / Hit58。**12×2 击破**；被 Flux 反击 8，Sain HP13/21，EXP53。此后场上普通敌人已全部清除，**只剩 Boss Heintz HP22/22 @ (7,10)**。
- **Turn 37**：Sain 从 (9,9) 绕过 (9,10) 走到 **Boss 背后 (7,11)**，以 Iron sword 攻击：
  - 预测：Heintz HP22 / Mt9 / Hit67 / Crit0；Sain HP13 / Mt12 / Hit66 / Crit0。
  - 第一击命中，**Heintz 22→10**；Boss 的 Flux 未命中，Sain 仍 13/21。
  - 敌方阶段：Heintz 主动攻击 Sain，**Flux 再次 MISS**；Sain 反击命中，**12 点伤害把 Heintz 10→0**。Boss 倒下，Chapter 7 结束。

> **最终击杀方式**：Turn 37 敌方阶段，Sain 在 (7,11) 的 **反击**。这也是为什么最终时间线里 Sain 只有 13/21 HP——他先在主动攻击中吃到了安全的血量交换，然后靠敌方阶段的 miss + 12 点反击收尾。

## 战斗结果与代价

- **已通关**；**37 回合**（从 Turn 1 到 Turn 37 敌方阶段），**0 人阵亡 / 0 损失**（最终采用的时间线）。
- **Chapter 7x: The Black Shadow 没有解锁**。15 回合的时限是本章最重要的失败：北桥被山挡死、东侧路线每回合只能挪 1 格，加上两次 Erk 阵亡的读档重试，最终在第 37 回合才击破 Heintz。
- **Boss 击破**：Heintz HP22 → 10 → 0（Sain 的 Iron sword，12 点）；Boss 的 Flux 两次都未命中。
- **Erk**：Lv2，EXP65，HP9/17；本章两次在失败支线中被 Boss/Shaman 击杀，最终时间线里活了下来，并参与了收掉 (13,10) 的 Shaman。
- **Sain**：本章 MVP；击破 Brigand(14,3)、Shaman(9,10)，并在敌方阶段反击击破 Boss Heintz。最终 HP13/21。
- **其余全员存活**：Lyn HP20/20；Kent HP6/22（第 7 回合后退回桥北，未再受伤）；Dorcas HP30/30；Florina HP6/17；Wil HP22/22；Serra HP17/17；Nils HP14/14；Lucius HP16/18。

## 下一步：Chapter 8 · Vortex of Strategy

通关后剧情过场（Nils 与 Ninian、Eliwood 的相遇，黑牙的袭击，Lyn 一行抵达 Caelin）结束，游戏进入 **Chapter 8: Vortex of Strategy — Preparations** 画面，目标 **Defeat enemy**。准备画面显示可出战名单包括 Lyn、Sain、Kent、Florina、Dorcas、Serra、Rath、Matthew、Lucius 等。

- 当前存档：`saves/states/ch7_82_ch8_preparations.sav`（Chapter 8 准备画面）
- Chapter 8 尚未开始部署；下一轮将从这里继续。
- `FE7.sav` 的 Chapter 7 通关存档已更新并复制为 `saves/gba/FE7_ch7_clear.sav`；SHA-256 为 `E1E92BF39415EEB589BDBB15348994F18052CD23EF03E4967AFF5BE3803FBDB0`。

## 值得留下的画面

以下 8 张高亮图均为真实 mGBA 画面，原始尺寸 240×160，保存在 `screenshots/highlights/chapter7/`。

- `ch7_01_opening.png` — Chapter 7 开场：Defeat Heintz，15 回合外传条件。
- `ch7_09_lucius_forecast.png` — Lucius 的 Light 教学预测：10×2。
- `ch7_39_erk_vs_mage.png` — Turn 7：Erk 的 Fire 9×2 / Hit97 对 Mage，击杀后升 Lv2。
- `ch7_45_erk_vs_heintz.png` — Turn 12：Erk 对 Heintz 的 Mt5 / Hit51 预测——不该打的仗。
- `ch7_46_sain_vs_bf.png` — Turn 36：Sain 对 (9,10) Shaman 的 12×2 / Hit100 预测。
- `ch7_49_sain_vs_heintz_forecast.png` — Turn 37：Sain 对 Heintz 的最后预测，Mt12 / Hit66。
- `ch7_50_ch7_clear_save.png` — 通关存档画面：Ch. 7: Siblings Abroad，PLAY TIME 21:01.33。
- `ch7_53_ch8_preparations.png` — Chapter 8: Vortex of Strategy 准备画面。
