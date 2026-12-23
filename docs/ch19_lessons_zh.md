# 第19章《龙之门》教训、攻略与当前进度（restart-04 T8）

> 日期：2026-12-24　存档：`saves/states/ch19_r4_007_t8.sav`　状态：**全员存活到 T8，尚未通关**
> 永久损失：2/2（无新增阵亡；任何新阵亡都立即回载）

## 一、查到的攻略要点

- [RPGClassics Ch19](http://shrines.rpgclassics.com/gba/fe7/ch19_e.shtml)：把队伍分成两小组，各带 Lyn 或 Eliwood；留人保护 Merlinus；快速走右侧宝箱房，堵住东侧房间下方楼梯，让盗贼不能逃；用 Lyn/Eliwood 说得 Legault，再让 Legault 偷 Member Card。宝箱：Luna、Blue Gem、Barrier、Guiding Ring、Brave Bow；敌人掉落：Silver Bow/Door Key、Chest Key、Door Key×2、Short Spear、Halberd、Armorslayer。增援：T1 左上是 Legault；T4-T6 多个楼梯刷弓/法/佣兵/盗贼；T8-T9 左下角两波飞马。
- [IGN Ch19](https://www.ign.com/wikis/fire-emblem/Chapter_19:_Dragon%27s_Gate)：Legault 可由 Eliwood 或 Lyn 说得；打 Darin 可先用高防单位远程（Hand Axe/Spear）磨，让他切 Hand Axe 后近战收尾。
- [StrategyWiki](https://strategywiki.org/wiki/Fire_Emblem/Dragon%27s_Gate)：Darin 为 Lv5 General HP34 / DEF15 / RES13，银枪+Hand Axe；Cameron 是带 Halberd 的圣骑士，别让骑兵/低血单位贴脸。
- [FireEmblemWiki](https://fireemblemwiki.org/wiki/Dragon%27s_Gate_(chapter))：Darin 被击败后全部增援停止；T7 的盗贼带 Member Card（仅此一件）；本章地形是房间/走廊/可破坏墙，别只走一条中线。

## 二、本线（restart-04）实际打法

1. **出发前先 Trade 重装**（T1 中段，E14 已死）：
   - Oswin 7,18 ← Kent 的 **Javelin**（1-2 格枪，Thunder 不可用）
   - Lowen →9,19 ← Sain 的 **Iron sword**（Lowen 原本空手）
   - 立刻多出两名能攻击的战斗力。
2. T2：Lyn 6,16→6,13 用 Mani Katti 杀 E13；Oswin→6,16、Hector→6,14、Eli→6,17、Lowen8,17、Sain7,18、Kent6,19、Wil8,18。
3. T3：Oswin Javelin 杀 E9（升 Lv20）；Wil→7,21 Ironbow 打 E6；Kent→6,19 Steel sword 打 E6；Sain→7,20 Steel lance 杀 E6（升 Lv10，得 Silverbow）；Lyn 后撤 5,16；T4：Lyn 5,16 反杀 E7 得 Armorslayer（满包 Mani Katti 送 Merlinus）；Oswin 杀 E10 得 Door Key。
4. T5：Lowen 6,15 Iron sword 杀 E23；Hector 6,14 顶。T6：Lowen Rescue Hector、Kent Rescue Eli、Sain Rescue Lyn（三 Lord 都背着走，避免被弓手点杀）；Wil→12,21；Oswin→6,14。
5. T7：Sain→11,20、Kent→10,21 背人挡路，保 Wil 12,21；E13（Steelbow）被引到 8,21，Kent 被打到 HP6。

## 三、核心教训（已写入 experiences EXP-017..020）

1. **先重装再推进**：随机/继承到不可用武器（Hector Longsword 是剑、Oswin Thunder 是书）或空手时，Attack 菜单会缺失；用 Trade/Supply 把枪给重甲、剑给骑兵，能多 2 名以上输出。
2. **被背的 Lord 安全，但不要把所有战力都变成搬运工**：三 Lord 全被 Lowen/Kent/Sain 背着时，只剩 Oswin/Wil 能攻击；T7 打不动 E13 正是此因。应尽早把低血 Lord 放到安全后排，由盾卫掩护。
3. **必算弓手“移动+射程”**：Ch19 的 Steelbow/Longbow 弓手 mov≈6、range2-3；左下 T5 增援的 E13（Steelbow）会追到 x8-10,y21，把 HP1 的 Eli、HP4 的 Lyn、HP7 的 Wil 从 12,21 点杀。这是本线 Eli/Wil 多次阵亡的主因。
4. **Rescue 后的操作**：选完目标会回到蓝色移动范围，需要再按 **A→Wait** 结束该单位；被 **Drop** 出来的单位带 flags=0x2（已行动），当回合不能 Attack。
5. **别只挤在 x6 窄道磨血**：r3 线的 T10 全员残血（Eli1/Hector3/Oswin6/Sain2/Lowen7）加 31 敌，难以续推。更接近攻略的做法是分队、快速走右侧/东宝箱房，堵楼梯、说得 Legault、偷 Member Card，再用宝箱的 Brave Bow 等增强。
6. **Cameron 与特效武器**：Cameron 的 Halberd 对骑兵极痛；Mani Katti/Rapier 对骑兵重甲有效，Armorslayer 对重甲有效（Lyn 杀 E7 后取得）。不要用残血骑兵去接 Halberd。

## 四、当前最佳/备选

- **r4 T8**（当前，`ch19_r4_007_t8.sav`）：红28，全员存活；Eli10,21 HP1 被 Kent10,21 HP6 背；Hector6,15 HP16 被 Lowen6,15 HP25 背；Lyn11,20 HP4 被 Sain11,20 HP24 背；Oswin6,14 HP37 Lv20；Wil12,21 HP7；Merlinus11,21 HP20。
  - T8 威胁：E13(8,21 HP22 Steelbow) 可射 Kent(10,21,HP6) 或 Wil(12,21,HP7)；E4(14,20)/E23(14,19)也压向 Wil；E10(6,12)/E18(6,13)/E19(6,11) 在 Oswin 前方。
  - T8 已试：Sain→9,20 Drop Lyn 到 8,20（邻 E13）；Lyn 被 Drop 后 flags=0x2 不能行动，Sain 行动结束；未解 Kent/Wil 的射程问题。
  - 建议下一步：**回载 T7**（`ch19_r4_006_t7.sav`），在 T7 就把 Kent+Eli、Wil 移到 E13 的 6+2 射程外（或先杀 E13）；T7 的 Oswin 稳定 Javelin 打 E18（20→2），T8 优先清残血弓手；不要再把 HP6 的 Kent / HP7 的 Wil 留在 E13 射程 2 内。
- **备选 r3 T10**（`ch19_r3_018_t10.sav`）：全员存活但全体残血、31 敌。

## 五、结论

- 本次完成了 **T1→T8 零阵亡**的重新推进，并修正了 r3 的两个关键问题（武器未重装、三 Lord 各自暴露），但 **尚未通关**。下一步需从 T7/T6 回载，解决 E13 与三 Lord 被背导致的输出不足，再继续向王座推进。
