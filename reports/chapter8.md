# Chapter 8：Vortex of Strategy（漩涡般的战略）

> 目标：**Defeat enemy（清光敌人）**。地图 15×18。最终通关回合：**Turn 43**。通关用时（游戏内存档显示）：**23:50.15**。  
> 最终时间线：**8 人存活，Kent 阵亡**。通关时存活：Lyn、Sain、Florina、Wil、Dorcas、Erk、Serra、Rath。  
> 真实游戏内存档：`saves/gba/FE7.sav`（2026-12-18 02:11:17 更新，32,768 字节；副本 `saves/gba/FE7_ch8_clear.sav`）。  
> 下一个检查点：`saves/states/ch9_01_preparations.sav`（Chapter 9: A Grim Reunion 的准备画面）。

---

## 1. 这一章为什么打了这么久

Chapter 8 的地形是整场战役里最折磨人的：地图中央一条**山脊**把西部出身地和东部战场隔开，南边还有**河流 + 只有两格的桥**。

- 北边的 Lyn、Sain、Wil、Serra、Florina 一开始几乎被山脊困住；Lyn 甚至无法从 (1,4) 直接走到 (3,5)/(4,5)。
- 南边看起来能走，但 (1,5) 是 **Cliff**，(2,4)/(2,6) 等关键格也不可达；Serra 想把治疗送上前线，试了很多次才找到 **经 (3,3)→(2,5)→(2,8)** 的绕行线路。
- **桥 (8,14) 不是向东走，而是要先向北**：`(8,14)→(8,13)→(9,12)→(10,12)` 才是正确的过河路线；从 (8,14) 直接去 (9,13)/(9,14)/(11,14) 都走不通。
- 右路的守卫是 **Axereaver 重甲骑士**（(11,14)、(11,16)、(13,14) 一带）与 Boss **Yogi（Knight，HP25，Axereaver）**。对剑/枪系角色来说，Axereaver 会反转武器三角，连 **Lyn 的 Mani Katti 都只有 1×2 伤害**；物理枪（Florina Slim lance）对 Boss 甚至是 **0 伤害**。

这些地形和武器机制，让这一章既有大量“探路”回合，也有多次读档重排。

---

## 2. 关键时间线

### Turn 1–2：Cavalier 的夹击与 Kent 的阵亡

- Chapter 8 出战 9 人：Lyn、Sain、Kent、Florina、Wil、Dorcas、Erk、Serra、Rath。
- 两名 Cavalier 从 (1,7)/(2,8) 压上来。Turn 2 敌方阶段两人集火 **Kent**，Kent 从 HP22 被打到 0，**阵亡**（Lv5，EXP72）。
- 这是最终时间线接受的伤亡；之后的很多回合都在围绕“只剩 8 人”打。

### Turn 3–4：Sain / Erk / Dorcas 的反击

- Turn 3：**Sain** 在 (2,7) 用 Iron sword 击破 (2,8) 的 Cavalier；**Erk** 在 (2,6) 用 Fire 打残 (1,7) 的 Cavalier；**Dorcas** 从 (3,8) 移到 (1,8)，用斧头收掉它 → **Left 12→10**。
- Turn 4：**Erk** 原地 Fire 击破 (3,7) 的 6 HP Soldier（Mt11×2，Hit83）→ Left 11→10；Dorcas 的 Hand axe 打 (2,9) Archer HP7 未命中；**Wil** 移到 (3,8) 用 Iron bow 击破残血 Archer（Mt10，Hit94）→ Left 9。
- Rath 在 (7,7) 用 **Vulnerary** 把 HP 11→21。

### Turn 6–8：Dorcas 的爆发与左路清场

- Turn 6 前后，Rath 继续用药，Dorcas 在 (1,8) 附近连续击杀逼近的敌兵；敌方阶段 **Erk** 从 HP10 掉到 1/18，但 EXP 从 31 涨到 42（反击也有收获）。
- Turn 7：**Rath** 在 (7,7) 再用药 9→19；**Dorcas** 在 (1,8) 用 **Hand axe** 对 (2,9) 的 Iron lance 敌人：Mt11×2 / Hit92，击破 → Left 10→9；敌方阶段又带走一名敌人，Dorcas **EXP 47→89**。
- Turn 8：**Erk** 移到 (2,8)，Fire 对 (2,10)（Mt11×2，Hit100）击破；**Rath** 在 (7,7) 用 Short bow 击破 (7,5) 的 Iron axe 敌人 → **Left 8→6**。
- 这一段结束时：Dorcas 30/30（EXP89）、Wil 22/22、Sain 9/22、Erk 10/18、Serra 7/17、Rath 15/26、Florina 18/18；Kent 是唯一阵亡者。

### Turn 9–13：Mage、Rath 的 Short bow 与 Florina 的第一次远征

- **Rath** 在 (5,7)→(5,6) 用 Short bow 攻击 (6,7) 的 Mage：先手击破（Left 6→5），但被火球反到 **HP3**。
- **Florina** 从 (1,2) 飞到 (5,5)，用 **Rescue** 把 Rath 背起来（Aid16 ≥ Con8）；之后她带着 Rath 飞行作战。
- 她飞到 (9,7)/(9,8) 用 Slim lance 打 ballista，把它从 HP18 磨到 13、8、3，最终在 Turn 21 于 (9,10) 击破 (9,11) 的 ballista（Left 5→4）。期间她多次被打到 6–7 HP，需要飞回 (3,3) 让 **Serra** 用 Heal 杖回满（7→18）。
- 一次过深的尝试让 Florina 在敌方阶段阵亡并丢下 Rath，已读档重排；最终时间线避免了这一点。

### Turn 26–34：分兵南下，绕桥北上

- **Turn 26**：侦察到右路是 Axereaver 骑士后，放弃 Florina 单人强攻，开始执行“步兵绕南线”的方案：
  - Turn 26：Dorcas (1,8)→(1,10)；Erk (2,8)→(2,10)；Sain (1,6)→(1,9)；
  - Turn 27：Dorcas→(4,11)；Sain→(4,10)；Erk→(4,12)；Wil→(3,10)；Serra→(2,5)；Lyn→(3,3)；
  - Turn 28：Dorcas→(7,13)；Sain→(7,12)；Erk→(7,14)；Wil→(6,12)；Serra→(2,8)；Lyn→(2,5)；
  - Turn 29：**Dorcas** 在 (7,13) 用 Hand axe 击破 (7,15) 的残血 Knight（Mt12，Hit91）→ **Left 3→2**，升到 HP30/31、EXP9。
  - Turn 30–33：Erk 让出桥位 (7,14)→(7,15)→(8,14)；Dorcas 上桥 (8,14)→(8,13)→(9,12)→(10,12)，找到真正通向东北的路线；
  - Turn 34：Lyn→(5,12)；Serra→(5,10)；Dorcas 留在 (10,12)。

### Turn 35–38：最后的 Knight

- Turn 35：Lyn → (7,13)。Turn 36：**Dorcas 从 (10,12) 移到 (11,11) 让路**，Lyn 得以进入 (10,12)。
- Turn 37：Dorcas → (11,10)；Lyn → (11,12)。Turn 38：Lyn → **(12,12)**。
- **Turn 38 敌方阶段**：最后的 Knight (13,14) 用 Swordreaver 攻击 Lyn；Lyn HP20→**6/20**（受伤14），但 **Mani Katti 反击将其击破** → **Left 2→1**。全场只剩 Boss Yogi。

### Turn 39–43：Boss Yogi，最后 5 点血

Boss Yogi（HP25，Knight，Axereaver）在 (12,15)。

- **第一次（失败）尝试**：Lyn 在 (12,14) 对 Boss 的预测是 **Boss HP25 / Mt14 / Hit23 / Crit0；Lyn HP6 / Mt1×2 / Hit100 / Crit23**。Mani Katti 即便对重甲，面对 Axereaver 也只有 1×2；Lyn 只有 6 HP，根本赌不起 23% 的 14 点反击。攻击被取消。
- **Erk 的 Fire**：Turn 41，Erk 从 (10,14)→(11,14)，用 Fire 打 Boss（预测：**无反击，Mt10×2，Hit98，Crit1**）→ 造成 **20 点伤害**，**Boss HP25→5**！Erk 只剩 1 HP，但安全地站在两格之外。
- Boss 没死，还在敌方阶段从 (12,15) **搬到了右下角 (14,17)**。
- Turn 42：Lyn 走到 (13,15)；Florina 飞到 (13,12)。Turn 43：Florina 试 Slim lance（预测 **Mt0**，完全打不动；攻击取消）；Erk 从 (11,14)→**(13,16)**，再次对 (14,17) 的 Boss 用 **Fire**（Mt10×2 / Hit98，无反击）——**击破！**

**Boss 倒下的台词：**“Lord Lundgren... I've failed you...”

随后进入 Chapter 8 通关剧情、存档画面（`Ch. 8: Vortex of Strategy`，PLAY TIME **23:50.15**），再推进到 **Chapter 9: A Grim Reunion** 的准备画面。

---

## 3. 最终队伍（Chapter 8 通关时）

| 角色 | 定位 | 最终 HP | 备注 |
|---|---|---:|---|
| Lyn | 领主 / Mani Katti | 6/20 | EXP68；反杀最后的 Knight；对 Axereaver Boss 伤害被压到 1×2 |
| Sain | Cavalier | 9/22 | EXP63；前期击破 Cavalier、后期让路/跟进 |
| Kent | Cavalier | 0/22 | **阵亡**（Turn 2 敌方阶段，Level 5 EXP72） |
| Florina | Pegasus Knight | 18/18 | Lv2 EXP57；Rescue Rath，磨 ballista，最后飞到 Boss 旁但 Slim lance 对 Boss 0 伤害 |
| Wil | Archer | 22/22 | EXP39；Turn 4 击破残血 Archer |
| Dorcas | Fighter | 30/31 | EXP9（曾到 Lv6？）；Hand axe 手斧连斩多名 Knight，EXP89 的前线 MVP |
| Erk | Mage | 1/18 | EXP42；Fire 对 Boss 一战打出 20 伤害，是真正的 Boss 杀手 |
| Serra | Cleric | 7/17 | EXP45；多次 Heal Florina（7→18），让空中循环成立 |
| Rath | Nomad | 3/26 | EXP47；击破 Mage、发动 Short bow；3 HP 时被 Florina Rescue 保住 |

---

## 4. 战术教训

1. **先看武器三角，再谈“克制”**：Mani Katti 虽然是 Lyn 的王牌、对重甲/骑兵有效，但 **Axereaver 会反转武器三角**，让 Lyn 对 Boss 的伤害变成 1×2；Florina 的 Slim lance 更是 0。这一章的 Boss 教训就是：**魔法和高命中弓，比单纯堆“特效武器”更可靠**。
2. **Fire 的射程是安全阀**：Erk 只有 1 HP，但站在 2 格外对 Axereaver Knight 使用 Fire，Boss 完全无法反击；20 点伤害直接把 25 HP 的 Boss 打到只剩 5。
3. **地形路线需要实测**：同一张图，走错一格就整回合白费。`(8,14)` 桥只能向北接 `(8,13)/(9,12)`；`(1,5)` 是 Cliff；Serra 的最初可达区域是 `(2,3)→(3,3)→(2,5)`，而不是直线南下。
4. **救援（Rescue）是保命手段**：Florina 背着 3 HP 的 Rath 飞行，Rath 就能在安全位置输出/存活；Rath 一度被打到 3 HP，是 Rescue 让这条时间线保住。
5. **及时读档止损**：中段多次出现“阵亡一条时间线”的情况（Rath 9→0、Wil 11→0、Florina 6→0、Lyn 6→死）。最终采用两条读档：Turn 31 的较优线、Turn 51 之前的 Florina 撤退线；把不可接受的损失全部剪掉。

---

## 5. 存档与截图

- **游戏内存档**：`saves/gba/FE7.sav`（2026-12-18 02:11:17）；副本 `saves/gba/FE7_ch8_clear.sav`
- **通关状态**：`saves/states/ch9_01_preparations.sav`（Chapter 9 准备画面，PLAY TIME 23:50.15）
- 关键检查点：`ch8_118_turn41_boss5.sav`（Boss 5 HP）、`ch8_120_turn42_start.sav`（Boss 逃到 14,17）、`ch8_123_turn43_start.sav`（击杀回合起点）
- 高亮截图：见 `screenshots/highlights/chapter8/`（8 张 + highlights.json）
- 通关存档截图：`screenshots/highlights/chapter8/ch8_07_clear_save.png`
- 下一章准备截图：`screenshots/highlights/chapter8/ch8_08_ch9_preparations.png`

**Chapter 8: Vortex of Strategy — CLEAR.**
