# 第15章《卡琳的贵妇人》攻略笔记（Noble Lady of Caelin）

> 整理时间：2026-12-20 晚间。用于回应“这一关是不是有增援？看看简介/攻略，再重新读档去打”。
> 外部攻略只作机制参考；具体坐标/战况仍以 mGBA 实时只读内存与截图为准。

## 一、章节基本情报

- 章节：第15章 Eliwood's Tale **Noble Lady of Caelin**（卡琳的贵妇人）。
- **胜利条件：Seize gate（占领城门）**。
- **失败条件：Eliwood、Hector 或 Lyn 任意一人阵亡**。
  - 重要：**绿色 NPC 琳（Lyn）阵亡也会 GAME OVER**。她现在只有 3/24 HP，不能放敌人漏到她身边。
  - Rebecca、Matthew 等普通队员阵亡不会立刻 GAME OVER，但会永久少人，因此也要保住。
- Boss：**Bauker**，Knight Lv18，HP31，Str13，Skill10，Spd4，Lck4，**Def11**，Res11，Con14，Mov4；武器 **Javelin（1–2 格）**；**站在城门上不移动**。
- **击败 Boss 会停止之后所有的增援**。所以本关的正解不是清完增援，而是：**稳守 / 清掉挡路敌 → 用破甲武器斩首 Bauker → Eliwood 占 gate**。
- 破甲手段：**Heavy Spear（南边村庄）**、**Wolf Beil（Hector）**、**Rapier（Eliwood）**、魔法/高攻斧系。Augury 也提示“lances、forest、magic、rapiers and hammers”。

## 二、增援机制（已核实）

Eliwood Normal（本存档为 19 初始敌，符合 Normal）：

| 出现时间（玩家阶段前） | 增援 |
|---|---|
| Turn 3、Turn 4 | 各 1 名 Brigand（Lv3，Iron Axe，从山/西南一带） |
| Turn 5、Turn 6 | 各 1 名 Mercenary（Lv4，Iron Sword）+ 1 名 Cavalier（Lv4，Iron Lance），从城堡附近堡垒 |
| Turn 6 | 1 名 Brigand（Lv4，Iron Axe，东南角） |
| **Turn 10–13** | **每回合 2 名 Cavalier（Lv3/4，Iron Lance），从西北角/起始位置附近出现** |

- 合计最多 15 名增援（3 Brigand + 2 Mercenary + 10 Cavalier），加上初始 19 名，理论最多 34 名；**击败 Boss 后停止**。
- Hard 模式会提前 1 回合且有更多敌人；本线实际观察：初始 19、Turn4 后 +2、Turn5 后 +3、Turn11 后 +1、Turn12 后 +2、Turn13 到 19，与 Normal 的“Turn10–13 从西北角来 2 Cavalier/回合”吻合。
- **西北角 10–13 回合的 2 名 Cavalier 是上一轮 Rebecca、Matthew 阵亡的主要原因**：他们会从后方向脆皮扑来。必须预先在后卫留人/把脆皮撤到安全纵深。

## 三、我方与资源要点

- 起始蓝方 11 人：Eliwood、Marcus、Lowen、Rebecca、Bartre、Hector、Oswin、Serra、Guy、Dorcas、Matthew。
- 绿方 NPC 5 人：Lyn、Kent、Sain、Wil、Florina。**不能直接操作**；Lyn 是失败条件，必须活着。绿方会牵制东侧大量敌人。
- 村庄/道具：西南村庄 **Red Gem**；南边村庄 **Heavy Spear**（对 Boss 关键）；敌人可偷/掉落：Vulnerary×3、Lockpick、Thunder、Horseslayer（Normal 下某 Mercenary 掉落）。
- 商店：西侧武器店（剑/斧）、东侧武器店（枪/弓）、道具店（伤药/门钥匙/Heal/Fire）。
- 地形：**森林**提供回避/防御加成，是拖延骑兵和重甲的好地形；不要站在开阔平地挨围攻。

## 四、重新读档后的作战原则（restart-06，从 Turn10 起点）

> 用户明确指示：“做好攻略再重新读档去打”。读回 **restart-05 Turn10 起点**（`saves/states/ch15_275_t10_restart5.sav`）：全员 11 人存活、敌方 15 名（含 Boss）、绿方 5 人存活（Lyn HP3/24，Florina 17/17），之后 Rebecca/Matthew 的阵亡尚未发生。

1. **立刻把 Dorcas HP14→26+（Serra 治疗）**；不要让他以 14 血站在前排。
2. **不要为了收残敌而把 Rebecca/Matthew 放在敌人能到的格；Turn10–13 的西北 2 骑兵每回合都来。** 两人应在 Turn10 就向主力纵深靠拢，或由坦克卡住入口；别把 Rebecca 放 (2,3)、Matthew 放 (5,5)（这两个位置上一轮都死了）。
3. **前排用 Oswin / Lowen / Guy / Dorcas / Marcus / Bartre 当墙**；Eliwood、Serra、Rebecca、Matthew 在后。
4. 只打“贴身且能安全收掉”的敌人，不要追远敌；保留行动点给阵型。每次选择后确认敌人攻击范围。
5. **目标改为尽快破局：向 Boss Bauker 所在的 gate 推进**：
   - 先清掉堵路 / 能追到后防的敌人；
   - 保留/拿到 **Heavy Spear**，或让 **Hector（Wolf Beil）**、**Eliwood（Rapier）**参与斩首；
   - Boss 打掉后增援停止；**Eliwood 走到 gate 选 Seize** 即通关。
6. **Lyn 是失败条件**：3/24 血，绝不能再让任何敌人穿过西防线去东侧；东侧绿方交战区也别主动引怪。
7. 不因单个普通队员阵亡立刻重开；但 Eliwood / Hector / Lyn 绝不能死。若再出现大危机，先保命、退回森林/狭口。

## 五、参考来源（外部资料，2026-12-20 检索）

- [Fire Emblem Wiki — Noble Lady of Caelin（章节数据/增援/ BOSS 原始维基）](https://fireemblemwiki.org/wiki/Noble_Lady_of_Caelin)
- [RPGClassics — Chapter 15: Noble Lady of Caelin 攻略](http://shrines.rpgclassics.com/gba/fe7/ch15_e.shtml)
- [TriangleAttack — Noble Lady of Caelin（增援回合表）](https://fe7.triangleattack.com/chapters/noble_lady_of_caelin)
- [IGN — Chapter 15: Noble Lady of Caelin](https://www.ign.com/wikis/fire-emblem/Chapter_15:_Noble_Lady_of_Caelin)
- [Fire Emblem World — Chapter 15E（增援/道具/策略摘要）](https://www.fireemblemwod.com/fe7/guiafe7/ENG_capitulo15efe7.htm)
