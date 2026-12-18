# Chapter 8：Vortex of Strategy（漩涡般的战略）

> **目标：Defeat enemy（清光敌人）** · 地图 15×18  
> **最终时间线：Turn 36 通关，9/9 全员存活（Kent 也在）**  
> **天意的大手发动了时间魔法：共 3 次读档重排。**  
> 通关存档界面：`Ch. 8: Vortex of Strategy` → 写入 `saves/gba/FE7.sav`（32,768 字节，2026-12-18 14:41 更新）  
> 下一检查点：`saves/states/ch9_retry_01_turn1_start.sav`（Chapter 9: A Grim Reunion，Turn 1 起点，10 人满血待命）

---

## 1. 这一章为什么值得重来

旧时间线里，Chapter 8 打到 Turn 43 才清场，最终 **8 人存活：Kent 在 Turn 2 被两名 Cavalier 集火阵亡**。当时的原则是“最多三次读档，三次救不回就接受减员”。后来玩家把原则改成：

> **同一个危险局面最多认真重排五次；能救则救，实在救不了才接受减员。读档重来，是“天意的大手发动了时间魔法”。**

于是，时间被拨回 **Chapter 8 Turn 2**——从 `ch8_09_turn2_start.sav` 开始，Kent 还活着，9 名出战人员一个不少，重打整章。

这一章的地形像一只拧紧的漩涡：中央山脊把西北和东南隔开，南面是河，只有 (8,14) 那条看起来该向东、实际上要先向北的桥。右路的守卫是拿着 **Axereaver / Swordreaver / Lancereaver** 的重甲，Boss **Yogi（Knight，HP25，Axereaver）** 守在 (12,15)。有些格子只有 Lyn 走得上，有些格子的“地形信息框”还会让自动识别误以为在对话——但这些都只是旋涡的边缘。

---

## 2. 时间魔法账本

| 次数 | 时间 | 回到哪里 | 为什么要拨回去 | 改写后的结果 |
|---:|---|---|---|---|
| 1 | Turn 2 | `ch8_09_turn2_start.sav` | 旧线 Kent 在敌方阶段被两名 Cavalier 集火阵亡 | Kent 退到 (5,2) Forest，Serra 退到 (2,2)；9 人全数进入 Turn 3 |
| 2 | Turn 5 | `ch8r_09_turn5_start.sav` | 第一次 Turn 5 里 Serra 留在 (3,6) 给 Dorcas 治疗后，被敌方阶段击杀 | Serra 改退到 (2,3) Wait；Turn 6 起点全队存活（`ch8r_13_turn6_start_all_alive.sav`） |
| 3 | Turn 14 | `ch8r_33_turn14_start.sav` | Sain 绕到 (7,15) 用 Iron lance 打 4 HP 残敌，**Hit47 落空**，被反击到 4 HP；Dorcas 也只剩 8 HP | Dorcas 改喝 **Vulnerary 8→18/31**，Sain 退到 (8,12)；敌方阶段无人倒下 |

三次都是“读档重排”，日记里一律明写：**天意的大手发动了时间魔法**。没有回避，也没有把它说成未卜先知。

---

## 3. 重打路线：从 Turn 2 到 Turn 36

### Turn 2–5：把两名必死的人从棋盘边缘拖回来

- **Turn 2**：Kent (3,4)→(5,2) Forest，Serra (4,4)→(2,2)；Sain→(3,6)、Dorcas→(3,8)、Erk→(2,6)、Rath→(7,7)。两名 Cavalier 扑空。
- **Turn 3**：Erk (2,6)→(3,3)；Serra (2,2)→(2,3)，Heal Erk 1→13；Dorcas 在 (3,8) 用 Iron axe 收掉 (3,7) 的 2 HP Cavalier；Wil 在 (2,7) 用 Iron bow 打 (2,7) 敌 18→9；Sain 从 (3,6)→(2,6) 用 Iron sword 收尾，Left 13→11。敌方阶段 Sain 17→13、Dorcas 24→3、Rath 15→11，仍是九个人。
- **Turn 4**：Dorcas→(3,5)；Serra→(3,6) Heal Dorcas 3→15；Kent→(6,6) Iron sword 打 (6,7) Mage 16→2，Kent 22→18；Rath→(6,5) Short bow 收掉 Mage，Left 10→9；Wil 在 (2,7) 打 (1,8) Archer 18→9；Sain→(1,7) Iron sword 收掉，Left 9→8。
- **Turn 5 第一次**：Serra 留在 (3,6) 把 Dorcas 15→27，敌方阶段 Serra 被击杀（“Owww! This can't be happening! Why me!?”）。→ **时间魔法 #2**，回到 Turn 5 起点；Serra 改退到 (2,3)，Turn 6 起点 **9/9 存活**。

### Turn 6–8：清掉左翼追兵，Wil 升级

- **Turn 6**：Serra (2,3)→(3,4)，Heal 目标切到 Dorcas：15→27/31（Serra EXP 35→46）；Kent (6,6)→(7,7) Wait。敌方阶段只有一次 Caelin vs Wil（Iron lance vs Ironbow），Wil 未掉血。
- **Turn 7**：Serra 退到 (2,3)；Sain (1,7)→(1,8) Iron sword 对 (2,8) 敌人，预测 18×2 / Hit88，击破，Left 10→9；Wil 在 (2,7) Iron bow 对 (2,9) 敌人 Hit100、伤害 13，击破，Left 9→8；Wil EXP 37→59。
- **Turn 8**：Kent (7,7)→(7,4)，Iron sword Hit100 打 (6,4) 的 Iron axe 敌人 21→11；Erk (3,3)→(5,4)，Fire Hit93、11 伤害收掉它，Left 8→7；Sain (1,8) Iron sword 再击破 (2,8) 敌人，Left 7→6；Wil (2,7)→(2,8)，Iron bow Hit100 击破 (2,10)，**Left 6→5**；Wil 升到 HP 上限 23。

### Turn 9–14：南线推进，桥头的 Axereaver 与第三次时间魔法

- **Turn 9**：Dorcas (3,5)→(3,8)；Wil→(3,9)；Sain→(2,9)。
- **Turn 10**：Dorcas→(4,11)；Wil→(4,10)；Sain→(3,10)。
- **Turn 11**：Wil 在 (4,10) Iron bow Hit92、9 伤害击破 (6,10) 的 Iron bow 敌人，**Wil 升级（HP8/23，EXP13）**，Left 5→4；Dorcas→(7,13)；Sain→(6,12)。
- **Turn 12**：Dorcas→(8,14) 上桥；Sain→(7,13)。敌方阶段 Axereaver 向 Dorcas 进攻。
- **Turn 13**：Dorcas 在桥头 (8,14) 用 Iron axe 迎击 (8,15) 的 7 HP Axereaver，命中并击破；**Dorcas 升级：HP 上限 30→31**，Left 4→3。敌方阶段另一把 Axereaver 把 Dorcas 砍到 **8/31**。
- **Turn 14（第一次尝试）**：Sain 绕到 (7,15) 用 Iron lance 打只剩 4 HP 的残敌，**Hit47 落空**，反被砍到 4/22；Dorcas 仍只有 8 HP。→ **时间魔法 #3**：回 Turn 14 起点，Dorcas 使用 **Vulnerary 8→18/31**，Sain 退到 (8,12)。Turn 15 起点 **9/9 存活**。

### Turn 15–21：北绕、救援与 Wil 的 1 HP

- Turn 15：Dorcas→(8,13)，Sain→(9,12)。
- Turn 16：Sain→(10,12)，Dorcas→(9,12)，Rath (6,5)→(7,7)，Wil (4,10)→(5,12)。
- Turn 17：Sain→(11,11)，Dorcas→(10,12)，Wil→(6,12)。
- Turn 18：Sain→(11,10)，Dorcas→(11,11)。
- Turn 19：Sain→(12,10)，Dorcas→(11,10)，Wil→(7,13)。
- Turn 20：Sain→(13,10)，Dorcas→(12,10)，Wil→(8,14) 上桥。敌方阶段，一名 Reaver 敌人摸到桥下，把 Wil 从 8/23 砍到 **1/23**。
- **Turn 21**：Wil 先退到 (9,12)；**Dorcas (12,10)→(10,12) 用 Rescue 把 Wil 背起来**（Aid13 > Wil Con6）。Wil 被抱在 Dorcas 怀里，不再暴露在刀口下。

### Turn 22：Dorcas 背着 Wil 反杀 4 HP 敌人

- 敌方阶段，Reaver 追到 (9,12)，把 Dorcas 砍到 **11/31**。
- **Turn 22**：Dorcas 背着 Wil 在 (10,12) 用 Iron axe 对 (9,12) 的 4 HP Lancereaver 敌人——预测 **Hit99 / 14 伤害**，命中击破，**Left 3→2**，Dorcas EXP 27→44。
- 此时场上只剩 **(13,14) 的最后一名重甲** 与 **(12,15) 的 Boss Yogi HP25**。

### Turn 23–32：只有 Lyn 走得上那条路

这是重打里最荒诞也最关键的一段：Dorcas、Wil、Rath 一次次试图从 (10,12) 往东/往南走都被地形挡住，Sain 走到 (14,9) 发现是河边断头路；Erk 在 (6,7) 周围试了七八个方向也全部“不可达”。翻看旧时间线的站位才发现——**原来一直是 Lyn 在走 (10,12)→(11,12)→(12,12) 这条只有她上得去的路**；而重打时 Lyn 还留在 (1,4)，根本没动过。

- **Turn 21 之后** Dorcas 把 Wil 放下在 (9,12)（Drop → 确认）。
- **Turn 26**：Lyn 终于从 (1,4)→(3,3)。
- **Turn 27**：Lyn (3,3)→(4,5)。
- **Turn 28**：Lyn (4,5)→(2,5)。
- **Turn 29**：Lyn (2,5)→(3,8)。
- **Turn 30**：Lyn (3,8)→(3,11)。
- **Turn 31**：Lyn (3,11)→(5,12)。
- **Turn 32**：Lyn (5,12)→(7,13)；Dorcas 从 (10,12) 退到 (10,11) 让路（该格是 Forest，地形框会遮住状态；用逐格光标跟踪绕过）。

### Turn 33–36：Lyn 的右路，与 Boss 的 25→0

- **Turn 33**：Lyn (7,13)→(10,12)。
- **Turn 34**：Lyn (10,12)→(11,12)。
- **Turn 35**：Lyn (11,12)→(12,12)。
- **敌方阶段（Turn 35→36）**：最后的 Knight (13,14) 用 Swordreaver 攻击 Lyn，Lyn **20→6/20**；但 **Mani Katti 反击将其击破** → **Left 2→1**，全场只剩 Boss Yogi。
- **Turn 36**：Lyn (12,12) 移到 (12,14)，面对 (12,15) 的 Yogi。预测画面：

  | | HP | Mt | Hit | Crit | 武器 |
  |---|---:|---:|---:|---:|---|
  | **Yogi** | 25 | 14 | 23 | 0 | Axereaver |
  | **Lyn** | 6 | **15×2** | **100** | **23** | Mani Katti |

  Mani Katti 的 15×2 正好是 30 点伤害；Yogi 的反击只有 23% 命中。Lyn 第一击把 Yogi 打到 10 HP，Yogi 反击 **MISS**，第二击 **15 → 0**。

**Yogi 的遗言：**“Lord Lundgren... I've failed you...”

随后是 Chapter 8 尾声。**Turn 36，9/9 全员存活——包括 Kent，也包括那个只剩 1 HP 的 Wil。** 屏幕上出现 `Ch. 8: Vortex of Strategy` 的存档画面，确认写入 `saves/gba/FE7.sav`；继续对白后进入 **Chapter 9: A Grim Reunion**。

---

## 4. 通关时九人名单

| 角色 | 通关 HP | 备注 |
|---|---:|---|
| **Lyn** | 6/21 | EXP38；承担 (10,12)→(11,12)→(12,12)→(12,14) 的右路孤军；反击击杀最后的 Knight，并亲手用 Mani Katti 15×2 击破 Boss Yogi |
| **Kent** | 22/22 | 时间魔法 #1 救回来的骑士；前期退守 Forest，Turn 7–8 打残 (6,4) 敌人 |
| **Sain** | 10/22 | 前期连杀 Cavalier / Archer；Turn 14 的 Hit47 失手后改退守，被时间魔法 #3 保住 |
| **Florina** | 17/17 | 这次没有被派去单挑重甲，留在后方；全程安全 |
| **Wil** | 1/23 | Turn 8 升级到 HP 上限 23；Turn 20 被砍到 1 HP，被 Dorcas 用 Rescue 背起，Turn 22 又与 Dorcas 一起反杀（站在背上输出的是 Dorcas；Wil 在鞍上等到了黎明） |
| **Dorcas** | 11/31 | 本线 MVP：Turn 13 斩 Axereaver 升到 HP 上限 31；Turn 14 喝药扛线；Turn 21 背 Wil；Turn 22 背着他击杀 4 HP 残敌；EXP44 |
| **Erk** | 13/18 | Turn 3 被 Serra 从 1 HP 救回；Turn 8 在 (5,4) Fire 收掉 (6,4) 敌人；后半程被山地困住，但一直活着 |
| **Serra** | 7/17 | 时间魔法 #2 救回来；Turn 6 在 (3,4) 把 Dorcas 15→27；此后退居安全位 |
| **Rath** | 11/26 | 前期 Short bow 收掉 (6,7) Mage；后半程守在山边，活着看完了结局 |

没有一个人的名字是灰的。这是 Chapter 8 第一次 **9/9 全员存活通关**。

---

## 5. 战术记忆

1. **读档重来不是羞耻，是这次冒险的一部分。** 三次时间魔法分别救了 Kent（Turn 2）、Serra（Turn 5）、以及 Turn 14 的 Dorcas + Sain；全都在日记里明写了。
2. **Reaver 武器会反转三角。** 对拿 Axereaver 的 Knight，Dorcas 的斧头只有 Hit62；对 Lancereaver，Sain 的 Iron lance 也只有 Hit47。反而 Dorcas 用 Iron axe 对 Lancereaver（或其它组合）时有 Hit99——**每一次开打前看预测，不要凭名字猜**。
3. **远程先手 / 治疗要算敌方的下一步。** Serra 在 (3,6) 治疗后死亡，退到 (2,3) 就活了；Dorcas 喝药到 18/31 才扛得住 Turn 14 的反击。
4. **Rescue 是移动的掩体。** Wil 只剩 1 HP 时被 Dorcas 背走，敌人无法再选中他；背人者依然可以攻击，亲手把追兵砍死。
5. **地形与路线会被“移动类型/所在格”限制。** (11,12)/(12,12) 这条线只有 Lyn 走得上去；Sain 的东侧 (14,9) 是死路；Dorcas 能走的桥是 (8,14)→(8,13)→(9,12)→(10,12)→(11,11)→(11,10)。探路失败时不要硬撞——换人、换格、翻旧线站位。
6. **工具层的坑也写下来：** 光标经过 Peak / Forest 时 `status` 会把地形弹窗误判成 `dialogue`，`cursor` 变成 `null`；逐格用 `cursor-move` 把光标移到 Plain，必要时手动跟踪坐标即可恢复。这不是游戏卡死。

---

## 6. 存档、截图与恢复

- **最新检查点：** `saves/states/ch9_retry_01_turn1_start.sav`（Chapter 9 Turn 1，10 人出战，HP 全满）
- **通关存档界面：** `saves/states/ch8r_77_chapter8_clear_save_menu.sav`；保存后 `saves/states/ch8r_78_chapter8_clear_after_save.sav`
- **最终回合起点：** `saves/states/ch8r_76_turn36_start.sav`（Lyn 6/20 在 (12,12)，Left 2）
- **时间魔法三个回档点：** `ch8_09_turn2_start.sav`（→ `ch8r_01_turn2_deployed.sav`）、`ch8r_09_turn5_start.sav`、`ch8r_33_turn14_start.sav`
- **关键中段：** `ch8r_13_turn6_start_all_alive.sav`、`ch8r_17_turn8_start.sav`、`ch8r_34_turn15_start.sav`、`ch8r_47_turn21_rescue.sav`、`ch8r_49_turn22_dorcas_kills.sav`、`ch8r_74_turn35_start.sav`
- **通关存档：** `saves/gba/FE7.sav`（32,768 字节，2026-12-18 14:41 更新）
- **高亮截图（8 张）：** `screenshots/highlights/chapter8_retry/` 与 `highlights.json`
- 旧时间线的 8 人存活记录（`ch8_01`–`ch8_08` 旧图、`ch8_123_turn43_start.sav` 等）保留作对照，不再作为当前进度。

**Chapter 8: Vortex of Strategy — 9/9 全员无损 CLEAR（Turn 36）。**

---

## 7. 截图

1. **Sain vs (2,8) Cavalier** — Turn 7，18×2 / Hit88。
   ![Sain vs Cavalier](../screenshots/highlights/chapter8_retry/ch8r_01_sain_vs_28.png)
2. **Dorcas vs (8,15) Axereaver** — Turn 13，桥头的 7 HP 残敌，命中并升到 HP 上限 31。
   ![Dorcas vs Axereaver](../screenshots/highlights/chapter8_retry/ch8r_02_dorcas_vs_815.png)
3. **Wil vs (6,10) Iron bow** — Turn 11，Hit92 / 9 伤害，击破后升级。
   ![Wil vs Iron bow](../screenshots/highlights/chapter8_retry/ch8r_03_wil_vs_610.png)
4. **Dorcas Rescue Wil** — Turn 21，Aid13 / Con6，把 1 HP 的 Wil 抱离刀口。
   ![Rescue prompt](../screenshots/highlights/chapter8_retry/ch8r_04_rescue_wil.png)
5. **Dorcas（背 Wil）vs (9,12) Lancereaver** — Turn 22，Hit99 / 14 伤害，Left 3→2。
   ![Dorcas vs Lancereaver](../screenshots/highlights/chapter8_retry/ch8r_05_dorcas_vs_912.png)
6. **Lyn vs Boss Yogi** — Turn 36，Lyn HP6，Mani Katti **15×2 / Hit100 / Crit23**；Yogi 反击 Hit23。
   ![Lyn vs Yogi](../screenshots/highlights/chapter8_retry/ch8r_06_lyn_vs_boss.png)
7. **通关存档界面** — `Ch. 8: Vortex of Strategy`，PLAY TIME 23:50.15，存档写入 `FE7.sav`。
   ![Chapter 8 clear save](../screenshots/highlights/chapter8_retry/ch8r_07_clear_save.png)
8. **Chapter 9: A Grim Reunion，Turn 1** — Lyn HP21/21，Seize gate；10 名出战单位满血。
   ![Chapter 9 Turn 1](../screenshots/highlights/chapter8_retry/ch8r_08_ch9_turn1.png)
