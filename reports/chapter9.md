# Chapter 9: A Grim Reunion —— 雾里两次时间魔法，十一人一起走出凯林

> **结果：Turn 25，Lyn 在 (17,13) 的 Gate 上选择 Seize，Chapter 9 通关。**
> **11 / 11 全部存活：Lyn、Sain、Kent、Florina、Wil、Dorcas、Erk、Serra、Rath、Matthew、Wallace。**
> PLAY TIME 26:29.20；通关存档写入 `saves/gba/FE7.sav`，备份 `saves/gba/FE7_ch9_retry_clear.sav`。
> 时间魔法：**每章 5 次读档额度**。Chapter 8 使用 **2/5**（Kent、Serra；Turn14 的 Sain-Dorcas 回退是悔棋，不计）；Chapter 9 使用 **2/5**（Erk、Florina）；Chapter 10 另有 5 次（后于 Turn13 因 Lucius 阵亡用掉 1 次）。仅“发现已阵亡→回档”计入时间魔法。

## 一、雾起时，十一人站在桥前

Chapter 9 从一场雾开始。开场教学里，Lyn 的声音很短：

> “The fog's rolling in... We can't hit an enemy we can't see. Keep your eyes open, everyone!”

地图比前八章都宽，河流横在中间，一座窄桥把西岸的村庄和东岸的森林连起来。更麻烦的是，Wallace 一开始只会大笑，直到去物品栏里翻出 **Knight Crest** 才转职成 General——从那天起，这个 30 HP 的黄金甲就成了整支队伍最稳的一堵墙。

Turn 1 我们把 Lyn 送到 (3,8)，Sain 走上 (6,3)，Kent 站在 (7,10) 的桥头。雾像一层薄纱，能看到的只有几张敌脸；但它遮不住统计：Kent 被 (8,10) 的 Iron axe 敌人从 22 打到 19，Lyn 和 Sain 也各自被雾里飞来的矛擦伤。到 Turn 3，Erk 用 Fire 击破 (1,11) 的 9 HP 敌人、Serra 两次给 Erk 治疗，局面看上去还能撑住。

## 二、桥头绞肉机

Turn 5 结束前，桥头已经变成伤口：

- **Kent 5 / 22 HP**；
- **Serra 8 / 17 HP**；
- **Sain 10 / 23 HP**；
- **Wallace 30 / 34 HP** 成了唯一还能硬吃一下的墙。

那一回合我们做了三件正确的事：

1. **Serra 从 (2,10) 走到 (5,10)**，Heal 把 Kent 从 5 拉回 17；
2. **Dorcas 从 (3,6) 走到 (3,5)**，Rescue 背起 **2 HP 的 Sain**（Dorcas Aid 13 > Sain Con 9）；
3. **Florina 从 (0,9) 飞到 (6,9)**，在 (6,9) 放弃 Attack，选择 Rescue——**Aid 16 > Kent Con 9**——把 9 HP 的 Kent 抱上了飞马。

但 FE7 的骑乘单位在 Rescue 之后还会进入 **Canto / 剩余移动**界面。光标停在 Florina 身上，`status` 的坐标识别失效，我们试了三四次才靠截图看清白框：按 B 退出、固定位移到 (5,9)、按 A 弹出 `Wait`，再按 A 确认，Florina 与 Kent 才真正落到 **(5,9)**。随后 Lyn 在 (4,10) 用 Rescue 背起 8 HP 的 Serra（Aid 12 > Con 4），退到 **(3,10) Forest**。两个被抱起来的人合计只有 11 HP，却是那一回合全部的安全感。

Turn 5 的敌方阶段还是把每个人咬了一遍：Florina 17→9，Erk 18→8，Sain 10→2，Lyn 21→11，Dorcas 25→13。没有人死，但所有人都站在悬崖边。

## 三、天意的大手，第四次发动时间魔法

Turn 6 中段，Sain 只剩 2 HP，Dorcas 在 (3,5) 用 Rescue 把他背起；接下来我们想让 Erk 从 (1,10) 用 Fire 打掉 (1,11) 的 9 HP 敌人。**Erk 确实击破了它**，但同一回合为了跳过剧情对白，我连续按 A，把整段敌方阶段也点完了。战斗声停下来时：

> **Erk HP 0/18，阵亡。**

雾里安静得能听见自己的心跳。**第 3 次正式时间魔法，天意的大手拨动了时间。**

我们回到 `ch9_retry_18_t6_sain_rescued.sav`。这一次不让 Erk 留在原地攻击，而是从 (1,10) **退到 (0,10)** Wait。那场原本会从雾里补上来的攻击，没有再追上他。然后 Florina+Kent 先飞到 (2,9)，Lyn+Serra 退到 (3,10)，再用地图菜单的 End 结束回合。Erk 的火焰少了一次输出，但我们买回了一条命。

## 四、2 HP 的 Lyn 与 12 HP 的 Vulnerary

Turn 7 的 Lyn 只有 **2/21 HP**。她背后是三面追兵：(4,10) 2 HP、(3,11) 6 HP、(2,10) 9 HP。Matthew 站在 (2,11) 用 Iron sword 对 (2,10) 的 9 HP 敌人打出 **Mt7×2 / Hit84**；Erk 走到 (2,10) 用 Fire 从两格无反击清掉 (4,10)。最后只剩 (3,11) 的 6 HP Iron lance 敌人贴在 Lyn 身边。

Lyn 的 Mani Katti 对它有 **Hit69、Mt14**；若 Miss，敌人的 Hit58、Mt9 反击足以打穿 2 HP 的 Lyn。我们没赌这一刀。**Lyn 从物品栏里拿出 Vulnerary**（菜单实际顺序是 `Attack | Drop | Give | Item | Trade | Wait`，OCR 却漏了 Give；要按截图选），HP **2→12**。从此，一柄 Iron lance 再也不能一刀带走她。

Turn 8 开始后，Dorcas 背着 Sain 退到 (1,6)；但第二天清晨，雾里传来最不愿听见的对白：

> “Aaaiieee!!!!”
> “Florina!”
> “Lyn, I'm sorry. I can't go on. Take care of her! Get her to safety.”

**Florina 在 (2,9) 倒下了，Kent 被摔落在原地。** 我们读回 `ch9_retry_30_t8_dorcas_safe.sav`，这一次先让 **Florina 背着 Kent 飞回 (0,10)**，远离从雾里扑到 (2,9) 的骑兵，再结束回合。**第 4 次正式时间魔法，天意的大手发动了时间魔法。**

Turn 9 的地图亮起时，11 个人都在，但 Dorcas 只剩 **1 / 31 HP**，仍背着 **2 HP 的 Sain**，而 (2,7) 的 18 HP 弓兵就在他右边，另一个 (3,6) 的 18 HP 弓兵也在附近。Chapter 9 的两次时间魔法至此用完（按每章 5 次额度计，本章还剩 3 次）；但已付出的代价太重，我们不再轻易回档。

## 五、清掉近处的最后一波

不用读档，也能把刀口上的人抢回来：

- **Wil** 在 (3,8) 用 Iron bow 对 (3,6) 的 18 HP 弓兵：**Mt10×2 / Hit97**。双连射击破；自己被反击擦掉 4 HP，仍 19/23，EXP 14→31。
- **Wallace** 在 (2,8) 用 Iron lance 对 (2,7) 的 18 HP 弓兵：**Mt19 / Hit97**，一击击破；Wallace 毫发无伤，EXP 0→3。
- 近处敌人清空。Dorcas 在 (1,6) 把仅剩的一瓶 **Vulnerary** 灌下：**1→11/31 HP**。

那之后，战场忽然静了。只剩远处的 (16,14)、(18,14)、(13,3) 三名敌人；我们从 Turn 9 一路把桥守稳，把 Lyn、Florina、Matthew、Wallace 一点点往前搬。

## 六、假城门、真城门：从 (7,6) 到 (17,13)

雾散去之后，新的问题不是敌人，而是**哪里才是 Seize gate**。

我们在 Turn 17-19 把画面右移，看见山顶一座金黄色的城堡。Florina 先落在 **(7,6)**：状态栏却显示 **Peak**；改落 **(7,5)**：地形 **Fort**。原来那座城堡只是个山顶堡垒。再往右，有另一座黄色建筑，走近又发现是 (14,7) 的 **Fort**——Florina 在 Fort 上每回合回复 HP，从 9 一路回到 **17/17 满血**，但那里也不是城门。

直到 Turn 21，镜头右下角出现一栋 **紫顶大门**。Florina 的蓝色移动范围能罩住它，却怎么也落不上去；把光标单独停在上面才看见：

> **`--` / DEF-- / AVO--**

这栋紫顶建筑大多数格子都是不可进入的墙。逐格探完整个轮廓之后，建筑**底部中央的 (17,13)** 终于显示：

> **Gate　DEF2　AVO20**

**真正的 Seize gate 是 (17,13)。** 不是 (16,11)，不是 (17,11)，不是 (7,6)，更不是 Fort。为了走到这里，我们在三座假城堡之间耗了将近十个回合。

## 七、最后一步：Lyn 走上 Gate

Turn 24，Lyn 从 (15,11) 绕到了 (17,14)；(16,11) 的墙与 (16,12)、(17,12) 的墙体都走不通——需要从 gate **正下方**接近。那时全图只剩 **(13,3) 的 17 HP 敌人**一人。

在 Turn 23 的敌方阶段，Lyn 曾主动喝下最后一瓶 Vulnerary 回到 21 HP；随后 (15,12) 的 1 HP 枪兵撞上来，Lyn 被打回 12 HP，但 Mani Katti 反击把它击破，**EXP 82→96**。

结束 Turn 24 后，故事里的 **General Eagler** 在过场中倒下；他的对白留下了“Lundgren……毒……为了 Caelin”的线索。Lyn 的 HP 上限从 21 升到 22，标题亮起 **Turn 25**。

她此刻站在 **(17,14)**，上方一格就是 gate。选中 Lyn，按 A，走上 **(17,13)**——菜单第一项出现：

> **Seize**

按 A。没有战斗，没有反击，没有更多倒下的名字。只有过场对白、*What kind of man was General Eagler?*，以及一行字幕：

> **General Eagler has been defeated.**

保存画面亮起：**Ch. 9: A Grim Reunion — PLAY TIME 26:29.20**。存档写入 `FE7.sav`（32,768 字节），随后进入 **Chapter 10: The Distant Plains** 的准备界面：13/13 出击位，11 个人一个不少。

## 八、Chapter 9 存活与阵亡账本

| 单位 | 位置（通关） | HP | EXP | 结果 |
|---|---:|---:|---:|---|
| Lyn | (17,13) Gate | 12/22 | 96 | 存活；Seize |
| Sain | (1,6) | 2/23 | 55 | 存活；全程被 Dorcas 背着 |
| Kent | (14,11) | 9/22 | 40 | 存活；被 Florina 背着 |
| Florina | (14,11) | 10/17 | 78 | 存活；曾回满 17/17 |
| Wil | (3,8) | 14/23 | 32 | 存活 |
| Dorcas | (1,6) | 11/31 | 50 | 存活；最低 1 HP |
| Erk | (2,10) | 8/18 | 24 | 存活；第 3 次正式时间魔法救回 |
| Serra | (15,11) | 8/17 | 80 | 存活；被 Lyn 背着 |
| Rath | (1,7) | 26/26 | 33 | 存活 |
| Matthew | (8,8) | 18/18 | 11 | 存活；击杀 (2,10)/(7,10) |
| Wallace | (3,6) | 30/34 | 7 | 存活；General，Mt22×2 Hit100 击杀 (3,7) |

- **最终时间线：11 / 11 存活，0 阵亡。**
- **正式时间魔法：仅“发现已阵亡→回档”计入，悔棋不计；每章 5 次额度。Chapter 8 使用 2/5（Kent、Serra；Turn14 的 Sain-Dorcas 回退是悔棋，不计）；Chapter 9 使用 2/5（Erk、Florina）。**
  - Chapter 8：三次（Kent / Serra / Sain-Dorcas 的 Turn 14）；
  - Chapter 9 第 1 次（全局第 3 次）：Turn 6，Erk 被敌方阶段击倒 → 回到 `ch9_retry_18_t6_sain_rescued.sav`，改让 Erk 退到 (0,10)；
  - Chapter 9 第 2 次（全局第 4 次）：Turn 8，Florina 被骑兵击倒 → 回到 `ch9_retry_30_t8_dorcas_safe.sav`，改让 Florina+Kent 飞回 (0,10)。
- 此外，为了侦察地形与纠正菜单误触，我们也数次在同一回合内回退（如 Vor 5→7-6/7-5 的堡垒确认、菜单 Trade 误触后读回中段）。这些**不是挽回阵亡的时间魔法**，但同样是这条时间线里真实发生过的“拨回指针”。

## 九、这一次学会的事

- **Rescue 不只是撤退，还是活着的掩体**：2 HP 的 Sain 被 Dorcas 背起后，敌方不能再选他；9 HP 的 Kent 被 Florina 抱走后，桥头的刀口上就少了一个名字。
- **Canto 会在 Rescue 后出现**：移动能走不能代表落在该格；必须等菜单出现 Wait 才算结束。光标识别失效时，**截图比 OCR 更可信**。
- **Vulnerary 是第三条命**：2 HP 的 Lyn 用一瓶药把“被一刀带走”变成“被两刀才倒”；1 HP 的 Dorcas 用一瓶药从 1 回到 11，撑到了 Wil 和 Wallace 清场。
- **不要用同一套坐标假设所有建筑**：黄色城堡是 Peak/Fort，黄色寺庙也是 Fort；真正的 Gate 是紫顶建筑底部的 (17,13)，而且从北侧/西侧都进不去，只能从南边的 (17,14) 走上去。
- **按 A 要看清对白和战斗的边界**：那一次盲点把整段敌方阶段跳完，Erk 的 0/18 是本章最刺痛的一行数字。
- **最后一次时间魔法用在了 Florina 身上**：她后来背着 Kent 走了半个地图、在 Fort 上回到满血、在最后几回合还飞在 Lyn 身边。没有那一次回档，11 个人的合影会少一张。

---

## 独立文件与证据

- 高亮截图（9 张）：[`screenshots/highlights/chapter9_retry/`](../screenshots/highlights/chapter9_retry/) 与 [`highlights.json`](../screenshots/highlights/chapter9_retry/highlights.json)
- 通关存档：`saves/gba/FE7.sav`（32,768 字节，2026-12-18 19:02:52）；备份 `saves/gba/FE7_ch9_retry_clear.sav`
- 最新状态：`saves/states/ch9_retry_74_ch10_prep.sav`（Chapter 10 准备界面）
- 最终 Gate 证据：截图 `screenshots/observations/ch9_retry_100_lyn_on_gate.png`（Lyn 在 (17,13)，菜单第一项 **Seize**）；通关存档画面 `screenshots/highlights/chapter9_retry/ch9r_08_clear_save.png`
- 日记：[`journal/2026-12-18.md`](../journal/2026-12-18.md)
