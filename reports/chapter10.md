# Chapter 10: The Distant Plains — 终章通关

> **结果：Turn 118，Lyn 在 (2,16) 的 Seize gate 选择 Seize，Chapter 10 CLEAR。**
> **12 / 13 存活：Serra 在 Turn 79 敌方阶段阵亡；其余 Lyn、Sain、Kent、Florina、Wil、Dorcas、Erk、Rath、Matthew、Nils、Lucius、Wallace 均存活。**
> PLAY TIME **28:59.08**；通关存档写入 `saves/gba/FE7.sav`，备份 `saves/gba/FE7_ch10_clear.sav`，模拟器状态 `saves/states/FE7_ch10_clear.sav`。
> 正式时间魔法：**Chapter 10 4/5**（Lucius T13、Serra T71d、Lyn T105、Wallace T107；仅“已阵亡→回档”计入）；Ch8 2/5、Ch9 2/5、Ch10 4/5。ENDING：“Here ends Lyn's story.”

## 一、终章概况

Chapter 10 是 Lyn 篇的最后一战，地图由河流、桥、雨战、守门的 Boss Lundgren 与 Seize gate (2,16) 组成。雨从 Turn 31 起持续，平原地形成本 2、装甲单位的移动更慢；河对岸的 Boss 站在 Seize gate 上，站在 Gate 上每回合回复约 3 HP。队伍从东北角出发，分头吸引了大量敌人火力；Wallace 从右侧桥梁一路向西南，Lyn 随后从东侧长距离步行赶到 Boss 旁。

正式时间魔法账本（本章）：**4/5**
1. **Lucius Turn 13 阵亡** → 读回 `ch10_retry_30_t13_lyn102.sav` 并让 Serra 治疗。
2. **Serra Turn 71d 被 Flux 击杀**（(13,7)）→ 读回 `ch10_retry_151_turn63b_start.sav` 重排。
3. **Lyn Turn 105 被 Boss 击杀/GAME OVER** → 读回 `ch10_retry_277_t105_lyn_crit_boss20.sav`。
4. **Wallace Turn 107 被 Javelin 击杀** → 读回 `ch10_retry_282_t107_start.sav`。

（途中大量菜单误触、不可达目标、阵亡前的 preventive 回退均为悔棋，不计入时间魔法。）

## 二、关键战役：Wallace 过桥

- 前期受雨战限制，Wallace 每回合只能前进 1–2 格。Turn 70 左右还在桥头；Turn 74 从 (13,11) 左移到 (11,11) Bridge，Turn 75–76 又到 (10,11)/(8,11)，真正跨过西侧桥。
- 随后由 (8,11) → (8,13) → (6,13) → (4,13) → (4,15) → (4,16)，Turn 82 到达 Boss 附近；Boss 登场对白：“This is my realm, and you've entered without my permission.”
- (2,17) 的敌人被引出/消失后，Wallace 从 (4,16) 绕下方经 (3,17)/(2,17) 到达 Boss 下方相邻格，Turn 83 用 Iron axe 首次命中 Boss（35→29）；升级后 HP 上限变为 35。

## 三、Serra 的阵亡与“不回档”的决定

- Turn 78e 敌方阶段后 Serra 的阵亡对白：“Ouww! This can't be happening! Why me!?” / “...I'll see you later.”
- 当时全队 13 人、存读档账本 Ch10 2/5。**决定不再回档**，接受 Serra 阵亡，队伍以 12/13 继续推进；因此本次不计入正式时间魔法。
- 她的阵亡使 Boss 战失去治疗者；Wallace 之后数次只剩 1–2 HP，靠 **Fort (5,16) 每回合 +7 HP** 回复，才把战线续上。

## 四、Boss 战：Wallace 的交换与“锁血”

- Wallace 与 Boss 在 (2,17)/(2,16) 相邻：Wallace 每次约 7 伤害、74 命中、4 暴击；Boss 用 Silver lance 反击/主动攻击时约 9–16 伤害，用 Javelin 时对 Wallace 只有 1 伤害。
- Turn 83–84 Wallace 将 Boss 从 35 打到 25→14，但 Wallace 自己也从 30 掉到 2；于是先撤退，让 Wallace 在 Fort (5,16) 满血，并带 Lyn 一起撤离。Boss 则在 Gate 上回到 35。
- **Fort 回复机制**：Wallace 在 (5,16) 的 Fort 连续 Wait，HP 8→15→22→29→35；随后 Drop Lyn 到 (5,17)，让她自由行动。

## 五、Lyn 的千里走单骑与暴击

- Lyn 从 (16,5) 开始一路向西南：经 (16,6)/(16,7)/(14,7)/(12,7)/(10,7)/(10,8)/(10,9)/(9,9)/(9,10)/(9,12)/(8,12)/(8,13)/(7,13)/(6,13)/(6,14)/(5,14)/(4,15)/(4,16)/(4,17)，最终在 Turn 105 到达 (2,17)，站到 Boss 正下方。
- Turn 105 曾查看 Mani Katti 对 Lundgren 的预测：Lyn HP23、Mt5、Hit56、**Crit19**；Boss HP35、Mt16、Hit59。实际这一击 **暴击，造成 15 伤害**：Boss 35→20，Lyn 被反击 16 伤害降到 7 HP，EXP 29→44。
- 由于误结束回合，Boss 的 Silver lance 击杀 7 HP 的 Lyn，出现 GAME OVER；这是正式时间魔法 #3，读回暴击后的 Turn 105 状态。
- 之后 Wallace 用 **Rescue** 背起 Lyn，帮她躲过敌方阶段；Wallace 顶住 Javelin 的 1 点伤害。两者都只剩 1/7 HP 时靠 Fort 回复才重新取得战力。

## 六、最终回合

- Turn 113：Wallace 满血 35/35 站在 Fort；Lyn 被 Drop 到 (5,17)，HP7。
- Turn 114–115：Wallace 经 (4,17) 到 (2,17)，用 Iron axe 再次攻击 Boss：
  - 玩家阶段：Boss 35→28，Wallace 被 Javelin 反击 1 点（34→33）；
  - 敌方阶段：Boss 攻击、Wallace 暴击/反击把 Boss 打到 **10 HP**，Wallace 33 HP、EXP67。
- Turn 116：Wallace 再攻击，Boss 10→**1 HP**；敌方阶段 Boss 攻击 Wallace，被 Wallace 的反击击杀：**Lundgren HP0**。
  - 死亡对白后，Wallace HP25/36、EXP58；Lyn 仍 7/23。
- Turn 117：Lyn 从 (5,17) 走到 (3,17)；Wallace 从 (2,17) 等位置让开。
- Turn 118：Wallace 从 (2,17) 到 (1,17)；Lyn 从 (3,17) 走到 **(2,16)**，菜单出现 **Seize | Item | Wait**，选择 **Seize**。
- 通关对白：“We've won... At last, I can see my grandfather.” → 女王/侯爵相关结尾 → 角色结局 → **“Here ends Lyn's story. Would you like to save your progress?”** → 存档界面 `Ch.10: The Distant Plains`，**PLAY TIME 28:59.08**。

## 七、最终名单与状态

- **存活 12/13**：Lyn（7/23，EXP44）、Sain、Kent、Florina、Wil、Dorcas、Erk、Rath、Matthew、Nils、Lucius、Wallace（25/36，EXP58）。
- **阵亡**：Serra（Turn 79 敌方阶段，HP0，flags 0500）。
- **Boss**：Lundgren（General Lv5，HP0，被 Wallace 的反击击破）。
- **Flux**：仍有一个 Flux 在后方，不阻碍 Seize。

## 八、关键文件

- 通关 RAM 状态：`saves/states/FE7_ch10_clear.sav`
- 游戏内存档：`saves/gba/FE7.sav`（2026-12-19 09:40:10 更新，32768 B）；备份 `saves/gba/FE7_ch10_clear.sav`
- Seize 前存档：`saves/states/ch10_retry_309_t118_lyn_gate_seize_ready.sav`
- “Here ends Lyn's story” 存档提示：`saves/states/ch10_retry_310_here_ends_lyn_story.sav`
- 高亮：`screenshots/highlights/chapter10_retry/`（8 张 + highlights.json）
- 正式时间魔法账本：[memory/runtime_state.json](../memory/runtime_state.json)
- 规则与经验：[memory/tactics_lessons.md](../memory/tactics_lessons.md)

## 九、经验

1. **雨战+装甲**：每回合只能 1–2 格，桥是唯一有效通道；要预留数回合“行军时间”。
2. **Boss 在 Gate 上会回复**：每回合约 +3 HP；不能用低速磨血，必须在能连续输出的窗口一鼓作气。
3. **Fort 回血**：本图 (5,16) 是真实 Fort（DEF+2、AVO+20），每回合约 +7 HP；1 HP 的 Wallace 靠它回满。把残血单位放上去再结束回合，是转危为安的关键。
4. **Rescue**：残血 Lyn 可以被 Wallace 背起，敌方不能选她为目标；Boss 只会打背着人的 Wallace，且 Javelin 对 Wallace 只有 1 点。
5. **距离与武器**：Boss 相邻（1格）时会用 Silver lance 攻击/反击（对 Wallace 约9，对 Lyn 约16/24）；距离2时用 Javelin（对 Wallace 1）。不要只看面板——“站在哪里”决定伤害。
6. **不要把 1 HP 的人留在 Boss 射程2内**：这是 Wallace T107 与 Lyn T105 两次阵亡的直接原因。
7. **Mani Katti 的伤害在本作没有预期的特攻倍率**：对 Lundgren 仅5伤害，但暴击19%可造成15；可作为关键补刀，但不能单独承担全部输出。
