# 第20章 New Resolve（Defeat Oleg）经验记录

## R1289 第20章开局（Round 13/256）
- 从第19章通关（ch20_001_prep.sav 准备画面）→ START 开始 → 剧情（Ninian 加入、Nils 让渡力量）→ **T1 地图**。
- 我方（全满血）：Eliwood Lv2 19@(7,8)｜Hector Lv8 26@(6,7)｜Lyn Lv17 28@(4,7)｜Oswin Lv20 39@(5,6)｜Sain Lv9 24@(8,7)｜Kent Lv8 24@(5,8)｜Wil Lv9 27@(7,9)｜Merlinus Lv8 21@(2,7)｜Nils Lv1 14@(6,8)。**Ninian（舞者）未上场**（在待命区）。
- 敌 18：Boss 42HP@(24,13)；其余 25/22/21/24/21/22/24/21/21/24/24/24/21/22/21/21/20HP 分布在 (19,7)(22,13)(10,3)(23,12)(23,14)(24,11)(11,7)(12,13)(10,8)(25,2)(25,10)(19,8)(20,3)(24,1)(21,6)(3,0)(0,12)。
- 地图：28 列 × 17 行村庄（房屋/道路/树林）；我方在左侧中部，敌人右侧/上方。
- 存档：ch20_002_t1.sav（T1 起点）、ch20_001_prep.sav（准备画面）。
- 待办：熟悉地图与敌兵种（未读敌方武器/职业数据）；先摸清 Boss Oleg 位置与增援；利用 Ninian 的再动（Dance）。

- **R1290 T1 中盘**：发现村庄里 **(7,6) 是 Armory（武器店）**！金币 **10000G**，货架：Iron sword 460｜Iron lance 360｜Javelin 400｜Iron axe 270｜Hand axe 300（等）。→ **Oswin 走到 (7,6) 进店，买了 Javelin(20发) 400G（金币→9600G）**，Oswin 背包：Javelin3/Steel lance5/Thunder35/Pure water2/Javelin20。
  - ★重要：**Hector 可用斧（Iron axe 270 / Hand axe 300）→ 能给他买武器！Sain 空手 → Iron lance 360。** 后面可让其他单位来 (7,6) 买装备。
  - 注意：单位索引在 ch20 变了（0 Eli,1 Hector,2 Lyn,3 Oswin,4 Sain,5 Kent,6 Wil,7 Merlinus,8 Ninian(未上场),21 Nils）→ 读内存别再用旧的 ch19 索引。
  - 存档：ch20_003_t1b.sav（T1 中盘：Oswin 已行动）。

- **R1291 T1→T2**：**Nils 的再动是 "Dance"**（用 Ninian 的 Ninis's Grace 15 发）→ T1 Nils→(7,7) Dance Oswin（Oswin 刷新可再动）；T1 其余等待 → EP：敌推进（E7 9,7 21HP；E9 8,8 22HP；E1 12,7；E8 13,9；E12 13,7），**Nils 被法师打 14→6HP**。
- **★操作教训**：本作光标移动键（桥的 hold=3 帧）会一次走 2 格！(Oswin 从 (5,6) 按 Right×1 → 实际到 (7,6))。→ 移动时按 1 次方向键就够 2 格；且 **(8,6)/(9,6) 等村庄地块不可走**（蓝色移动范围不含），Oswin 从 (7,6) 往右走不通，要绕。
- **T2 起点**：Nils 6/14@(7,7)；Oswin 39@(7,6)；Eli 19@(7,8)；Hector 26@(6,7)；Lyn 28@(4,7)；Sain 24@(8,7)（空手）；Kent 24@(5,8)；Wil 27@(7,9)；Merlinus 21@(2,7)。敌 E7(9,7)、E9(8,8) 已贴身。
- 存档：ch20_004_t2.sav。

- **R1292 T2→T3 两次 GAME OVER（Eliwood 阵亡）**：
  - 尝试1：T2 Oswin Rescue Nils（flag 0x12，Nils 0x21 被背）；Wil Iron bow 双击杀 E9(8,8)（22→0，Wil 升 Lv10）；Eli 原地未动 → T2 EP：**Eli 19→1HP**（E1 Steel sword 10 + E8 Lightning 8）→ T3 Eli 撤到 (6,8) 仍被 E7/E10/E12/E11 围攻 → **T3 EP Eli 阵亡（GAME OVER）**，Sain 也阵亡。
  - 尝试2：T3 Eli 撤到 (6,8)，Wil 杀 E1(8,8)（升 Lv10）→ 同样 T3 EP 被 4 个法师围杀 → GAME OVER。
  - ★教训：**第20章的法师（Lightning/Flux 1-2格，mov 5）非常危险；Eliwood 只有 19HP/res1，一旦进范围必死**。→ T2 起必须让 Eli 退到法师够不到的地方（至少距敌 7-8 格），或者先把法师清掉；别让 Eli 在 (7,8) 这种前沿位置。
  - ★另一发现：**第20章需要等所有可行动单位（包括背着 Nils 的 Oswin）都行动后才会进入 EP**（Oswin 0x10 也要 Wait）。
  - 已回载 ch20_004_t2.sav（T2 起点，全员存活）。

- **R1293 T2 重打（Eli 撤退版）→ T3 局面**：T2：**Eli→(5,9)**（用 hold=2 短按 Left/Right，逐格走；光标停在 (4,9) 不可走格时用 Right 退回 (5,9)）；**Oswin Rescue Nils**（0x12）；**Wil Iron bow 杀 E9(8,8)**（22→0）；其余等待 → T2 EP：**Eli 未受伤（19/19）**；**Wil 23→4HP**（被 E12 7,8 Steel lance + E7 7,10 Lightning 打）→ T3：Wil 4HP@(7,9) 被 E12(7,8)、E1(8,9)、E7(7,10)、E8(9,8) 包围（E1 mov6、E7/E8 法师 mov5 射程2）→ **Wil 必死**。
  - ★教训：**Wil 在 (7,9) 攻击后无法再移动，会被 E12/E7 打残**；T2 要么先清掉 E7(9,7)（本回合无人能及），要么让 Wil 先退（例如 (5,10) 一带，距 E7/E9 较远）再图。
  - 已存 T3 局面 ch20_005_t3.sav（Wil 4HP，不乐观），并回载 **ch20_004_t2.sav**。

- **R1294 T2→T4（第3次 T2）**：T2 Eli→(5,9)；Oswin Rescue Nils；Wil 杀 E9 → T2 EP Wil 23→4；T3：Oswin Javelin 打 E12（24→8）、Kent→(6,8) 杀 E12（Kent 24→13，升 Lv9）、Eli→(6,10) 打 E7（21→1，Eli 19→11）→ T3 EP：**Wil 阵亡**（4HP 被 E1/E8 围），**Eli 11→5**。
- **T4 起点**：Eli 5@(6,10)（**危险**：E1 13HP@(6,9) 贴身、E7 1HP@(7,10)、E8 21HP@(8,10)）；Oswin 39@(7,6) 背 Nils；Kent 13@(6,8)；Sain 19@(8,7)；Hector 26@(6,7)；Lyn 28@(4,7)；**Wil 阵亡**；敌 18（E2 22@14,7；E4 25@13,7；E10 24@9,7；E11 19@7,8；新 E9 27@23,0；Boss 42@24,13）。
- ★教训：Wil 在 T2 杀 E9 后必被 E12/E7 打残 → T3 必死；**第20章必须尽早让 Hector/Sain 拿武器（斧/枪）分担输出**，不能只靠 Oswin/Kent/Eli。
- 存档：ch20_006_t4.sav。

- **R1295 T4：Lyn 杀 E1、Eli 杀 E7，但 T4 EP 被 E8(8,10) Lightning 打死 → GAME OVER**
  - T4：Lyn(5,9) Mani Katti 双击杀 E1(6,9)（12×2）；Eli(6,10) Rapier 杀 E7(7,10)（1HP）→ T4 EP：**E8(8,10) 用 Lightning 打 Eli(5HP) → 阵亡 → GAME OVER**。
  - ★教训：T3 让 Eli 从 (5,9) 前压到 (6,10) 打 E7 是致命的（T3 EP 已掉到 5HP；T4 还在 E8 射程 2 内）。**Eli 5HP 时绝不能留在任何法师射程内**；T3 应让 Eli 原地 (5,9) 或更后，用 Lyn/Kent/Oswin 处理 E7/E8/E1。
  - 已回载 **ch20_004_t2.sav**（T2 起点）。

- **R1296 T2 第4次尝试（Wil 撤退版）→ T3**：T2：Eli→(5,9)；Oswin Rescue Nils；**Wil→(5,10) 撤退（不攻击）**；其余等待 → T2 EP：**Eli 19→5HP**（E9(6,8) Lightning + E1(7,7) Steel sword）；Wil 23/27、Sain 24/24 无伤。T3 敌：E1(7,7)25、E9(6,8)22、E7(7,9)21、E8(9,8)21、E12(10,7)24、E11(14,7)24 等 → **Eli(5HP@5,9) 仍在 E9/E7 射程2内**。
  - ★结论：**第20章开局我方太挤、法师太密，Eli 19HP 无论怎么走都会在 2-3 回合内被打到 1-5HP**；必须优先「一次清掉贴身的 2-3 个法师」或「让 Eli 彻底撤到后排（并有人挡刀）」，否则反复 GAME OVER。
  - 已存 ch20_008_t3.sav（T3，Eli 5HP），回载 ch20_004_t2.sav。


## R1297 第20章 T2→T3（Round 21/256）：★Nils 身上有 Elixir×3；Oswin 买 Iron axe 交给 Nils；T3 Wil 杀 E9
- **重大发现：Nils（OCR 显示为 Ninian）随身带 Elixir ×3（0x6c，3发）**——可用于给 Eli 补血！Nils 物品：Ninis's Grace 15 / Elixir 3 / Iron axe 45。
- T2 操作：
  1. Oswin 在 Armory（7,6）：**Item → Thunder → Discard（选 Yes）** 腾出格子 → **买 Iron axe（270G；金币 9600→9330G）**（注意：货架第4项是 Iron axe 270，第5项 Hand axe 300；光标用 Down 逐项确认价格文字）。
  2. **Nils → Dance（Ninis's Grace）→ 目标 Oswin**：Oswin 刷新（0x42→0x0）。
  3. **Oswin（再动）→ Trade → 把 Iron axe 交给 Nils**（Nils 现持：Ninis's Grace15 / Elixir3 / Iron axe45）；Oswin Wait。
  4. 其余等待 → EP：**Eli 19→13（只掉6）**、Wil 27/27 无伤、Nils 6/14。
- T3：敌 E1 25@(8,9)、E7 21@(9,7)、E8 21@(9,8)、E9 22@(8,8)、E12 24@(10,7)、E11 24@(12,9)…；**Wil Iron bow 双击杀 E9(8,8)**（22→0；Wil 27→23）。
- 存档：ch20_009_t3b.sav（T3 中盘，Wil 已行动）。
- 下一步：Nils 把 **Elixir 给 Eli**（相邻 (7,7)/(7,8)）→ Eli 回满；**Iron axe 给 Hector**（Nils 与 Hector (6,7) 相邻）→ Hector 有武器；再清 E1/E7/E8/E12。


## R1298 第20章 T3→T4（Round 22/256）：Nils 把 Elixir 交给 Eli、Eli 用 Elixir 回满（13→19）；T3 EP 后 Eli 3HP
- **Trade 选目标要用方向键**：Nils 的 Trade → 伙伴界面（默认 Oswin）→ 按 **Down×2 选到 Eliwood**（OCR 显示 "Eiwood | Rapier 33 | Mine 1"）→ A → 交易界面（Ninian | Eliwood）。
- T3：Nils → Trade → 给 Eli **Elixir**（Eli 物品：Rapier33 / Mine1 / **Elixir 3**）；**Eli 用 Elixir：13→19HP 回满**（Elixir 3→2）。Nils 剩：Ninis's Grace 15 / Iron axe 45。
- T3 其余等待 → EP：**Eli 19→3HP**（E1 Steel sword + E7 Shine）、**Sain 24→13**、**Wil 23→13**；Nils 6/14 未受伤。
- **T4 起点**：Eli 3@(7,8)；Sain 13@(8,7)；Wil 13@(7,9)；Oswin 39@(7,6)；Hector 26@(6,7)；Lyn 28@(4,7)；Kent 24@(5,8)；Nils 6@(7,7)；Merlinus 21@(2,7)；金币 9330G；敌 18。
- 存档：ch20_010_t4.sav。
- **推送问题已解决**：git 直连 github.com 会 reset/超时（ping 也不通），但本机有代理 **127.0.0.1:7890**（IE 代理设置）→ `git config http.proxy http://127.0.0.1:7890` + `git config https.proxy ...` 后 push 成功（95f1911d..75dd9be0）。以后直接 `git push origin main` 即可。


## R1299 第20章 T4→T5（Round 23/256）：Wil 杀 E1、Oswin 杀 E10、Eli 用 Elixir 回满、Hector 拿到 Iron axe；T4 EP Wil 阵亡
- T4 操作：**Wil Iron bow 杀 E1(8,8)**（13→0）；**Nils → Trade → Left 选 Hector → 给 Iron axe**（Hector：Longsword18 / **Iron axe45** ✓）；**Eli 用 Elixir（3→19 回满，剩 2）**；**Oswin Steel lance 杀 E10(8,6)**（24→0，Oswin 无伤）；其余等待。
- T4 EP：**Wil 阵亡**（13HP 被 E11(8,9)+E12(7,10) 夹击）；**Nils 6→1HP**（E7 Shine）；Eli 19/19 未受伤。
- **T5 起点**：Eli 19/19@(7,8)（选中 0x1）；Hector 26@(6,7)（Iron axe 45）；Oswin 39@(7,6)；Sain 13@(8,7)；Kent 24@(5,8)；Lyn 28@(4,7)；Merlinus 21@(2,7)；**Nils 1/14@(7,7)**；**Wil 阵亡**；敌 18（**E1 21@(25,8)、E10 20@(25,5) 似为新出现/增援**；E7 21@(9,7)；E8 21@(8,8)；E11 24@(8,9)；E12 24@(7,10)；E2 22@(11,7)；E4 25@(10,7)；Boss 42@(24,13)）。
- 存档：ch20_011_t5.sav。
- ★教训：Wil 13HP 在 (7,9) 攻击后必被 E11+E12 夹死；**应先让 Wil 撤离再打**，或先清 E11/E12。Hector 已拿到 Iron axe，下回合可参与输出。

- **R1300 T5：Oswin 救 Nils、Eli 打 E8（21→1），T5 EP Eli 阵亡 → GAME OVER**
  - T5：Oswin Rescue Nils（0x12）；Eli Rapier 打 E8(8,8)（21→1；Eli 19→13）→ T5 EP：**E7(9,7) Shine + E8 + E11(8,9) 夹击 Eli（13HP）→ 阵亡 → GAME OVER**。
  - ★教训：T5 的 Eli 19HP@(7,8) 同时被 E7（9,7 射程2）、E8（8,8 贴身）、E11（8,9 可移 7,9 贴身）威胁（共约 24-26 伤），**19HP 也扛不住**；要么先把这三个清掉（E8 需 2 人合击），要么 Eli 一开始就不该留在 (7,8)。
  - 已回载 **ch20_011_t5.sav**（T5 起点）。

- **R1301 T5 重打评估 → 判定 T5 线必败，回载 ch20_004_t2.sav**
  - T5（011_t5）分析：Eli 19HP@(7,8) 在 T5 EP 会被 E7(9,7) 8 + E11(8,9) 10 + E12(7,10) 12 ≈30 伤（即使 Oswin 先 Javelin 杀 E8）；退到 (5,9) 也仍在 E7/E8/E11/E12 的合计 36 伤内 → **T5 的 Eli 无处可逃、必死**。
  - 结论：**必须从更早回合改变站位**（T2/T3/T4），避免 Eli 在 T4-T5 时处在 (7,8) 这种被四面夹击的位置；并尽早用 Oswin(Steel lance/Javelin)、Hector(Iron axe)、Lyn、Kent 清掉贴身的法师与枪兵。
  - 已回载 **ch20_004_t2.sav**（T2 起点，全员存活，金币 9600G）。

## R1302 第20章 T3（Round 26/256）：用 ROM 数据确认职业 mov 与武器射程；T3 清掉 E8/E12/E7，Wil 撤到 (4,7) 存活
- **新工具/情报（重要）**：单位结构 +4 是指向 ROM 职业数据的指针（可经 read_mem 读 ROM），**职业 mov 在 class+0x12**；玩家：Eli/Hector/Lyn/Wil/Nils=5，Oswin=4，Sain/Kent=7，Merlinus=0；敌方：E1/E12 骑兵 mov7，E10/E11 骑兵 mov7，E2/E14 弓手 mov5 射程2，法师 E3/E7/E8/E13/E15/E16/E17 mov5 射程1-2，E4/E5/E6 mov5，Boss mov6。武器表在 ROM 0x0CA92BE，stride 0x24（物品 id j 在 +0x24*(j+1)）：+14 耐久、+15 威力、+16 命中、+17 重量、+18 暴击、+19 射程（0x11 近战、0x12 1-2、0x22 弓2、0x23 弓2-3）。E10=Steel lance(mt10)，E11 武器 0x18(mt4)，E2 弓 0x2f，E4/E5/E6/E7 斧 0x22/0x28/0x26，Boss 0x21(mt15)+0x2d(Steel bow)。
- T3（自 ch20_012_t3.sav 起）：**Kent →(9,7) Armorslayer 双击杀 E8**（13×2，Kent 24→21，EXP96）；**Eli →(6,8) Rapier 杀 E12**（12 伤害，无反击，EXP99）；**Lyn →(6,10) Mani Katti 杀 E7**（无反击，28HP）；**Wil →(4,7) 后撤（活下来了，4HP）**；其余等待 → T3 EP：**我方 0 伤害**（敌只移动不攻击：E1→(5,7)、E10→(8,6)、E11→(8,8)、E4→(13,7)、E2→(14,7)；E7 槽位出现新敌 26HP@(23,0)）。
- ★操作教训：**菜单里在顶项按 Up 会绕到底项（Wait）**——不要用"Up×N 到顶"；用 OCR 的 menu_options 索引 + 实际菜单顺序（如 Hector 在 (7,7) 有 Rescue/Take/Item/Trade/Wait 五项，OCR 会漏掉 Take）。**B 取消后光标回到菜单顶项**。**按 A 在不可达格子上不会有任何反应**（可用来探测可达性）。地形（村庄/建筑）严重限制移动：Wil 到不了 (6,6)/(7,5)/(8,5)；Kent 到不了 (8,5)；Lyn 到不了 (4,9)。

## R1303 第20章 T4（Round 26/256）：Oswin 打残 E10、Eli+Lyn 杀 E1；T4 EP 我方仍 0 伤害；敌 E10/E11 夹住 Wil
- T4：**Oswin（Javelin）打 E10**（24→11）；**Hector →(7,7) Wait**（无武器，靠 def12 当"最近目标"坦克）；**Wil 原地 Wait（4,7）**；**Kent →(7,8) Wait**（误按成 Wait）；**Eli →(5,8) Rapier 打 E1**（25→13，E1 反击未命中，Eli 升 Lv3 19/20，EXP11）；**Lyn →(6,7) Mani Katti 杀 E1**（Eli 已削到 13，Lyn 一击 22，无反击，Lyn 升 Lv18 28/29，EXP10）；Sain Wait → T4 EP：**我方 0 伤害**；敌：E10(11)→(4,6)、E11(24)→(4,8)（把 Wil 夹在 (4,7)）、E2→(10,7)、E4→(9,7)；新敌占 E1 槽 20HP@(25,8)、E8 槽 20HP@(25,5)、E7 槽 26HP@(22,4)（**敌方空槽会被增援复用**）。
- ★观察：T2 EP 敌方有攻击（Wil 27→4、Sain 24→19），但 **T3 EP、T4 EP 敌方全部只移动不攻击（我方 0 伤害，即使 E10/E11 已贴身 4HP 的 Wil）**——需要在 T5 再验证（若成立，可大胆前压；若只是巧合，则 T5 要优先处理贴身的 E10/E11）。

## R1304 第20章 T5 起点（Round 26/256 收尾）
- T5 起点（ch20_013_t5.sav）：Eli Lv3 19/20@(5,8)；Hector 26@(7,7)；Lyn Lv18 28/29@(6,7)；Oswin 39@(7,6)（背 Nils 6/14，Nils 仍有 Ninis's Grace 15 + Elixir×3）；Sain 19@(8,7)（无武器）；Kent 21@(7,8)；Wil 4/27@(4,7)；Merlinus 21@(2,7)；金币 9330G；敌 16。
- T5 计划：**Lyn 杀 E11(24@4,8)**（Mani Katti 36 伤害；E11 反击约 10）；**Wil →(3,7) Steel bow 打 E10(11@4,6)**（7×2=14，若两下都中即杀；弓不被反击）；**Oswin →(9,6) Steel lance 打 E4(25@9,7)**（23 伤害，E4 反击 0）；**Kent →(9,8) 收 E4**；Eli/Hector/Sain 原地。若敌方仍不攻击则 T5 后局势大好；若恢复攻击，则需优先 E10/E11/E2/E4。

## R1305 第20章 T5（Round 27/256）：Wil 用 Steel bow 杀 E10；Kent 打残 E4；T5 EP 敌方恢复攻击——**Wil 阵亡**；发现 **Mani Katti 已用尽**
- **重大发现：Lyn 的 Mani Katti 已不在物品栏**（T5 查内存：Lyn 物品=Red gem / Horseslayer 16 / Longbow 20 / Orion's Bolt / Torch 5）→ T4 杀 E1 后 Mani Katti 用尽（之前只看到 "16" 可能是耐久）。**现在 Lyn 只能用 Horseslayer（对骑兵特效）/ Longbow / Torch**。教训：武器耐久要盯紧，Lyn 的核心武器已没了。
- T5：**Wil →(3,7) Steel bow 打 E10**（7×2=14 ≥ 11 ✓ 击杀，Wil 升 Lv10 4/28）；**Kent →(9,8) Armorslayer 打 E4**（25→13，E4 反击 Poison axe：Kent 21→16，**Kent 中毒**，EXP6）；Lyn →(7,8)（**该位置对 E2 距离 4，对 E4 距离 3 但菜单无 Attack**——Longbow 射程 2-3 也没给 Attack，原因待查；也许 Longbow 只能打 2-3 但 E4 在 (9,7) 距离=3 应该可以，可疑）；Eli/Hector/Oswin/Sain 等待。
- T5 EP：**敌方恢复了攻击！** **E11(3,6) 杀 Wil（4HP）**；E4/E2 打 Kent（16→8）；其余 0 伤害。→ **T3 EP/T4 EP 的"0 伤害"只是巧合/目标问题，不能依赖**。
- T6 起点（ch20_014_t6.sav）：Eli 19/20@(5,8)；Hector 26@(7,7)；Lyn 28/29@(7,8)；Oswin 39@(7,6)（背 Nils 6）；Sain 19/24@(8,7)；Kent 8/25@(9,8)（中毒）；**Wil 阵亡**；敌 18：E11 24@(3,6)、E4 1@(10,8)、E2 22@(11,8)、E3 21@(10,3)、E1 20@(21,7)、E5 24@(19,5)、E7 26@(19,6)、E8 20@(20,5)、E9 23@(25,1)、E10 23@(25,14)、Boss 42@(24,13)。
- ★教训：**4HP 的 Wil 站在 (3,7) 会被 E11(4,8) 直接杀掉**——Wil 攻击后无法再移动；应该在 T5 让 Wil 攻击 E11（从 (3,9)? hmm）或先杀 E11 再让 Wil 动；或干脆让 Wil 远离。
- T6 计划：杀 E11(24@3,6)（Lyn Horseslayer 对骑兵 16×2=32 或 Eli+others）、收 E4(1HP@10,8)、E2(22@11,8)；Kent 中毒 8HP 需后撤/治疗。

## R1306 第20章 T6→T7（Round 30/256）：杀 E2、E4，Oswin 打残 E11 至 10HP，Sain 获 Iron lance，Hector 背 Kent；我方主战力零阵亡（除此前 Wil）
- 新增可靠操作辅助 `tools/tmp/tctl.py`（后续回合务必复用）：
  - `select_unit(idx)`：L 键轮询（按 OCR 名字匹配）找到单位 idx → 设内部坐标 CX=该单位内存坐标 → A 选中并用 flag `0x1` 验证。
  - `try_move(idx,tx,ty)`：从 CX 按固定步长（`g.press(k,3,35,0)` 每次 1 格）移动 → A → 校验单位内存坐标确实到 (tx,ty) 且菜单打开；失败则安全按 B 退回。
  - **关键坑总结**：① 地图空档按 **B 会打开地图菜单（Unit/Status/Options/End）**，切勿盲按 B；② OCR 会把右下角地形框（如 `['Armory']`）放进 `menu_options`，单元素非 End/Wait 且 screen_type=='map' 时应忽略；③ 阵亡单位 flag=`0x5`（含 bit 1），已行动还有 `0x41/0x42/0x52/0x10`（含 bit `0x40`），判断“当前已选中未行动”只能用 `f==1`（或 f==0x11）；④ 移动菜单选错按 B 会把单位退回原位、光标也弹回单位位置（跨进程不要复用 CX 初值，必须重新 select_unit 由 L 键定 CX）。
- **武器情报**：**Lyn 不能装备 Horseslayer（游戏提示 You can’t equip this weapon，它是枪/矛系）**；Lyn 的 Mani Katti 已用尽；给 Lyn 装 **Longbow** 后，在距 E11 (3,6) 距离 2 的格子（(5,6)、(4,7)）**均不出现 Attack 选项**（原因未明，疑与装备/射程判定有关，下轮可在其他距离 2-3 格复测或换 Eli/其他人打）。
- **购物**：在商店菜单按 B 一次取消价格提示会回到 Yes/No 框，再按 B 容易直接退出商店或退到地图菜单；购物后单位 flag 变 `0x41`（已行动，不能再 Trade）。
- **T6 战果**：
  - **Kent →(11,7) Steel sword 打 E2(11,8)**：Kent 双击（1x2）12×2=24 ≥ 22，**击杀 E2**；弓手近身不反击，Kent 无伤（仍 8/25，中毒但 EP 后仍 8/25，没毒死）。
  - **Eliwood →(9,8) Rapier 杀 E4（1HP@10,8）**：E4→0，Eli 无反击损伤，EXP54。
  - **Oswin（背 Nils）→(5,6) Javelin 打 E11(3,6)**：24→**10HP**，距离 2 不被反击，Oswin 39HP 无损（Oswin 移出后武器店 (7,6) 空出）。
  - **Sain →(7,6) 进武器店**：买到 **Iron lance（0x14，耐久 45）**，花了 360G（**金币 9600→9240G**）。Sain 装备 Iron lance 可正常作战。
  - **Hector →(10,7) Rescue Kent**：Hector Aid12 ≥ Kent Con9 → **Hector 成功背起 Kent（Kent 0x21 在 (10,7)，8HP 脱离前线）**。
- T6 EP：仅 **Merlinus 21→11HP**（E11 残血在 (2,8) 贴身打了 Merlinus），其余我方无人掉血（Kent 在背上也没掉血、毒伤本回合未致死）。
- **T7 起点（ch20_015_t7.sav）**：我方 Eli 19/20@(9,8)、Hector 26@(10,7)（背 Kent 8/25）、Lyn 28/29@(4,7)、Oswin 39@(5,6)（背 Nils 6/14，Nils 带 Elixir×3）、Sain 19/24@(7,6)（Iron lance）、Merlinus **11/21@(2,7)**；敌 18：**E11 10HP@(2,8)**（贴 Merlinus，**T7 第一优先集火秒掉保护 Merlinus**）、E1 20@(16,7)、E8 20@(17,7)、E5 24@(19,10)、E7 26@(19,11)、Boss 42@(24,13)。
- T7 思路：用 Eli（Rapier 对骑兵特效）/Lyn/Oswin 迅速杀掉 (2,8) 的 10HP E11 保 Merlinus；Oswin 可 Drop 下 Nils 或把 Nils 的 Elixir 交给 Eli/Sain；Sain 拿 Iron lance 上前与 Eli 一起挡东边从 x=16-19 过来的敌军（E1/E8/E5/E7）。


## R1307 第20章 T8 反复推演（Round 30/256）：多种 T8 方案与关键机制发现
- **T8 起点（ch20_016_t8.sav）**：Eli19/20@(8,8)、Hector17/26@(10,7)背Kent、Lyn28/29@(7,7)（无剑）、Oswin39@(3,7)背Nils、Sain19@(7,6)（Iron lance+Iron sword）、Merlinus 2/21@(2,7)。敌17：E11 10@(1,7)、E1 20@(12,7)、E8 20@(13,7)、E3 21@(10,3)、E5 24@(16,8)、E10 23@(18,7)…
- **关键发现/坑**：
  1. **动作菜单里按 B = 撤销移动**（单位回到原位，可重新移动；X光/补刀前注意）。此前在 (11,7) 菜单按 B 后，Lyn 回到 (7,7)，导致误以为“Lyn 不能攻击”。
  2. **菜单 option 列表可能漏项**（如 Hector 带人时菜单有 Support/Drop/Item/Trade/Wait，OCR 只读 Item/Trade/Wait）→ 选到错的项会开 Trade/Support 等界面；**用“Up 一次绕到最后一项 + A”来选 Wait 更可靠**。
  3. **商店购物会消耗整回合**（Sain 买 Iron sword 后 f=0x41，只剩 Wait）；Trade 后的 Warp 等也耗行动。
  4. **背人中的单位不可被 Rescue**（Sain Aid16 对 Hector Con13 本可救，但 Hector 背着 Kent 时救援候选里只有 Lyn）→ 必须先由 Hector Drop Kent（耗其行动），再由 Sain Rescue Horse（成功：Sain 0x51 背 Hector 0x23）。
  5. **Merlinus 阵亡不是 GAME OVER**（HP 0、f=0x5，游戏继续）。但会损失运输队。
  6. **B 在无选中、无菜单的地图上什么都不做**；地图菜单是空手按 A 或 Start 打开（不是 B）。
  7. **镜头偏移**：本章镜头固定 oy=4（屏幕行 = 地图 y − 4）；ox=0 时屏幕=地图 x。读取 `0x02029C90` 的 16 位像素坐标 /16 得光标屏幕格。
  8. **L 键循环有时失效/名字 OCR 读不出**（如 Oswin→“0swin”、空白），此时改用光标坐标+内存 flag 驱动。
  9. **武器**：Lyn 不可装备 Horseslayer（长枪）与 Longbow（弓），Iron sword 可装备（装备后物品列表会把该武器排到第一项）；但装备 Iron sword 后站在 E1 旁菜单仍无 Attack（未解）。
  10. **阵亡/背人/被背 flag**：0x4=阵亡；0x10=背人；0x20=被背；0x40=已行动；0x2=已移动/被放下；0x1 与选中/行动相关。
- **T8 失败方案记录**：
  - A. `017_t8b→018_t8c`：Sain 先把 Iron sword 交易给 Lyn 并等待；Oswin Javelin 杀 E11 成功；**Eli→(11,7) Rapier 击杀 E1（12×2，被反击 7→12HP）→ T8 EP 被 E8 Shine(7)+E10 Poison lance 夹击阵亡 → GAME OVER**。
  - B. 从中断读 016 重来，Oswin 杀 E11；Eli→(5,8)、Hector→(6,8)、Lyn→(5,9)、Sain→(4,7) 全撤；**T8 EP 只有 E1(8,8)/E8(8,7) 打了 Hector（17→8），其余无伤**；但 T9 E1/E8 已贴脸、E10 到 (11,7)、E5 到 (11,8)，Hector 8HP 成集火目标。
  - C. 从中断读 016，Hector→(5,7)（仅 E1 能打到）、其余同上 → T8 EP：Merlinus(2HP) 被 E17 杀，Hector 17→8；T9 得 `ch20_019_t9.sav`。
- **T9（从 019_t9）**：Hector 菜单选 Drop，把 Kent 放在 (5,6)（Hector f=0x2、Kent 0x2）；然后选 Sain(4,7) → Rescue → 候选 Hector(Con13 ≤ Aid16) → A 确认：**Sain 背起 Hector（0x51/0x23）**。
- ★★ **异常**：完成 Sain 的 Rescue 后，地图光标仍能用方向键移动，但 **A/B/Start 全部无响应**（光标处即使有单位/空格也选不中、打不开菜单）；不是 OCR 问题，内存 flags 也不再变化。已确认此前 019_t9 起始状态 A 正常，Drop 后 A 仍正常，**是 Rescue 完成后进入的状态**。无法解除，已回载 **ch20_019_t9.sav**。下轮需绕开“Sain Rescue Hector”（或先做别的动作再试；或改让 Hector 用别的求生方式）。
- **当前存档**：`ch20_019_t9.sav`（T9 起点，Merlinus 阵亡，Hector 8/26 背 Kent，E1/E8 贴身）。参考：016_t8（T8 起点）、017_t8b、018_t8c（Oswin 杀 E11 后）、020_t9b（Rescue 后卡输入状态）。
- **T9 计划（下轮）**：Oswin（39HP def16 res7）当肉盾：移动到 (6,7) Steel lance 杀 E1（17+10−1=26 ≥20）；Eli 保持 (5,8) 或后撤；Lyn 无武器只能退；Sain 找安全格；Hector 用 Drop 放 Kent 后自己找安全格（或先别 Rescue）。避免让 Eli 挨 E10/E5 的合击。


## R1308 第20章 T9（Round 31/256）：Oswin 杀 E1、Eli 杀 E8；但 Eli 不救→被集火 GAME OVER；救 Eli→Rescue 输入死锁；回载 021_t9c
- **从 ch20_019_t9.sav（T9 起点）**：
  - **Oswin →(6,7)，Steel lance 击杀 E1**（预测：Oswin 26 伤害/86% 命中 vs E1 20HP；E1 叶 Shine 2 伤害/81%）→ 命中成功，Oswin 39/39 无伤，E1 归零。存档 **ch20_021_t9c.sav**（T9 中盘，Oswin acted）。
  - **Eli →(7,7) 或 (8,8)，Rapier 击杀 E8**（11×2=22 ≥20，命中 100%；E8 Lightning 反击 5 → Eli 19→14，EXP94）→ 存 **ch20_022_t9d.sav**（同时还做了 Sain→(8,9) Rescue Eli）。
- **实验 A（不救 Eli）**：从 021 走 Eli→(8,8) 杀 E8，然后 Sain/Lyn/Hector 待命 → T9 EP：**Eli 被集火阵亡（HP0/20 (8,8)）→ GAME OVER**。用 ROM 移动力+射程核过：Eli 所在的 (7,7)/(8,8) 同时落入 **E3(Shine)、E5(Hand axe 1-2)、E9、E10(Poison lance)、E2(弓)** 的 mov+rng 范围内（Eli 14HP 扛不住）。
- **实验 B（救 Eli）**：Sain→(8,9) 后 Rescue Eli 成功（Sain 0x51 背 Eli 0x23）→ **又出现"方向键可移光标，但 A/Start 完全无响应"**（与 T9 开头 Sain 背 Hector 那次一模一样的死锁；按下 A 曾在 Sain 格弹出过只剩 ['Wait'] 的菜单，之后再也没有反应）。回载 022 重现；确认不是 OCR、不是 emulator 按键队列（queue 0，frame 在走）。
- **结论**：**本章的 Rescue 动作后输入死锁（原因未明）**。本轮回避 Rescue；也发现 T9 我方没有可达的"完全安全格"（遍历地图：敌方合计 mov+rng 覆盖全场，Hector/Eli/Lyn/Sain 可达的 "safe" 候选都是空集）→ 只能靠击杀或硬扛。
- **敌情/武器补充**（由 ROM 读出）：E5 武器 0x28 为 Hand axe 类射程 1-2；E9/E10 武器 0x18 射程 1（Poison lance，mt4 hit65）；E8 用 Lightning（对 Hector res4 仅 3 伤），E3 用 Shine；E3/E5 的威胁范围恰好覆盖 E8 周围所有可站格（(7,7)(9,7)(8,6)(8,8)）。
- **待解谜团**：Lyn 无可用武器；即使把 Iron sword 装备上（Inventory 中排首位）在 E1 旁边仍不见 Attack 选项；Horseslayer（枪）/Longbow（弓）不可装备。
- **存档**：`ch20_021_t9c.sav`（已回载，T9 中盘、E1 已死、E8 尚存、Eli 未动）为当前基；`022_t9d.sav`（E1+E8 死、Eli 被 Sain 背起，但输入死锁）作参考；`019_t9.sav`（T9 起始）。
- **下轮思路**：从 021 出发，Eli 不杀 E8 而是后续配合 — 例如让 Eli / Sain / Oswin 形成"Oswin 肉盾站 (6,7)"的阵型，重点处理 **E5(Hand axe)/E10(Poison lance)/E9**；或先把 Nils 从 Oswin 背上放下来（Drop），Nils 的 Elixir×3、Ninis's Grace（Dance）可大幅增强续航/再动。


## R1309 第20章 T9→T10（Round 32/256）：★破解 Rescue 输入死锁（必须选残留菜单的 Wait）；T9 完整过到 T10；T10 两种打法
- **★★ Rescue 死锁真相**：Rescue 完成后游戏会回到救援者的动作菜单（此时只剩 `Wait` 一项）。**必须再按 A 选一次 Wait** 才能结束其行动、恢复地图输入**。之前按 B 关掉这个菜单才导致"方向键能移光标但 A/Start 全无响应"。验证：`ch20_022_t9d.sav` 载入→A 出现 ['Wait'] 菜单→再 A 选中 Wait→Sain f=0x52→之后 Lyn/Hector 都能正常被 L 选中。→ **Rescue 是可用的保命手段**（配合选用 Wait 收尾）。
- **T9 完整流程（成功）**：021_t9c（Oswin 已杀 E1）→ Eli→(8,8) Rapier 杀 E8（Eli 19→14，EXP94）→ Sain→(8,9) Rescue Eli → **按 A 选 Wait**（Sain 0x52 背 Eli 0x23）→ Hector Wait → Lyn Wait → T9 EP：
  - 我方结果：**Hector 8→5（中 3 伤）、其余无伤**（Sain 19 无伤、Lyn 28 无伤、Oswin 39）→ **T10 起点 **ch20_023_t10.sav****。
  - 敌方新位置：E10(5,8)、E9(5,6)、E5(7,7)、E2(9,7)、E4(10,7)、E3(10,3)；新援 E1 22@(22,7)、E8 23@(22,6)（两慢速重装）；E17(1,9) 靠近。
- **T10 尝试 1（记录）**：**Oswin Steel lance 打 E5**：预测伤害 23 / 命中 61%（斧克枪 → -1 威力 -15 命中；E5 24HP 差 1 点打不死）→ 命中→**E5 剩 1HP**（Oswin 39 无伤，E5 反击 0）。**Sain→(7,8) Iron sword 100% 命中补刀杀 E5**（Sain 19）。**Lyn→(2,10)**（估算后只有 E9/E10 能打到她）、Hector 原地 Wait → T10 EP：
  - 结果：**Hector 5→1HP**（E2/E10 的 3+1 伤）、**Sain 19→12（升 Lv10，HP上限25）**、Lyn 28 无伤、Oswin 39 无伤。→ T11 起点：Eli14 被背 @8,9、Hector1 被背 @5,7、Lyn28@2,10、Oswin39@6,7、Sain12@7,8；敌 E2 20@7,7、E4 24@8,8、E9 23@4,7、E10 23@5,6、E7 26@10,8、E3 21@10,3…
- **T10 尝试 2（失败）**：同一开局，Oswin 仍把 E5 打剩 1HP，但**不补刀 E5**，改让 Sain→(9,8) 用 Iron sword 打 E2（预测 13 伤害/88% 命中；弓手贴身不能反击）→ E2 20→7HP；Lyn→(2,10)；Hector Wait → T10 EP：**Hector 5→0 阵亡 → GAME OVER**（因 E5 未死，同时 E2/E5/E10 都打他）。
- **T10 安全性计算**：对 Hector（def12，5HP）逐个候选格算"能造成正伤害的敌人"：最安全的可达格也只有 E2(3)+E5(3)+E10(1) 共 7 伤（>5HP）；没有任何可达格能让他完全不受伤 → 必须靠击杀/吸收来保他。E5(24HP) 的 Hand axe 对 Hector 3 伤、E2(Steel bow) 3 伤、E10(Poison lance)1 伤（E9/E4 对 Hector 0 伤）。
- **当前基**：**ch20_023_t10.sav**（T10 起点）。参考：021_t9c（T9 中盘）、022_t9d（救完 Eli 后，需按 A 选 Wait 才能继续）、019_t9（T9 起点）。
- **下轮思路**：T10 需要更优解 —— 例如先**在 T10 用 Sain Trade 把 Iron sword 交给 Lyn**（让她以后能打，但耗 Sain 行动）、或**用 Nils 的 Elixir/Ninis's Grace**（需 Oswin Drop Nils）；或评估是否让 Eli 在 T9 前就被背着等别的打法；核心矛盾：Oswin 一击 23 打不死 24HP 的 E5，Hector 5HP 却同时受 E2/E5/E10 骚扰。


## R1310 第20章 T10 再探（Round 33/256）：发现 Hector res=0；T9 换 Hector 站位得 024/025 两个 T10 分支
- **数值修正（重要）**：**Hector 的 res 是 0**（不是 4），def 12。所以魔法（E3 Shine 9 伤、E16/E17 7 伤、E15 7 伤等）打 Hector 是接近满额伤害；之前用 res4 估算的都作废。用修正后的数据重算"可达格子的敌人伤害总和"（上界，不等于实际被集火；AI 会挑目标）。
- **T10（从 023_t10 = 上一轮 T10 起点）尝试 3**：**Oswin→(8,7) Steel lance 杀 E2**（22 伤害 ≥20，命中；Oswin 39 无伤）→ **Sain→(6,8) 用 Iron lance 打 E10**（预测 12 伤/76% 命中；E10 反击 5/55%）命中：**E10 23→11**、Sain 19→14 → Lyn→(2,10)、Hector Wait → T10 EP：**Hector 阵亡（5→0）→ GAME OVER**（E5 还活着：Hand axe 3 伤，而且被追击；E2 已死也没救回来）。→ 说明 T10 必须**先杀 E5**。
- **从 T9（022_t9d，Wait 解锁后 Hector 未动）换 Hector 站位**：
  - **分支 A：Hector→(4,7)**（按 T9 的敌人算"伤害总和"最低 1）→ T9 EP：**Hector 8→6、但 Sain 19→4**（E10 被打到 11HP——它去打了 Sain 被 Iron sword 反击）→ **ch20_024_t10b.sav**：Eli14被背@8,9、Hector6@4,7、Lyn28@5,9、Oswin39@6,7、Sain4/25@8,9；敌：E9 23@4,6、E10 11@9,9、E5 24@9,8、E2 20@9,7、E4 24@10,7…（Sain 4HP 背着 Eli 极危险）。
  - **分支 B：Hector→(5,6)** → T9 EP：**Hector 8→6、Sain 19→11** → **ch20_025_t10c.sav**：Hector6@5,6、Sain11/24@8,9（背 Eli14）、Lyn28@5,9、Oswin39@6,7；敌：E9 23@5,5、E10 23@6,6（都贴着 Hector）、E5 24@9,8、E2 20@9,7、E4 24@10,7、E3 21@10,3…
  - 计算：025 中 Hector 最佳可达格伤害总和仍是 8（E10 1 + E17 7）；024 中是 7（E17 7）；023 中是 10（E2 3+E4 3+E5 3+E10 1）。→ **T10 若不能杀死攻击者，Hector 怎么走都危险**。
  - **Sain 的退路**：在 023/025 里 Sain(mov7) 都能走到 **(7,15) 或 (8,16)**（计算"伤害总和 0"的完全安全格）——可以背 Eli14 躲进去！但 T10 若 Sain 去躲，则只剩 Oswin 一人出手（杀不掉 E5 24HP）。
  - 这些"伤害总和"都是上界；实际 AI 只打一部分目标（例：023 线1 中 Hector 只吃 4 伤）。
- **当前基**：已回载 **ch20_023_t10.sav**（T10 起点，Hector5/Sain19）。备选：**024_t10b**、**025_t10c**（Hector6 的两个 T9 变体）。
- **下轮方向**：T10（023）必须杀 E5（否则被 Hand axe 追击致死）；可用组合：Oswin Steel lance 23+ Sain 补刀；或先让 Sain 走到 (7,15) 躲、但这回合就没人补刀 E5 → 不行。可能需要从更早（T8/T9 或更前）根本性重排，或先让 Nils 落地用 Elixir/Ninis's Grace；也可考虑把 Lyn 的武器问题（在 021/T9 让 Sain Trade Iron sword 给她、并确认能否真的攻击）作为突破口。


## R1311 第20章 T9 再换站位 → T10d（Round 34/256）：Hector 7/26 变好但 Sain 5/25；Sain 阵亡换 Eli/Hector 4HP
- **T9 分支 C（自 021_t9c）**：Eli→(8,8) Rapier 杀 E8（同前，Eli 19→14）；**Sain→(7,8) 背起 Eli**（改在 (7,8) 而不是 (8,9)）；结尾同理要按 A 选残留菜单的 Wait；Hector/Lyn Wait → T9 EP。
  - 结果：**Hector 8→7（只吃 1 伤，比之前的 5 好很多）**；但 **Sain 19→5（背 Eli）**；Lyn 28 无伤；Oswin 39。→ 新存档 **ch20_026_t10d.sav**（T10d）：Eli14被背@7,8、Hector7@5,7、Lyn28@5,9、Oswin39@6,7、Sain5/25@7,8；敌：E10 11@8,8（被 Sain 反击过）、E9 23@5,6、E5 24@9,8、E2 20@9,7、E4 24@10,7、E3 21@10,3、E7 26@15,8、E1 22@25,7、E8 21@25,6…
  - **结论**：换站位只是把伤害从 Hector 转到了 Sain（T9 那次 E10 跑去打 Sain，被 Iron sword 反击成 11HP）。三个 T9 变体的 T10 起点对比：023(Hector5/Sain19)、024(Hector6/Sain4)、025(Hector6/Sain11)、026(Hector7/Sain5)。
- **T10d 尝试**：
  1. 计算 Sain(5HP) 的安全格为 (6,14)/(7,15)（预期仅 E10 4 伤），但 **try_move 实际“stayed”——地形阻挡走不到**（(7,15)、(6,14) 都试了）。
  2. **Oswin→(8,9) Steel lance 打 E10(11HP)**：预测 19 伤害/76% 命中（E10 反击显示 Mt0）→ **未命中**（E10 仍 11HP，Oswin 39）。
  3. **Sain(7,8) 用 Iron lance 打 E10（12 伤害/76% 命中，E10 11HP）** → **命中击杀 E10**（Sain 5HP 无伤）。随后 Hector、Lyn 待命 → T10 EP：
     - **Sain 阵亡（0/25）**；**Eli 从背人状态被放下、活着 4/20 @(7,8)**（★新发现：**背人的单位阵亡时，被背的单位不会死，会掉在相邻/原格存活**）；**Hector 4/26**（-3）；**Oswin 36/39**（-3）；Lyn 28 无伤。**未 GAME OVER**（Sain 非领主）。
     - 保存 **ch20_027_t11.sav**（T11 起点：Eli 4/20@7,8、Hector 4/26@5,7 背Kent、Lyn 28@5,9、Oswin 36@8,9 背Nils；敌 E9 12@7,7、E4 9@8,8、E2 20@9,8、E5 24@7,6、E7 26@10,8…）。两位领主仅 4HP，判断难以继续。
- **当前基**：已回载 **ch20_023_t10.sav**（T10 起点，Hector5/Sain19）。新增备选：**026_t10d**、**027_t11**（另有 024_t10b、025_t10c）。
- **下轮方向**：三个 T9 站位变体都只是把伤害在 Hector/Sain 间挪动。可能需要换到 T8 或更早重排（例如让 Sain 在 T8 就先把 Iron sword 交易给 Lyn、或让 Nils 落下用 Elixir/Ninis's Grace）。`027_t11` 里 Eli/Hector 各 4HP 且 Sain 已亡，基本是死路。


## R1312 第20章 T8-T10 新线（Round 35/256）★★让 Nils 落地 + 南撤：T9 全员无伤；Nils Dance 让 Oswin 一回合双杀 E8/E1！
- **T8 新流程（从 016_t8）**：
  - **Oswin→(6,7) 后 Drop Nils**：放大镜确认 Nils 实际落在 **ch20_006 记错了… 实际落点 (6,8)**（drop 光标可选项只有 (6,8)/(5,7)；最后确认结果为 (6,8)）。Oswin f=0x2、Nils f=0x2（本回合均不可再动）。
  - **Eli→(7,10)**（Wait；安全格）；**Hector→(8,10)**（Wait，那里只受 E1 9 伤）；Lyn 留 (7,7)、Sain 留 (7,6)（往南的格子全在房屋/树林后面，try_move 全部“stayed”）。
  - **T8 EP 结果：Eli/Hector/Lyn/Oswin/Sain 全部无伤！！** 只有 Nils 6→1、Merlinus 2→1（被 E1/E17 等打）→ **T9 起点 = ch20_028_t9e.sav**：Eli19/20@(7,10)、Hector17/26@(8,10)背Kent、Lyn28@(7,7)、Oswin39@(6,7)、Sain19@(7,6)、Nils 1/14@(6,8)、Merlinus 1/21@(2,7)；敌：E1 20@(8,8)、E8 20@(8,7)、E3 21@(10,3)、E5 24@(12,7)、E9 23@(7,4)、E10 23@(11,7)、E11 10@(2,8)、E2 20@(16,7)、E4 24@(17,7)、E7 26@(19,9)…
- **★T9 连环：Oswin Javelin 杀 E8 → Nils Dance 刷新 Oswin → Oswin Steel lance 杀 E1**：
  - Oswin（在 (6,7)）**Javelin 打 E8(8,7)**：预测 **21×2 伤害、命中 91%**（E8 Lightning 对 Oswin res7=0 伤）→ 命中击杀，Oswin 39。→ 存 **ch20_029_t9f.sav**。
  - **Nils（1HP 在 (6,8)，紧邻 Oswin）→ 菜单 Dance（Ninis's Grace 15→14）→ 目标选 Oswin（A）** → **Oswin f 0x2→0x0（刷新，可再动）**。
  - **Oswin→(7,8) 后 Steel lance 打 E1(8,8)**：预测 **26×2、命中 100%**（E1 Shine 反击 2×2=4）→ 命中击杀。→ E1、E8 **一回合双杀**，Oswin 仍 39/39！Oswin f=0x2。
  - 剩余 Eli/Hector/Sain/Lyn 动作：用脚本按"敌伤害总和"排序试 `try_move`——**只有 Hector 成功走到 (5,8)**（总伤 2）；Eli/Lyn/Sain 试了≤8 的候选格全不可达（南面全被房屋/树林挡住），只好原地 Wait。
  - **T9 EP**：**Eli 19/20（无伤）、Hector 17/26（无伤）、Lyn 28 无伤、Oswin 39 无伤、Sain 19→11（-8）**；**Nils（1HP）阵亡（0/14）**、Merlinus 阵亡。→ **T10 起点 = ch20_030_t10e.sav**
- **T10 起点（ch20_030_t10e.sav）**：Eli 19/20@(7,10)；Hector 17/26@(5,8)（背 Kent 8）；Lyn 28/29@(7,7)；Oswin 39@(7,8)（已无乘客）；Sain 11/24@(7,6)；Nils、Merlinus 阵亡。敌 16：E1 22@(25,7)（增援）、E8 21@(25,6)、E2 20@(9,7)、E4 24@(10,7)、E5 24@(8,7)、E3 21@(10,3)、E9 23@(2,6)、E10 23@(6,9)、E11 10@(6,7)、E7 26@(15,8)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、E17 20@(0,12)、E6 25@(24,11)、Boss 42@(24,13)。
- **对比**：此前 023_t10 是 Eli14（被背）、Hector5、Sain19；现在是 **Eli19、Hector17、Oswin39、Lyn28、Sain11** → 两个领主状态大幅改善（Hector 从 5→17），只是少了 Nils（已用 Dance 一次后猝死）与 Merlinus。
- **下轮建议**：T10 从 030_t10e 继续。可先看能否用 Oswin（无乘客、可自由行动） Steel lance/Javelin 清 E5(8,7)/E2(9,7)/E10(6,9)/E11(6,7)（E5 24HP、def3；E10 23HP；E11 10HP）；Eli Rapier（19HP）对付 E11(10HP 骑兵？)/E2 弓等。别再让 Hector/Eli 挨集火；南面地形是房子，不要指望南撤。


## R1313 第20章 T10→T11 新线续（Round 36/256）：杀 E2、E11；T10 EP Sain 阵亡但反杀 E4/E10、打残 E9/E7，敌剩 13
- **T10（从 ch20_030_t10e）**：
  - **Oswin→(9,8)，Steel lance 打 E2(9,7)**：预测 22 伤害/92% 命中（弓手贴身不能反击）→ 命中击杀 E2；Oswin 39 无伤 → 存 ch20_031_t10f（中间）。
  - **Sain→(6,8)（(6,6) 是墙走不到），Iron lance 打 E11(6,7)**：预测 11×2 / 命中 82%（E11 Poison lance 反击 5、47%）→ 命中击杀 E11；Sain 11/24 无伤。
  - 剩 Eli/Hector/Lyn 未动：脚本按"伤害总和"从小到大挨个 try_move：**只有 Hector 走到 (4,7)**（总伤 7）；Eli（≤12 的候选 3 个）和 Lyn（≤20 的 0 个）全部不可达/走不了 → 原地 Wait → T10 EP。
- **T10 EP 结果**：**Sain 11→0 阵亡**；**Oswin 39→36（-3）**；Eli 19、Hector 17、Lyn 28 都无伤。敌方在 EP 中：**E4(24HP)、E10(23HP) 被反击打死**；**E9 23→11**、**E7 26→4**（Sain/Oswin 的 Iron lance/Steel lance 反击造成）→ 敌从 16 减到 13。→ **T11 起点 = ch20_032_t11b.sav**。
- **T11 起点（ch20_032_t11b.sav）**：Eli 19/20@(7,10)；Hector 17/26@(4,7)（背 Kent 8）；Lyn 28/29@(7,7)；Oswin 36/39@(9,8)；Nils、Sain、Merlinus 阵亡。敌 12：E1 22@(22,7)、E8 21@(22,6)、E3 21@(10,3)、E5 24@(8,8)、E7 **4**@(10,8)、E9 **11**@(6,7)、E6 25@(24,11)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、E17 20@(0,12)、Boss 42@(24,13)。
- **T11 可打**：E7(4HP) 紧贴 Oswin 的 (9,8)（Steel lance 可秒）；E9(11HP) 可让 Oswin→(6,8) Steel lance（18 伤害）秒；E5(24HP) 紧贴 Oswin，Steel lance 23 差 1 点（可先用 Eli Rapier 打 10 再收）；E3 远程魔法。
  注意 Eli 的位置 (7,10) 被 E5/E7/E9 威胁（E7 4HP 也能打 9 伤），要优先处理。
- **当前基**：**ch20_032_t11b.sav**（T11 起点，敌 12，两个领主 19/17 HP）。参考：030_t10e（T10 起点）、028_t9e、029_t9f。


## R1314 第20章 T11→T16（Round 37/256）：连杀 E5/E7/E9/E1/E4，但 **Eli 中了毒** 每回合掉血，T15 EP 被 E2(1HP) 一箭射死 → GAME OVER
- **T11（从 032_t11b）**：
  - **Oswin→(8,7)，Steel lance 打 E5(8,8)**：预测 23 伤/75% 命中（E5 反击 0 伤/56%）→ 命中，**E5 阵亡**（显示 hp0，可能暴击或伤害足够），Oswin 36 无伤。
  - **Eli→(9,8)，Rapier 打 E7(10,8)**（4HP）：预测 10 伤、命中 100% → **E7 阵亡**，Eli 19 无伤。
  - Hector、Lyn 待命 → T11 EP：**Eli 19→8**（被打掉 11，并升 Lv4 EXP14）；Oswin 36→34；Hector 17、Lyn 28 无伤。
- **T12**：**Oswin 用最后一发 Steel lance（18 伤/90%）杀 E9(8HP)** → **E9 阵亡，Steel lance 用完（此后只剩 Javelin 19）**；Eli→(5,8) 撤；EP：Eli 8→6、Oswin 34→32。
- **T13**：Oswin 想去 (9,4)/(9,5)/(8,4)/(8,3)/(9,3) 打 E3——**全部“stayed”（北面大房子挡路，走不上去）**；全员原地待命 → EP：Eli 6→4、Oswin 32→31。
- **T14**：**Oswin（在 (8,7)）Javelin 打 E1(10,7)**（目标选择→E1；22 伤害/95% 命中，E1 22HP）→ **E1 阵亡**，Oswin 31 无伤；**Lyn→(7,10)**（该格 0 威胁）；Eli/Hector 待命 → T14 EP：**E8 阵亡、E2 20→1HP、E4 23→5HP**（都在打 Oswin 后被 Javelin 反击）；**Eli 4→1HP**。
- **T15**：**Oswin Javelin 杀 E4(5HP)**（目标 E4 Steel sword，18 伤/100%）→ E4 阵亡；其余待命 → T15 EP：**E2（1HP）移动到 (6,9) 后一箭射死 Eli（1HP）→ GAME OVER**（Eli HP0/20@(5,8)）。
- **★★中毒（Poison）发现**：Eli 自 T11 EP 起 HP 每回合持续掉（19→8→6→4→1→0），**T11 EP 被 E9（武器 0x18 = Poison lance）击中后中毒**；此后每回合开头掉 2~3HP（与治疗无关），队伍**没有解毒药/回复手段（Nils 死了，Elixir 随他消失）**。→ **Eli/Hector 这类领主绝不能挨 Poison lance（E9/E10/E11 的 0x18 武器）的刀；否则即使没被当场打死也会慢性死亡**。
- **回载**：**ch20_032_t11b.sav**（T11 起点；Eli 19 未中毒）。本轮新存档：033_t13、034_t15（都通向上面这条死路，留作参考）。
- **下轮想法**：T11 先**杀 E9（11HP，Oswin→(6,8) Steel lance 18 伤）**，让 E7（4HP）留给 Eli 或用别的办法——避免 Eli 被 E9 的毒枪打中。可考虑：Oswin 杀 E9 → E5 24HP 暂留（E5 Hand axe 对 Eli 10 伤，Eli 19 能扛 1 下）→ Eli 待在某些位置/或杀 E7；需重新计算 T11 EP。


## R1315 第20章 T11→T13（Round 38/256）：改杀 E9（避免毒枪）成功；又杀 E7、E5；T13 状态
- **T11（从 032_t11b，重打）**：
  - 先发现 **Oswin(9,8) 走不到 E9 相邻格**（(8,8)=E5、(7,7)=Lyn 挡路）→ 改走 **(8,7)**，用 **Javelin**（射程2）打 E9。
    - 操作要点：Attack 菜单里默认 **Steel lance 只能打贴身 E5**（面板显示 Handaxe）；**按 B 退回武器列表→Down 选 Javelin→A**，此时目标默认仍 E5；**按 Right 左右切换目标**，面板武器名变**"Poison lance"** 即为 E9（HP11，Oswin 伤害14，命中85%）→ A 确认 → 命中击杀 **E9**（Oswin 36→36 无伤）。→ 存档 ch20_033_t13? 不，见下。
  - **Eli→(8,9)**（(9,8)/(10,9) 都走不到，因为 E5 挡路），Rapier 打 **E5**（24→**13**，Eli 19 无伤；11伤/100%）。在此位置菜单只能打 E5（E7 够不着）。
  - Hector/Lyn 待命 → T11 EP：**E7(4HP) 死亡**（反击/被反击）、**E5 被移到 (7,10) 剩 13HP**、**Eli 19→8**（-11）、Oswin 36→34（-2）、Lyn 28 无伤。
- **T12**：**Oswin→(7,9) Steel lance 打 E5(13HP)**（23 伤）→ 命中击杀 **E5**；Oswin 34 无伤。（Oswin 还有 Javelin18/Steel lance若干）。
  - Eli/Hector/Lyn 待命 → T12 EP：**Eli 8→7（-1）、Oswin 34→32（-2）**，Lyn 28 无伤；**敌 12** → **T13 起点 = ch20_035_t13b.sav**。
- **T13 起点（ch20_035_t13b.sav）**：Eli 7/20@(8,9)；Hector 17/26@(4,7) 背Kent；Lyn 28/29@(7,7)；Oswin 32/39@(7,9)。敌 12：E1 22@(14,7)、E8 21@(15,7)、E3 21@(10,3)、E4 24@(20,5)、E2 20@(22,8)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、E17 20@(0,12)、E6 25@(24,11)、Boss 42@(24,13)。
- **对比上一轮**（033_t13）：Eli 6、Oswin 34；本轮 Eli 7、Oswin 32 —— 差不多，但**没让 E9 毒枪命中**（Eli 只可能被 E7 的 Poison axe 影响，需下轮确认）。E1/E8 从 (18,7)/(18,6) 到了 (14,7)/(15,7)（更快贴近）。
- **下轮**：T13 可以 Oswin 前出打 E1/E8（它们到 14,7/15,7；Oswin 从 (7,9) 走 4 → 到 (10,9)/(11,8) 等附近？）——先算；Eli 7HP 要躲 E3 的魔法（E3 Shine 对 Eli 7 伤=必杀）与任何攻击；Lyn/Hector 没武器只能站着。


## R1316 第20章 T11→T13 再试（Round 39/256）：改让 Eli 远避（去 (5,12)）躲毒；杀 E9、E17；仍回到 T13 险境
- **确认中毒机制（查 Fire Emblem Wiki）**：GBA FE7 的毒每回合开始掉血，**可以掉死单位**（Echoes 之后才改成不会死）；Eli 的 [13] 字节 0x40 即中毒位（别的单位 0x00）。
- **重打 T11（从 032）**：
  - **Oswin→(8,7)** 后：Attack→武器列表（Steel lance 只能打贴身 E5）→**按 B 会退回单位菜单（不是武器列表！）**要当心；正确：**在武器列表里按 Down 直接选 Javelin → A** → 目标默认为 E5（Handaxe）→**按 Right 循环**到 panel 出现 "Poison lance"（E9，HP11，伤害14，命中85%）→ A 确认 → **E9 阵亡**（Oswin 36）。
  - **Eli→(5,12)**（避开 E7 Poison axe 的射程6；(4,12) 等是墙/走不到）→ 待命。
  - ↑此处小坑：一度误按 Rescue（把 Lyn 背起来了），回载 032 重做才正确。
  - T11 EP：**Eli 19→14（-5，无中毒）**、Oswin 36→33；E7 移到 (7,8) 4HP、E5 到 (5,10)、E17 到 (4,13)。
- **T12**：**Oswin Javelin 打 E7(4HP，命中68%)→ 未命中**（E7 仍 4HP，Oswin 已动）；**Eli→(5,13) Rapier 打 E17(20HP)**：预测 12×2、命中100% → 击杀 **E17**；Eli 14→9（升 Lv4，HP上限21）；Hector/Lyn 待命。
- T12 EP → **T13 起点 = ch20_036_t13c.sav**：**Eli 9/21@(5,13)**、**Hector 12/26@(4,7)** 背Kent、**Lyn 28/29@(7,7)**、**Oswin 32/39@(8,7)**；敌 12：**E5 24@(5,11)、E7 4@(5,7)**、E1 22@(14,7)、E8 21@(15,7)、E3 21@(10,3)、E4 24@(20,5)、E2 19@(22,8)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、E6 25@(24,11)、Boss 42@(24,13)。
- **T13 评估**：Eli（9HP）在 (5,13) 同时被 **E5（射程7，10伤）与 E7(4HP，射程6，9伤)** 瞄着；这回合 Oswin 从 (8,7) 走4 到不了 E5 的相邻格（(6,11)/(5,10) 等都要 6 步），也打不到 E7（距离3 > Javelin射程2，要走到 (6,7) 才能贴身）…… 局面可能又是死路。
- **存档**：`ch20_036_t13c.sav`（T13 新线）；另有旧线 `ch20_035_t13b.sav`（Eli 7 中毒）、`ch20_032_t11b.sav`（T11 起点）等。
- 参考：本轮试探中 **E17 的 Lightning 打 Eli 标称"14HP 挨 12×2"其实是 Eli 打 12×2**；Eli 实际只掉 5。

## R1317 第20章 T13→T16（Round 40/256）：连续清掉 E5/E1/E7，敌剩 10；但 Hector 只剩 4HP
- **T13（从 036_t13c）**：Oswin→(6,7) 用 Javelin 打 E7(4HP，68%命中) → **未命中**（E7 照旧 4HP）；Eli/Hector/Lyn 待命 → T13 EP：**E7 被 Oswin 的反击打死**（它打 Oswin 0 伤、被 Javelin 反击 18 伤）；**Eli 9 无伤**（E5 没打他）、Hector 12→10、Lyn 28 无伤、Oswin 32→30。
- **T14**：**Oswin→(5,10)（(6,11) 走不到），Javelin 打 E5(24HP)**：预测 19 伤/70% 命中 → 命中：**E5 24→5HP**；**Eli→(5,12)，Rapier 打 E5(5HP)**（11 伤/100%）→ **E5 阵亡**（Eli 9 无伤）。**Lyn→(7,10)**（安全格）、Hector 待命 → T14 EP：**Eli 9 无伤**、Hector 10→8（-2）、Oswin 30→29（-1）、Lyn 28 无伤；**敌 11**。
- **T15**：**Oswin→(6,8)，Steel lance 打 E1(22HP@6,7)**：预测 16×2、命中 100%（E1 速度1，被二连）→ **击杀 E1**（Oswin 29 无伤）；**Eli→(5,13)**（安全格）、**Lyn→(4,10)**（(3,11)/(4,12) 等走不到，只有 (4,10) 通）、**Hector→(5,7)**（(4,7) 的其它候选格全被地形堵死，只挪了 1 格）。
  - T15 EP：**Eli 9 无伤**、**Lyn 28 无伤**、Oswin 29→27（-2）、**Hector 8→4（-4）** → **敌 10**（E1、E5、E7 都死了）。
- **T16 起点（ch20_037_t16.sav）**：Eli 9/21@(5,13)；**Hector 4/26@(5,7) 背 Kent**；Lyn 28/29@(4,10)；**Oswin 27/39@(6,8)**。敌 10：**E2 19@(7,7)、E4 24@(5,8)、E8 21@(6,7)**（三只都贴着 Hector/Oswin）、E3 21@(10,3)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、E6 25@(24,11)、Boss 42@(24,13)。
- **T16 需要**：Hector 4HP 被 E4/E8/E2 三只围着（E4 3 伤、E8 6 伤、E2 3 伤），必须马上处理；**Oswin(6,8) 与 E4(5,8)、E8(6,7) 都相邻**，Steel lance 还能各打一发（2 次）——但只有一次行动。可考虑先杀 E8（伤害更高、21HP）、或先杀 E4。
- **存档**：`ch20_037_t16.sav`（T16 起点）。上一档 `ch20_036_t13c.sav`（T13）。其它：`ch20_035_t13b`（毒线）、`ch20_032_t11b`（T11）等。


## R1318 第20章 T16→T17（Round 41/256）：Oswin 杀 E8；Hector 4HP 无处可逃 → T16 EP 阵亡 GAME OVER
- **T16（从 037_t16）**：**Oswin 在 (6,8) 用 Javelin 打 E8(6,7,21HP)**（预测 13×2=26、命中95%）→ 命中击杀 **E8**；Oswin 27 无伤。
  - 注意：武器列表只列“能打到某目标的武器”，当时只显示 Javelin 17（Steel lance 不显示）；目标信息面板显示 "Steellance" → 即目标 E8。
- **用脚本评估 T16 每条路上 Hector/Eli/Lyn 最安全可达格**（corner：Hector 从 (5,7) 出发所有可达格的“敌伤害总和”最低也是 6——E4 3 + E2 3；Eli 能到 (0,13) 0 伤；Lyn 能到 (0,10) 11 伤）：
  - 执行：**Hector→(0,7)**、**Eli→(0,13)**、**Lyn→(0,10)** → T16 EP：**Hector 4→0 阵亡 → GAME OVER**。
- **教训**：Hector 4HP 时被 E4(5,8) 与 E2(7,7) 两只同时覆盖（行走范围内**没有任何0或≤3伤的格子**），**必须提前（更早回合）保住 Hector 的 HP**；这个 T13→T16 的线到此为止。
- **回载**：**ch20_036_t13c.sav**（T13 起点：Eli 9/21、Hector 12/26、Lyn 28、Oswin 32/39；敌 12）。
- **仓库中参考线**：`ch20_037_t16.sav`（T16，Hector 4HP，走不通）；`ch20_035_t13b.sav`（Eli 中毒线）；`ch20_032_t11b.sav`（T11 起点）。


## R1319 第20章 T13→T16 新变奏（Round 42/256）：T15 改杀 E8；T16 杀 E2；但 Eli 无安全格可退 → E4 追杀 → GAME OVER
- 从 036_t13c 重演：**T13** Oswin→(6,7) Javelin 打 E7（68%，又 miss）→ T13 EP：E7 被反击死掉，Eli 9 无伤，Hector 12→10，Oswin 32→30。
- **T14**：Oswin→(5,10) Javelin E5（19伤/70%命中）→ E5 24→5；Eli→(5,12) Rapier 杀 E5；Lyn→(7,10)；Hector 待命 → T14 EP：Eli 9 无伤、Hector 10→8、Oswin 30→29 → T15：敌11（E1 22@6,7、E2 19@9,7、E4 24@8,7、E8 21@7,7、E3…）。
- **T15（改成先杀 E8，因为 E8 对 Hector 6伤而 E1 0伤）**：**Oswin→(7,8) Javelin 打 E8(7,7,21HP)**（命中95%）→ **E8 阵亡**，Oswin 29 无伤；Eli→(5,13)、Lyn→(4,10)、Hector 留 (4,7) → T15 EP：**Hector 8→2（-6）**、Oswin 29→27、Eli 9 无伤、Lyn 28 无伤 → **T16 起点**（未另存）：Eli 9@(5,13)、Hector **2/26**@(4,7) 背 Kent、Lyn 28@(4,10)、Oswin 27@(7,8)；敌 10：E1 22@(5,7)、E2 19@(6,7)、E4 24@(5,10)、E3 21@(10,3)、E6/E13/E14/E15/E16/Boss。
- **T16**：
  - 先试 Oswin 原地 Javelin 打 E2：预测 **18 伤**（E2 19HP → 差1杀不死）→ 取消。
  - **Oswin→(6,8)，Steel lance 打 E2**：22 伤/90% → **击杀 E2**，Oswin 27 无伤。
  - Eli 想从 (5,13) 撤到 (0,14)（距 E4(5,10) 是 9 > 射程8）→ **try_move (0,14) 不可达**；只能走到 **(0,13)**（距 E4 正好 8 = 射程界内！）——**我误把“距离==reach”的格子当成安全** → 错误。
  - T16 EP：**E4 移到 (1,13) 打 Eli（10伤）→ Eli 9→0 阵亡 → GAME OVER**。
- **教训**：算“安全格”时 `dist <= mov+rng` 即算进射程（**等号也算**），(0,13) 对 E4 的 reach8 恰为 8 → 仍在射程；且 try_move 的候选列表不能在循环里混入不安全格。
- **回载**：`ch20_036_t13c.sav`（T13 起点）。


## R1320 更正（Round 43/256）：★[13]=0x40 不是中毒标记（之前 R1316 的"中毒位"判断有误）
- 证据：**`ch20_032_t11b.sav`（T11 起点，Eli 19/20 很健康）的 Eli [13] 也已经是 0x40**；`ch20_036_t13c`（T13）Eli 9/21 且**连续 3 个回合（T13→T14→T15→T16）HP 一直是 9，没掉血** → 不可能是中毒（毒每回合掉血）。
- 结论：`[13]=0x40` 可能是别的固定标记（领主/患者/状态位），**不能用它判断中毒**；此前 R1314/R1316 里“Eli 中毒”的判断应以实际掉血现象为准：
  - 现象上一次（Round 37 线）确实异常掉血 19→8→6→4→1→0，但当时也可能只是多个敌人反复攻击所致，不能完全归因为毒。
  - **目前可确定的是：036_t13c 这条线的 Eli 没有持续掉血（9HP 稳定）**，还可以继续打。
- 本存档（036_t13c）Eli 9/21、Hector 12/26、Lyn 28/29、Oswin 32/39；敌 12（E5 24@(5,11)、E7 4@(5,7)、E1 22@(14,7)、E8 21@(15,7)、E3 21@(10,3)、E4 24@(20,5)、E2 19@(22,8)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、E6 25@(24,11)、Boss 42@(24,13)）。
- **回载**：`ch20_036_t13c.sav`（T13 起点）。


## R1321 第20章 T13→T16 再走（Round 44/256）：★菜单操作教训（B 在武器列表=退回单位菜单；Up 会绕圈）；T16 失误后 Hector 阵亡
- **本轮流程（036_t13c 重打）**：
  - T13：**Oswin→(6,7) Javelin E7 → 这回合命中（68%）→ E7 当场阵亡**（Oswin 32→30，被反击 2）。→ T14：Eli 9@(5,13)、Hector 10@(4,7)、Lyn 28@(7,7)、Oswin 30@(6,7)；敌 12。
  - T14：Oswin→(5,10) Javelin E5→5HP；Eli→(5,12) Rapier 杀 E5；Lyn→(7,10)；Hector 待命 → T15：Eli 9@(5,12)、Hector 10@(4,7)、Lyn 28@(7,10)、Oswin 30@(5,10)；敌 11（E1 22@6,7、E8 21@7,7、E4 24@8,7、E2 19@9,7、E3 21@10,3…）。
  - T15：Oswin→(7,8) Javelin E8 →命中（95%）击杀；Eli→(5,13)；Lyn→(4,10)；Hector 待命 → T16：**Eli 9@(5,13)、Hector 2/26@(4,7)、Lyn 28@(4,10)、Oswin 27@(7,8)**；敌 10：E1 22@(5,7)、E2 19@(6,7)、E4 24@(5,10)、E3 21@(10,3)、E6/E13/E14/E15/E16/Boss。
  - T16：**要 Oswin→(6,8) 用 Steel lance 杀 E2**——但**两次操作失误**：
    1) 在武器列表里按 B 想“退回列表”→ 其实**退回了单位动作菜单**；再按 Down → 光标落在 **Item** 上 → 误开物品菜单；
    2) 再试时在单位菜单（Attack/Item/Wait）上按 **Up×4** “归顶”→ 菜单是环绕的，**Up 一次就从顶项的 Attack 绕到 Wait** → 最后选中了 Wait → **Oswin 这回合只做了 Wait**（还走位到了 (6,8)）；E2 仍是 19HP。
    3) 然后 Eli/Hector/Lyn 待命 → T16 EP：**Hector 0/26 阵亡 → GAME OVER**（E2 3伤 / E4 3伤 都足够打死 2HP 的 Hector）。
- **★★操作端正**：
  - **武器列表里选武器：直接按 Down/Up 换；不要按 B**（B = 退回单位菜单）。
  - **单位菜单（Attack/Item/Trade/Wait）是环绕的**：从顶项按 Up 会绕到 **Wait**；要选顶项就**别按方向键**（菜单打开时光标就在 Attack 顶上）。
  - 稳妥做法：进任何菜单前先 cua 截屏看光标；或进菜单后直接按 A 选默认（顶项）然后核对 wlist/fc 的 OCR 是否与预期一致，不一致就 B 退出重来。
- **回载**：`ch20_036_t13c.sav`（T13 起点）。上一轮 (R1319/R1320) 的结论仍作数：`[13]=0x40` 非中毒；036 线的 Eli HP 稳定（9）。


## R1322 第20章 T13→T16 再走（Round 45/256）：T16 正确流程击杀 E2；但 EP 中 E4 杀 Eli → GAME OVER
- 重演（036_t13c）：T13 Oswin→(6,7) Javelin E7（68%）这次的 RNG 又 miss 了 → T13 EP 里 E7 被反击死；T14：此时 try_move(3,5,10) 第一次返回 None（疑似选人瞬时问题），重试成功；Oswin Javelin E5→5HP，Eli→(5,12) Rapier 杀 E5；T15：Oswin→(7,8) Javelin E8（95%）→击杀；到 T16：Eli 9@(5,13)、Hector 2@(4,7)、Lyn 28@(4,10)、Oswin 27@(7,8)；敌 10（E1 22@5,7、E2 19@6,7、E4 24@5,10、E3 21@10,3…）。
- **T16 正确执行菜单**：Oswin→(6,8) → 菜单 A（Attack，不按方向键）→ 武器列表 **Down**（不是 B）→ Steel lance → 预测 **22 伤/90%** → 确认 → **E2 阵亡**（Oswin 27 无伤）。
- 随后 Eli/Hector/Lyn 待命 → **T16 EP：E4 从 (5,10) 移到 (5,12)，打 Eli（10 伤）→ Eli 9→0 阵亡 → GAME OVER**（Hector 2HP 也同时在 E4 的射程内——AI 按“能击杀”挑目标，选了 Eli）。
- **结论**：T13→T16 这条线在 T16 无法同时保住 Eli(9HP) 与 Hector(2HP)：两者都在 E4(5,10) 的 reach8 内，且用 mov5 走不到任何安全格（此前算过：Eli 的 (0,14) 走不到）。
- **回载**：`ch20_036_t13c.sav`（T13 起点）。

## R1323 第20章 T12→T26（Round 46/256）：从 032_t11b 重打的新线一路清到敌剩5！Eli/Hector/Lyn 都活着
- 回载 **032_t11b.sav**（T11 起点），按上一轮结果从 T12 继续：
  - **T12**：Oswin Javelin 杀 E7（4HP，68%命中这次中了）；Eli→(9,13)、Hector/Lyn 待命 → T12 EP：E17 打 Eli（7伤，Eli 14→9），E5 移到 (5,6) → T13。
  - **T13**：Oswin→(5,7) 用 **Steel lance** 打 E5（23伤/75%命中）→ E5 1HP；**Eli→(8,13) Rapier 杀 E17**（12×2、100%）→ 敌12 → T14：Eli 4、Hector 11、Lyn 28、Oswin 30。
  - **T14**：Oswin 原地（5,7）**Javelin 收掉 E5（1HP）**；Lyn→(2,7)；Eli/Hector 待命 → T15：Oswin 28、敌10。
  - **T15**：Oswin→(6,7) Javelin 杀 E8（13×2、95%；Oswin 26）；Eli→(3,13)；Hector→(0,7)；Lyn→(3,7) → EP：E2 移到 (5,7) 打 Lyn（28→17），E4 移到 (4,7) 打 Oswin（26→24）→ T16。
  - **T16**：Oswin Javelin 打 E4（17伤/100%，射程2不吃反击）→ E4 6HP；Eli→(0,12)（0伤安全格）；Hector 待命 → EP：E2 打 Lyn（17→6），E4 打 Oswin（24→21）→ T17。
  - **T17**：**Oswin Javelin 杀 E4**（6HP，17伤/100%）→ 敌8；Eli/Hector/Lyn 待命 → EP：E2 打 Oswin（21→20）→ T18。
  - **T18**：Oswin Javelin 打 E2（18伤/85%）→ E2 1HP；之后 EP 里 E2 攻击 Oswin 被反击 → **E2 阵亡**，敌7 → T19（Oswin 20、Lyn 6）。
  - **T19**：Oswin（6,7）原地 Javelin 打 E2（此时 E2 还在）……实际上 E2 已在 T18 EP 死。T19 存档 042_t19 显示 Oswin 在 (3,7) 背着 Lyn —— 见下。
  - **T18 补救关键**：第一次从 T17 重打时 Lyn 在 (3,7) 被 E2 打死 GAME OVER → 回载 041_t17 重来：**Oswin→(3,7) 用 Rescue 背起 Lyn**（菜单 Rescue→选 Lyn→A），Lyn 被背在身上安全。
  - **T20**：Oswin（背着 Lyn）→(3,6) **Visit 村庄** → 得到 **Restore staff（10次）**；注意 Visit 后 Oswin 仍可行动（菜单又出现），要再选 Wait 才结束回合。
  - **T21**：Oswin→(2,7) 用 Drop 把 Lyn 放到 (3,7)；T22：Lyn→(1,7) 让路、Oswin→(6,7)；T23：Oswin→(10,7)；T24：Oswin→(13,6) → EP：E3（10,3）主动打 Oswin（2伤，18）被 Javelin 反击杀；T25：Oswin→(16,7) → EP：E15（21,6）打 Oswin 被反击杀。
  - **T26 起点（已存 043_t26）**：Eli4/20@(0,12)、Hector11/26@(0,7)背Kent、Lyn6/29@(1,7)、Oswin18/39@(16,7)，Javelin 7次；**敌5**：E13 21@(20,3)魔法、E14 22@(24,1)弓、E6 25@(24,11)斧、E16 21@(3,0)魔法、Boss 42@(24,13)（0x21 mt15射程1 + 钢弓射程2；对 Oswin：钢弓9伤/近战15伤）；金币8780G。
- **教训/发现**：
  - 我方三名领主（Eliwood/Hector/Lyn）任一阵亡 → **GAME OVER**（Lyn 6HP 被打死时确认）。
  - 本关北侧/西侧被山挡住：Oswin 从 (3,6) 只能沿第7行向东；从 (10,7) 只能往东/南；到 (13,6) 后可北上到 (13,2)/(14,3) 等。
  - **魔法师型敌人（E3/E15 等）会原地等到 Oswin 进入其射程（2格）才主动攻击**，被 Oswin 的 Javelin 反击直接反杀（E3、E15 都是这样死的）。
  - 村庄 Visit 不消耗行动（可再行动）；Rescue 后 Oswin 仍可攻击（但命中下降：Javelin 对 E2 85%→67%）。
  - 无回复道具（Eli 的 0x79=Mine 地雷；Lyn 的是 Red Gem/Horseslayer/Longbow/Orion's Bolt/Torch）；Oswin 的 0x4f=Restore 杖（用不了）。Boss 42HP 且会用钢弓反击，Oswin 18HP 目前打不过，需要想办法（先杀 E6、或找地形/道具）。

## R1324 第20章 T26→T27（Round 47/256）：重启 mGBA（35.4→59.8fps）；T26 Oswin 东进(20,7)，EP 反杀 E13，敌剩 4
- **重启**：用户反馈卡顿；重启前 mGBA 标题 35.4 fps，8765 端口有 CLOSE_WAIT/FIN_WAIT_2 堆积。按流程：关闭 mGBA → cua 重新启动 → Ctrl+O 载入 `roms/FE7.gba` → 工具(T)→脚本…→ dofile bridge → 运行 → `fe7ctl.py load ch20_043_t26.sav`。重启后 **59.8 fps**，桥正常。
- **T26**：Oswin→(20,7) 待命；Eli/Hector/Lyn 待命 → EP：E13（20,3）来打 Oswin（1伤，18→17）被 Javelin 反击杀 → **敌剩 4**：E6 25@(24,11)、E14 22@(24,1)、E16 21@(3,0)、Boss 42@(24,13)。
- **注意**：`fe7game.py cursor-move --to` 用的是屏幕像素坐标，相机会随光标滚动；按“世界坐标-相机偏移”推算出 (24,13) 后光标停在 Plain 且无单位，说明相机偏移会变，**不能**简单用屏幕格推世界格。用光标扫 (10..14,4..9) 区域也没看到敌人（可能扫的是别的世界格）。Boss 的实际显示位置待查。
- **Boss 分析**：Boss 42HP def12，武器 0x21（mt15、射程1、hit70）+ Steel bow（mt9、射程2）；对 Oswin（def16）：钢弓 9 伤、近战 15 伤；Oswin 17HP 最多吃 1-2 下，Javelin 11 伤要 4 下 → 目前硬拼打不过。若站 +2 DEF 地形（砦/门）则钢弓 7 伤，18HP 可吃 2 下（17→10→3），仍差一下；若有更强枪（Steel/Silver lance，15-19 伤，3 下）或回复药，胜算大增。**下一步找商店/村庄/砦**。

## R1325 第20章 T27 试探（Round 47/256）：★Boss 和 E6 都会主动移动！Oswin→(22,9) 被 Boss+E6 围杀（17→0）
- 从 044_t27（Oswin 17@(20,7)）让 Oswin 走到 (22,9) 待命 → EP：**Boss 从 (24,13) 移到 (22,10)（6 格！）打 Oswin 15 伤（17→2）；E6 从 (24,11) 移到 (23,9) 再打 2 伤 → Oswin 阵亡**。
- 结论：**Boss（mov6、射程1、攻击31）与 E6（mov5、攻击18）不是原地不动的守卫，会主动接近攻击**；Oswin 17HP 在 Boss 的 reach7 / E6 的 reach6 范围内会被夹击致死。已回载 044_t27。
- 之前“看不到敌人”是因为相机滚动后 `status.screen_tile` 只是屏幕坐标，用它推算世界坐标会错位（误以为 (24,13) 是空地）；敌人确实在内存坐标 (24,13)/(24,11)/(24,1)/(3,0)。
- 下步思路：① 先找商店/村庄买或拿回复药（Vulnerary 等）再打 Boss；② 或用森林/砦地形 +2DEF、拉长 Boss 移动路线逐个击破 E6 再打 Boss；③ Boss 42HP、Oswin Javelin 11 伤要 4 下，每回合被反击 9（弓）/15（斧），需要回复或让 Boss 打不中。

## R1326 第20章 T27→T29（Round 48/256）：找到 Armory(7,6)/Vendor(7,12)/第二村庄(1,9)→Light Rune；买 Javelin；发现 E16 会移动
- **商店/村庄位置（光标读地形确认）**：`(7,6)=Armory`（卖 Iron sword 460G、Iron lance 360G、Javelin 400G、Iron axe 270G、Hand axe 300G）；`(7,12)=Vendor`（卖 Heal 600G、Mend 1000G、Fire 560G、Thunder 700G、Lightning 630G —— **没有 Vulnerary/回复药**）；`(3,6)=Village`（已访问得 Restore）；**`(1,9)=Village`（Eli 访问得 Light Rune）**；`(11,11)=House`、`(16,6)=Arena`、`(19,1)/(20,1)/(17,10)/(18,10)/(17,11)/(18,11)/(16,11)=Ruins`。
- **T27**：Eli→(1,9) Visit → **Light Rune（1次，0x7a）**；Hector→(4,7)；Lyn/Oswin 待命 → T28。
- **T28**：Hector→(7,6) Armory 买 **Javelin 400G**（金币 8780→8380；买到的 Javelin 在 Hector 背包里，要给 Oswin 得 Trade）；Eli/Lyn/Oswin 待命 → T29。
  - **商店退出**：选 Shop → 对话 → 商品列表（光标在列表上时 Down 选物品，A → “400 gold. That sound fair? Yes/No” → A 确认 Yes）→ B 退出对话 → 回到地图时单位**仍在店格**，需再按 B 回到“Buy/Sell”再 B 回地图；**回到地图后如果又按 B 会把移动取消**（单位弹回出发格），要改用 Wait。
  - **E16（3,0）是移动的**：T28 曾把 Hector 放到 (5,3)（离 (3,0) 5 格 ≤ reach7）→ E16 移到 (5,1) 打 7 伤（Hector res0，11→4），且 Hector 移动范围内没有格子能逃出 reach7 → 必死；已回载。**安全格：离 (3,0) 的曼哈顿距离 >7**（如 (4,7) dist8、(7,6) dist10、(1,9) dist11）。
  - Hector 从 (7,6) 的可达格只到东南（(5,5),(5,6),(3,7)…(11,7),(5,8)…(8,10)），**到不了北边的 House (7,2)**（被建筑/墙挡）。
- **Boss 附近地形**：Boss (24,13)=Plain；周围 Forest：(22,13)、(23,11)、(25,12)；x=21 列 y=10..14 是 Fence（不可通行）；Boss reach7 / E6 reach6 会主动接近攻击。
- **现状（已存 045_t29，T29 起点）**：Eli 4/20@(1,9) Rapier28/Mine1/**Light Rune1**；Hector 11/26@(7,6) Longsword18/**Javelin20**；Lyn 6/29@(1,7)；Oswin 17/39@(20,7) Javelin6/Thunder35/Pure water2/Restore10/0x3f30；金币 **8380G**；敌4：E6 25@(24,11)、E14 22@(24,1)、E16 21@(3,0)、Boss 42@(24,13)。
- **Boss 战思路**：无回复药；Oswin 17HP 最多吃 1 下（弓9/斧14-15）。可在 Forest (22,13) 用 Javelin 远程打（Boss 弓反击 46%命中），但 Boss 会移动贴身；Light Rune 可挡一格。需要小心规划或靠 RNG 重试。

## R1327 第20章 T29→T33（Round 49-50/256）：Trade 成功（Oswin 双 Javelin 26次）；Kent 被转到 Oswin 背上后 Drop；敌人大举推进
- **T29**：Hector→(11,7)（想去看 House (11,11)，走不到）；T30：Hector→(16,7)、Oswin→(17,7) 相邻。
- **T31 Trade**：Hector 菜单 → Trade → 选交易对象（左右可切换 Oswin 和被背着的 Kent）→ A 确认 → 交易画面（左 Hector：Longsword18/Javelin20；右 Oswin：Javelin6/Thunder35/Pure water2/Restore10/Shine30）。**Oswin 背包满（5件）时直接给 Javelin 无效**；先把光标移到右边（按 Right）选 Thunder 按 A → **Thunder 给了 Hector，同时 Hector 的 Javelin20 自动到了 Oswin**（Oswin 现在 Javelin 6 + 20 共 26 次）。交易时 **Kent 被转到 Oswin 背上**（Kent 活着：Steelsword21/Armorslayer13/Red gem/Silverbow20/Antitoxin3）；Oswin 菜单实际有 **Drop/Give/Item/Trade/Wait**（OCR 只读到后三项）→ Drop 把 Kent 放到 (18,7)。
- **Kent 中毒**：T31 后 HP 8→5→2（每回合 -3）。
- **T32**：Oswin→(21,7)（离 Boss 9 格、E6 7 格，原以为安全）→ **EP 敌人大举推进**：Boss (24,13)→(23,8)、E6 (24,11)→(23,7)、E14 (24,1)→(22,3)（E16 未动）。说明敌人会主动向最近的我方单位推进（不止在射程内才动）。
- **T33 起点（已存 047_t33）**：Eli4@(1,9)、Hector11@(16,7)、Lyn6@(1,7)、Oswin17@(21,7)、Kent2@(18,7)中毒；敌：Boss42@(23,8)、E6 25@(23,7)、E14 22@(22,3)、E16 21@(3,0)。
- **Boss 战现状**：Boss 42HP def12，Javelin 11伤要 4 下（80%命中）；Boss 弓9伤（46%森林）/斧14伤（31%森林）；Oswin 17HP 最多吃 1 下。E6 会补 2 伤。

## R1328 第20章 Boss 战机制（Round 52-56）：Oleg 数据、攻击范围、Boss 会追人
- **Oleg（Boss，Hero/Warrior 类）**：HP 42、def 12、str 16；武器 **Silver axe（0x21，mt15，range1，命中70）** + **Steel bow（0x2d）** + 0x63（1次）。**但实测：距离 2 时预测面板上 Boss 的 Mt/Hit/Crit 全为 “--” → Boss 不能反击（不能用弓）**，并且**距离 2 时 Boss 也不会主动攻击**（T35 在 (23,5) 打它，EP 里它只是走到 (23,6) 贴身，没远程打）。
- **Oswin 对 Oleg（距离 2，Javelin）**：伤害 10，命中 65%，暴击 4%，Boss 不反击。距离 1（贴身）时：Oswin 10 伤/65%，**Boss 反击 15 伤/61%（Silver axe）**，Oswin 17HP 会被打剩 2，第二下必死（所以贴身硬拼不可行）。
- **Oswin 对 E6（(23,7)，Hammer）**：E6 用 **Hammer（0x26? mt13 对重甲特效）**，预测 Oswin 13×2、命中 76%（E6 速度被 Hammer 拖慢）。T33 先杀 E6 时：一次 13×2 全部命中 → **E6 当场阵亡（25→0）**，Oswin 无伤。
- **EP 反击机制**：敌人主动打 Oswin 后被 Javelin 反击致死（E6、E14 都这样死过）；Oswin 在森林（AVO+20）时敌人命中大幅下降。
- **Boss 会主动追击**：T33 EP 后 Boss 会向 Oswin 移动（第1次 (23,8)→(20,7)/(19,8)；第2次 (23,7) 贴身→被打到 22→再 (22,6)）。**“Boss 消失/打不到”是假象**：其实是因为当时镜头滚动/或我们用 Darcy 偏移推算屏幕格的方法错位；后来把镜头跟着滚动（按 L 找回我方单位对齐 offset）就能看到 & 打到它（Boss 一直在场内，只是屏幕外）。**关键教训：世界坐标 = cursor 屏幕格 + camera 偏移；camera 会随光标滚动，必须每步重新校准（例如按 L 跳到已知单位）**。
- **重要结论（下一轮用）**：
  - ✅ Oswin 站 **距离 2** 用 Javelin 打 Boss：**Boss 不反击、不主动远程打**（但下一回合 Boss 会移动贴身！）。
  - ❌ 距离 1 会被 Silver axe 反击 15。
  - Boss 被打后会追 Oswin（mov 6）。Oswin 17HP 只要保持 **每回合都打一下、然后被 Boss 贴身打一下** 会很快死（15 伤→剩 2→再 1）。
  - 想法：用 **Hector（11HP）或 Eli 的 Light Rune / Mine（地雷）** 帮忙拖延/卡位；或者 Oswin 打完后退到森林（AVO+20）让 Boss 命中降至 ~41%；或者用 **Pure water 无帮助**；或者 **先让 Hector/Eli 走到 Boss 附近当诱饵**（但 11HP/4HP 一碰就死）。
  - 状态：T33 回载（047_t33）→ 需重新设计 T33-T37 的 Boss 战。

## R1329 第20章 Boss 战 T33→T37 再试（Round 57-60/256）：森林原地打 Boss；Oswin 最终死于 EP（死路，回载 047_t33）
- T33：Oswin→(23,6) 攻击 Boss（42→32）；EP：E6/E14 被反击死；Boss 32@(20,7)。T34：Hector→(11,7)、其余待命 → EP Boss 32@(23,7) 回到 Oswin 旁边（Oswin 17@(23,6)）。T35：Oswin 原地待命（不打）→ EP 后进入 T36：Oswin 17@(23,6)、Boss 32@(22,6) 相邻。
- **T36：Oswin 森林原地攻击 Boss**（预测 Oswin 10 伤/65%，Boss 反击 15 伤/61%）→ 命中：Boss 42→**22**；Boss 反击命中：Oswin 17→**2**。其余三人待命 → EP：Boss 攻击 Oswin 命中 → **Oswin 阵亡**（8→0）；Boss 22@(23,7)。只剩 Eli 4HP / Hector 11HP / Lyn 6HP → 无人能破 Boss（Hector 的 Longsword/Thunder 都用不了；Lyn 无武器；Eli Rapier 伤害极低）→ 死路。已存档 `ch20_052_t37_deadend.sav` 并回载 `ch20_047_t33.sav`。
- **R1329 教训**：从 T33 起 Oswin 17HP 最多挨 1 下 Boss（15 伤）；要在 Boss 22 血→0 前不被连续命中，需要 Boss 连续 miss（61%命中→miss 39%）。另外 Eli 的 Rapier 对 Boss（def12）只能打 1-2 伤，Hector/Lyn 无可用武器（Hector 是斧系：Longsword 是剑、Thunder 是书，都不能用）——**击败 Oleg 只能靠 Oswin 的 Javelin，且需要赌 Boss 的 axe 打不中**。


## R1330 第20章通关！（Round 61-64/256）：★迷雾（Fog of War）+ 通关流程
- **★特殊机制确认：本关有迷雾（Fog of War）**——敌方单位只在我方视野内可见/可选为目标；视野约 3 格，且**在玩家回合开始时按当时站位计算**（移动后不会立刻刷新）。所以“Boss 看不见/打不到”不是 bug：距离 >3 时看不到；距离 ≤2 可打（例：T33 从 (23,6) 打 (23,8) 的 Boss ✓；T34 Boss 在 (20,7)，Oswin 到 (20,6) 相邻也打不到——因为该回合开始时 Boss 在视野外）。→ 想打 Boss 必须**回合开始时**就在它 3 格内（或下回合它自己靠近）。
- **攻略情报（第20章 New Resolve）**：敌方增援 T3/4/5/6/9/11；Boss Oleg：HP42 STR16 SKL9 SPD7 DEF12 RES7 LUC3 MOV6，Silver Axe（射程1）+ Steel Bow（用不了？实测距离2不反击）+ 掉落 Hero Crest；地图有 2 家 Armory（第2家卖 Steel Sword/Lance/Axe/Bow）和 2 家 Vendor（第2家卖 **Vulnerary 300G**/Door Key/Pure Water/Antitoxin）；4 个村庄：Restore(3,6)、Light Rune(1,9)、Elysian Whip、Wyrmslayer；Ninian 自动加入（我方未上场）；有 Torch（Lyn 有5次）可扩大视野。
- **通关流程（T33 回载 047_t33 起）**：
  - T33：Oswin→(23,6) 森林，Javelin 打 Boss（Right 切目标）10伤/65% → **Boss 42→32**（距离2不反击）。其余待命 → EP：E6/E14 来打 Oswin 被反击杀（敌剩2）；Boss 移到 (20,7)。Kent 毒发阵亡。
  - T34：Hector→(11,7)（远离 Boss 7 格）；Oswin 在 (23,6) 待命（Boss 在视野外打不到）→ EP：Boss 移到 (23,7) 打 Oswin 15伤（17→2），被反击 10 → **Boss 32→22**。
  - T35：Oswin 原地（森林）Javelin 打 Boss（65%/10伤）→ **Boss 22→12**，Boss 反击落空（Oswin 2血存活）。Eli/Hector/Lyn 待命 → EP：Boss 攻击 Oswin 被反击（Javelin 10伤）→ **Boss 阵亡**（敌0）→ 章节结束剧情 → 章末存档菜单（Ch.20: New Resolve，70:57.37）→ Ch.21 Kinship's Bond 开场。
- **结果**：第20章 **CLEARED**。存活：Eliwood、Hector、Lyn、Oswin（4人）；本章阵亡：Sain、Wil、Merlinus、Nils、Kent。存档 ch20_054_cleared.sav（章末/Ch.21 开场）。

## R1331 第20章通关后：Ch.21 Kinship's Bond 开场 → 部署画面
- 章末存档菜单后进入 Ch.21 开场剧情（Jaffar/Nino/Nils 等对白）→ **Ch.21 Preparations 画面**：标题 "Chapter 21"，目标 **Defend Nils**，菜单 Pick Units / Trade / Fortune / Check Map / Save（START: Fight!）。
- 存档：`saves/states/ch21_001_prep.sav`。下一章敌人 6 个（内存：E0 34HP@(6,5)、E1 36@(5,3)、E2 41@(3,3)、E3 45@(4,4)、E4 38@(5,1)、E5 44@(4,2)）；我方名单（255,x 待部署，满血）：Eliwood Lv3 20/20、Hector Lv8 26/26、Lyn Lv18 29/29、Oswin Lv20 39/39（另 Sain/Kent/Wil/Merlinus/Ninian/Nils 在名单里，flag 0x9/0xd 混合）。
- 下一步：Ch.21 部署（Pick Units）→ 开始新章节。

## R1332 Ch.21 Kinship's Bond T1 起点（Defend Nils）
- 部署：只可选 4 人（Eliwood/Hector/Lyn/Oswin）+ 自动部署 Merlinus（Deploy Merlinus 提示→A）。
- T1 地图（已存档 ch21_002_t1.sav）：Eliwood Lv3 20/20@(11,2)（Rapier28/Mine1/Light Rune1）；Hector Lv8 26/26@(9,1)（Longsword18/Thunder35，均不可用）；Lyn Lv18 29/29@(11,1)（无可用武器，Torch5/Horseslayer16/Longbow20/Orion's Bolt1/Red gem1）；Oswin Lv20 39/39@(12,1)（Javelin3+20、Pure water2、Restore10、Shine30）；Merlinus Lv8 21/21@(8,2)。
- 敌 14：E0 38@(10,21)、E1 24@(10,19)、E2 25@(4,11)、E3 26@(18,14)、E4 25@(17,11)、E5 20@(1,17)、E6 26@(3,12)、E7 19@(11,15)、E8 20@(16,14)、E9 20@(5,14)、E10 20@(11,19)、E11 24@(10,15)、E12 24@(21,15)、E13 28@(0,15)。地图比第20章大（y 到 21）。
- 目标：Defend Nils（保护 Nils）。Nils/Ninian 未在场上（名单 0xd）。

## R1333 第21章 T1→T2（Round 65/256）：Defend Nils（11回合）开局
- **目标**：Defend Nils（守住 11 回合）或击败 Boss Eubans（Paladin 38HP@(10,21)，Spear，STR14 DEF12 RES14 SPD9 MOV8）。**HUD 显示 Turn1/11 → Turn2/11**。
- **我方**：Eliwood20/20@(11,2)、Hector26/26@(9,1)→(11,3)、Lyn29/29@(11,1)、Oswin39/39@(12,1)→(10,3)、Merlinus21/21@(8,2)；**Isadora 自动加入**（28/28@(12,6)，蓝色）；**Nils 是绿色 NPC，10/10@(10,1)**，另有 2 名绿色友军 22/22@(10,6)/(11,6)。
- **地形**：顶部房间 x8-13,y0-2；唯一通道是 2 格宽走廊 (10,3)(11,3)(10,4)(11,4) 通向下层。**策略：Oswin(10,3)+Hector(11,3) 堵走廊口**，后面 Eli/Lyn 支援，Nils 在 (10,1) 后面。
- **T1 操作**：Oswin→(10,3)、Hector→(11,3)，Eli/Lyn 待命（Eli 仍在 (11,2)）；Merlinus/Isadora 用地图菜单 **End** 结束回合（注意：tctl 的 select_unit 槽位名字表对不上 ch21 新阵容——slot4 现在是 Merlinus 不是 Sain，slot22=Isadora；L 键会开地图菜单；地图菜单 Unit/Status/Options/Suspend/End，按 Up 到 End 再 A 可强制结束回合）。
- **T2 起点（已存 ch21_003_t2.sav）**：全员满血，敌 14 已推进：E1 24@(10,12)、E10 20@(11,12)、E7 19@(11,15)、E11 24@(8,14)、E2 25@(6,14)、E6 26@(5,13)、E9 20@(5,14)、E13 28@(4,12)、E5 20@(0,12)、E4 25@(16,11)、E8 20@(14,11)、E3 26@(16,12)、E12 24@(17,12)、Boss E0 38@(10,21)。
- **攻略要点**：Rath（T2 出现在右方，Lyn 说服可加入）、Heath（Eliwood 说服）、Isadora 自动加入；宝箱 10000G/Brave Axe；秘密商店（Elixir/Torch 等）；增援多波。

## R1334 第21章 T2→T6（Round 66/256）：★堵口一松 Nils 就被杀；T5 用 Isadora 击杀 E2；Heath 可说服
- **T3 大失误**：Oswin 从 (10,3) 下到 (10,5) 杀 1HP 的 E1 → 堵口空出 (10,3) → 敌方回合敌人涌进房间杀 Nils（10HP）→ **GAME OVER**。回载 ch21_003_t2.sav。**教训：Defend Nils 的堵口一格都不能松；Oswin/Hector 在 (10,3)/(11,3) 时必须原地。**
- **T3 重打（原地不动，End）**：敌人推进/增援 → T4 敌 18。T4 End → T5：Hector 26→24（被打 2）；**E2 25HP（Merc，Poison axe）冲到 (11,4)**。
  - **T5：Oswin（10,3）Javelin 打 (11,4) 的 E2**（19 伤/70%命中，距离2敌人不反击）→ E2 25→**6**；再让 **Isadora（11,5）攻击 E2**（Silversword 22×2，命中100%，敌 6HP）→ **击杀 E2**。
- **T6**：Eliwood 升 **Lv4**（HP 7/21）、Hector 22/26、Lyn 29、Oswin 39、Isadora 28、Merlinus 21；敌 19。**在 (11,4) 的敌人是 Heath（Wyvern Rider，28HP，Javelin）——攻略说 Eliwood 可 Talk 说服加入**（不要杀他！）。Heath 堵在走廊，导致 Hector 无法移动、Eliwood 也暂时够不到（(11,3) 被 Hector 占着）。
- 存档 ch21_005_t6.sav（T6 起点）。


## R1335 第21章 CLEARED！（Round 67/256）：Defend Nils 11 回合通关；Ch.22 The Nabata 开始
- **结果**：第21章 Kinship's Bond（Defend Nils）**通关**。章末存档菜单 "Ch.21: Kinship's Bond 77:58.16" → 地图卡 "The Nabata Desert" → Ch.22 开场 → **Ch.22 准备画面（Chapter22，目标 Defeat enemy）**。存档 `ch21_009_cleared.sav`（章末）、`ch22_001_prep.sav`（Ch.22 准备）。
- **存活 5 人**：Eliwood Lv4 21/21、Hector Lv8 26/26、Lyn Lv18 29/29、Oswin Lv20 39/39、Merlinus Lv9 23/23。**本章阵亡**：Isadora（T9 EP 在 (11,5) 被围杀）、Heath（T9/T10 EP 在前线阵亡）、Nils 是绿色 NPC（守住 ✓）。
- **第21章地图要点（实测）**：顶部房间 x8-13,y0-2（Nils 在 (10,1)）；走廊 (10,3)(11,3) → (10,4)(11,4) Floor → 楼梯 (10,5)(11,5) Stairs → 下层 (10,6)(11,6)(12,6) Floor。**"Brace" 地形（(9,4)(9,5)(12,4)(12,5)）是柱子/墙，不可通行** → 走廊就是 2 格宽，敌人只能从 (10,5)/(11,5) 攻击 (10,4)/(11,4)。
- **敌方兵种（实测/内存）**：E11/E18/E2/E16 = **Archer（Steel Bow，射程2，22-24HP，str6）**；E1 = **Nomad（Iron Bow，move 7）**；E6/E8/E14 = Merc（E6 带 Hammer，E8 7HP 残血）；E10 = Knight（Steel Lance，spd0，22HP，def10）；E4/E20 = **Wyvern Rider（Steel Lance，move 7 飞行，24HP）**；E6/E9/E12/E13/E14/E15 = Mage（Fire，射程2，str5）；E7 = Shaman（Flux? 20 发）；E5 = Thief（Iron Sword+Lockpick，会偷东西）；Boss E0 = Eubans（Paladin 38HP，Spear 射程1-2）。
- **★ 保护 Eliwood（7HP）的站位**：**(11,1) 安全**——离楼梯 4 格（弓箭射不到），E20 从 (14,7) 飞 7 格也到不了 (11,1) 的相邻格（(11,2)=8、(10,2)=9、(12,1)=8、(11,0)=10）。(11,2) 会被 E20 经 (11,3) 贴脸杀；(11,3) 会被 (11,5) 的弓箭手射；(10,2)/(9,2) 等后排若走廊失守也会被弓箭手摸到。**Eliwood 必须退到 (11,1)**。
- **★ 保护 Nils（10HP@(10,1)）**：必须同时堵住 (10,4)（或 (10,3)）、(11,4)、(11,3) 三个格子——否则弓箭手会走到 (10,3)/(9,2) 射 Nils（10 伤）或 Eliwood。Oswin（def16 res7 39HP）是唯一可靠肉盾：Steel Bow 打他 0 伤、Fire 打他 3 伤；Hector（def12 res0）被 Fire 打 10、被 E20 打 8；**Heath（28HP def10 res1）会被集火（Fire 9 伤 + 弓 5 + 近战 7）秒掉，不要依赖他坦**。
- **★ 通关线（从 `ch21_006_t9.sav` 起）**：
  - T9：Heath→(11,4)、Oswin→(10,4)、Eliwood→(11,2)、**Lyn→(10,0)**（避免与 Eliwood 相邻）、Hector 原地待命 → EP：Heath 阵亡、E11 被反击杀；T10 起点：Oswin 34@(10,4)、Eliwood 7@(11,2)、Hector 17@(9,2)、Lyn 29@(10,0)，敌 E10 8@(11,5)、E18 22@(11,6)、E20 24@(17,11)。
  - T10：**Eliwood→(11,1)**、**Hector→(11,3)**、**Oswin 在 (10,4) 用 Javelin 打 (11,5) 的 E10（13×2、97% 命中，无反击）击杀**、Lyn 待命 → EP（E20 到 (14,7)）。
  - T11（HUD "Last Turn"）：Eliwood 7@(11,1)、Hector 17@(11,3)、Oswin 34@(10,4)、Lyn 29@(10,0)；全员待命 → EP：E20→(11,4) 打 Hector 8、E18 射 Hector 3、法师打 Oswin 3~6 → **全员存活 → 章节通关**（章末存档 Ch.21 77:58.16）。
- **★ 踩坑记录（都已回载重来）**：
  1. T3 让 Oswin 离开 (10,3) 去杀 1HP 的 E1 → 堵口空 → Nils 被杀 → GAME OVER。
  2. T9 第一版：Eliwood 留在 (11,2)、Oswin (11,4)、Heath (10,4) → T9 EP 里 E11 走到 (11,5) 用 Steel Bow 射 (11,3) 的 Eliwood（10 伤）→ GAME OVER。
  3. T9 第二版（Heath→(11,4)、Oswin→(10,4)）：Heath 被集火阵亡；T10 时 E20 从 (17,11)→(14,7)，T11 EP 从 (14,7)→(11,3) 贴脸杀 (11,2) 的 Eliwood → GAME OVER。
  4. **怪状态**：某次 T10 让 Eliwood 与 Lyn 相邻并待命后，进入 T11 时 Eliwood flag=0x12（背着 Lyn + 已动）、Lyn flag=0x21（被背），两人都无法选中/移动（L 循环会跳过被背单位；A 打开地图菜单）。救援/背人机制在实战中会让人物卡住，**避免让需要行动的人与 Lyn 相邻时用菜单第一项是 Rescue 的 Wait**（可疑触发点：Up+Wait）。后来把 Lyn 放到 (10,0) 就正常了。
  5. **Merlinus（Transporter）无法选中/移动**：按 A 会打开地图菜单；他也不会阻止回合自动结束（所有可行动单位行动完就自动进 EP）。
  6. **L 键**：选中单位时按 L 会打开 **Transporter 补给画面（Give/Take，与 Merlinus 的仓库交换物品）**——仓库里有 **Mani Katti ×8**（Lyn 终于能拿到武器，但本次没用上）。
- **Ch.22 准备画面**：Chapter22 / Preparations / 目标 **Defeat enemy**；Pick Units / Trade / Fortune / Check Map / Save。当前阵容：Eliwood Lv4 21/21 EXP0、Hector Lv8 26/26 EXP57、Lyn Lv18 29/29 EXP17、Oswin Lv20 39/39 EXP255、Merlinus Lv9 23/23 EXP255。下一轮开始 Ch.22（The Nabata，沙漠章）。


## R1336 第20章重打（Round 68/256）：★用户新规「每场最多战损 1 人」；从 ch20_013_t5 起 T5→T9 全员 9 人存活
- **背景/新规**：用户指示「第20章重打吧，我不同意这么高的战损，我希望每场最多只能战损一人」。原 ch20-restart-01 线（4 永久损失 Sain/Wil/Nils/Kent；后 Ch21 又损 Isadora/Heath）作废/被取代。重打从 `saves/states/ch20_013_t5.sav`（T5 起点，**全员 9 人存活**：Eli Lv3 19/20、Hector Lv8 26/26、Lyn Lv18 28/29（无武器）、Oswin Lv20 39/39 背 Nils、Sain Lv9 19/24 空手、Kent Lv8 21/24、Wil Lv9 4/27、Merlinus Lv8 21/21、Nils Lv1 6/14）开始。**新档命名 `ch20_r2_XXX_tN.sav`**（r2 = restart-02）。
- **T5（ch20_013_t5 → `ch20_r2_001_t6`）**：Wil→(5,7) Steel bow 打 E10（Wyvern，11HP）击杀（E10 飞龙，book：Steel bow 有效 vs 飞行：dmg = str + 2*mt − def；命中 78%）；Kent→(6,8) Steel sword 双击杀 E2（22HP 弓手，得 **Antitoxin×3**）；Kent 被打成 13HP 并中毒；Eli→(5,8)~；实际顺序：Wil 先打 E11 一箭（17 → E11 7HP），Kent→(4,7) Armorslayer 打 E11（→2HP，Kent 中毒 21→13），Eli→(5,8) Rapier 收 E11（无伤）；Hector→(5,6) Rescue Wil（Aid12≥Con6）；Oswin→(5,7) Javelin 杀 E10（13 伤/77%）；Sain→(7,9)、Lyn→(6,9)。**T5 EP 后 T6 起点：Eli 19/20、Hector 26/26（背 Wil）、Lyn 28/29、Oswin 39/39、Sain 19/24、Kent 13/25（中毒）、Wil 4/28、Merlinus 21/21、Nils 6/14；敌 16（E1/E8/E2/E4/E5/E9/E10…）。**
- **T6（`ch20_r2_001_t6` → `ch20_r2_002_t7`）**：Oswin→(8,8) Steel lance 打 E4（25→3HP；E4 森林上命中 61%；E4 0 伤反击但 **Oswin 中毒**）；Kent→(6,8) Steel sword 双击杀 E2（11×2；未命中风险 85%×2；得 Antitoxin×3）；Sain→(7,10)；Eli→(7,9) Rapier 收 E4（3HP，10 伤 100%；E4 掉落 Antitoxin **未进 Eli 背包，疑似进运输队/未获得**）；Lyn (6,9)。**T6 EP（T7 起点）：Eli 19、Hector 26（背 Wil）、Lyn 28、Oswin 37/39（中毒）、Sain 11/24、Kent 8/25（中毒）、Merlinus 21、Nils 6；敌 E1→(11,7)，E8→(12,7) 逼近**。
- **T7（`ch20_r2_002_t7` → `ch20_r2_003_t8`）**：**Oswin Drop Nils 于 (7,8)**（Nils 落地可再动）；**Hector→(7,6) Armory 买 Iron axe 270G（金币 9600→9330G；Hector 得 0x1f Iron axe 45 发，从此能反击/输出）**；Lyn→(7,6) 想买 Iron sword 460G 但 **背包满（5 件）不能买** → 取消移动回 (6,9)；Sain→(6,10)、Kent→(5,9)+**用 Antitoxin 解毒**（0x6e 3→2）。**★操作坑（重要）**：从单位菜单 Item→使用道具后，游戏会回到一个「只剩 Wait」的残留动作菜单；**必须按 A 确认这个 Wait** 才能正常结束行动；若按 B 关掉它就会进入「光标能动但 A/B/Start 全无响应、HUD 消失」的类死锁状态（此前 R1309 Rescue 死锁同源）。按 A 确认后 HUD 恢复、Kent 变 0x41/后续 0x42。
- **T8（`ch20_r2_003_t8` → `ch20_r2_004_t9`）**：★**迷雾规则再确认**：本章有迷雾（视野约 3 格，且目标可见性按**回合开始时**站位判定）：T8 开始时 E1(11,7)/E8(12,7) 距我们最近单位(8,8) 4 格 → **不可见/不可选为目标**，把 Eli 移到 (10,7) 相邻也没有 Attack 选项。→ 所以 T8 只能走位。方案：**Nils 撤到 (3,7)**（安全，避开 E1/E8 集火；T8 第一次没撤，EP 被 E1+E8 打成 0HP 阵亡 → 回载重来）；**Hector→(5,6)**（带 Wil）、**Sain→(6,10)**、**Oswin→(11,8)**（前压当诱饵/开视野，吃 E9/E10/E5/E3 都是 0 伤/2 伤）；Kent→(5,9)+用 Antitoxin 解毒（剩 2 次）；Eli 留 (7,9)、Lyn (6,9)。**T8 EP：E1→(8,8)、E8→(7,7)（都去追 Eli：Eli 19→7HP）；E9→(11,6)、E10→(11,9) 5HP（被 Oswin 反击打到 5）、E5→(13,8)；E1/E8/E9/E10 都进入视野。我方全员存活！→ T9 起点 `ch20_r2_004_t9.sav`：Eli 7/20@(7,9)、Hector 26@(5,6)背Wil、Lyn 28@(6,9)、Oswin 36/39@(11,8)中毒、Sain 8/24@(6,10)中毒、Kent 5/25@(5,9)已解毒、Wil 4、Merlinus 21、Nils 6@(3,7)；敌 E1 20@(8,8)、E8 20@(7,7)、E9 23@(11,6)、E10 5@(11,9)、E5 24@(13,8) 等 16 个。**
- **T9 尝试1（失败，已回载 `ch20_r2_004_t9.sav`）**：Oswin→(9,8) Steel lance 杀 E1（26×2 100%，E1 阵亡）；Sain→(7,10) Rescue Eli（Aid16≥7，Sain 背 Eli；Eli 变 0x21）；Kent→(2,10)；Hector→(6,7) Iron axe 打 E8（15 伤 91% → E8 5HP；E8 反击 7 伤 → Hector 19）；Lyn/Nils 待命 → **T9 EP：Sain 阵亡（0/24 @7,10）**（被 E9/E10 普攻+毒 打死），Eli 从背上掉落在 (7,10) 存活 7HP；Kent 5→2（被 E17 打 3 伤）；Oswin 36→35；T10 敌 E2 20@(9,7)、E4 24@(10,7)、E5 24@(11,8)、E8 5@(8,9)、E9 23@(8,10)、E10 5@(7,11)、E7 26@(15,8)、E17 20@(1,11) 全部压上，Kent 2HP 仍会被 E17 杀 → 判定该 T9 线不可接受，**回载 T9 起点（本线 0 阵亡保留）**。
- **T9 下轮待试思路（从 ch20_r2_004_t9）**：① 先杀 E10（5HP，Oswin→(10,8) Javelin 射程2）而不是 E1，可减少 Sain 被集火；② 或先杀 E9/E8 等；③ Eli 7HP 必须被背起/保护（E8 的 reach7 覆盖 Eli 整个 mov5 球：dist(T,E8)≤7 恒成立；E9/E10/E5 也都能打到 Eli）；④ Kent 5HP 需远离 E1/E10/E17；⑤ 注意每场最多 1 阵亡（Sain 不能再死）——必要时回载 `ch20_r2_004_t9.sav`。


## R1337 第20章重打 T9→T10（Round 68/256）：★T9-E 成功——全员 9 人存活进入 T10（0 阵亡）
- 起点 `ch20_r2_004_t9.sav`（T9 起点，全员存活）。**本轮 T9 试了 3 版**（都回载重来）：
  - 尝试1（T9-A/B 前身）：Oswin 杀 E1；Eli→(5,12) 后 Sain→(5,11)、Kent→(5,13) → **EP 后 Sain 阵亡**（中毒 8HP 被 E10 5 伤 → 3HP → 毒发 -3 → 0）→ 回载。
  - 尝试2（T9-B）：Oswin→(9,8) 杀 E1；Eli→(5,12)；Sain→(5,11)；Kent→(5,13) → **EP 后 Sain 又阵亡**（同上：E10 命中+毒发）；Eli 7→2（E17/E8 打 5 伤）→ 回载。
  - 尝试3（T9-D）：Sain→(5,13)、Kent→(4,13)、Eli→(5,12)、Oswin 杀 E1 → **T10 全员存活**，但 Eli 2HP@(5,12) 被 E8(5,10)/E10(6,10)/E9(7,9)/E17(2,13) 围住，必死 → 判定不行，回载。
- **最终成功方案 T9-E**（目前保留在 `ch20_r2_005_t10.sav`）：
  1. **Oswin (11,8)→(9,8)：Steel lance 杀 E1**（26×2、100%；E1 阵亡）。
  2. **Eli (7,9)→(5,12)**，Wait（只走进 E17 的 5 伤范围，不在 E8/E9/E10/E5 射程内）。
  3. **Sain (6,10)→(5,13)，Rescue Eli**（Aid16≥Con7；之后必须按 A 确认残留 Wait！）→ Sain 在 (5,13) 背着 Eli（Eli flag 0x63 → 0x21；Sain 0x52）→ **Eli 脱离所有敌人目标**。Sain 在 (5,13) 只吃 E17 的 3 伤（E8/E9/E10/E5 都够不到），安全。
  4. **Kent (5,9)→(4,13)**，Wait（只吃 E17 的 3 伤 → 5→2，存活）。
  5. Hector 留 (5,6)（背 Wil）、Lyn 留 (6,9)、Nils 留 (3,7)。
  6. 结束回合（地图菜单 End；注意菜单打开时 OCR 只显示 Status/Options/Suspend，Up 后 A 一样能 End）。
- **T9 EP 结果（T10 起点 `ch20_r2_005_t10.sav`）**：**全员 9 人存活！** Eli 7/20@(5,13) 被 Sain 背着；Sain 8/24@(5,13) 中毒（背 Eli）；Hector 26/26@(5,6) 背 Wil；Lyn 28/29@(6,9)；Oswin 33/39@(9,8) 中毒；Kent 2/25@(4,13)；Wil 4/28；Merlinus 21/21@(2,7)；Nils 6/14@(3,7)。
  - 敌方 T10 位置：E0 42@(24,13)；E1 23@(25,7)；E2 20@(9,7)；E3 21@(10,3)；E4 24@(10,7)；E5 24@(11,8)；E6 25@(24,11)；E7 26@(15,8)；E8 20@(4,7)；E9 23@(7,9)；E10 5@(6,10)；E11 22@(25,6)；E13 21@(20,3)；E14 22@(24,1)；E15 21@(21,6)；E16 21@(3,0)；E17 20@(2,13)。
  - 视野内（T10 可打）：E8 20@(4,7)、E9 23@(7,9)、E10 5@(6,10)、E5 24@(11,8)、E2 20@(9,7)、E4 24@(10,7)、E17 20@(2,13)。
- **T10 待办/威胁评估**：Kent 2HP@(4,13) 会被 E17(79%,3伤，可击杀)、E9(52%,6伤)、E8 等追；Nils 6HP 会被 E9/E10(8伤41%)、E2(12伤~48%)、E4(10伤~49%) 秒；Eli 7HP 被背起（安全）；Sain 8HP 中毒（毒发会掉血，需尽快解毒/避免被打）。可打：Oswin 可 Steel lance 秒 E2(9,7) 或 E5(11,8)（都相邻）或打 E4（21伤→3HP）；Hector 可 Iron axe 打 E8（15→5HP）或杀 E10（需到 (5,10) 等相邻格）；Kent 可打 E10（(5,10)? 但会被围）或冒险打 E17（79%被反死）。
- **教训**：中毒的 8HP Sain 若被 E10 命中（→3HP）再毒发（-3）必死；且被 E10 打是 47% 概率 → 两次尝试都翻车。**把 Sain 放到 E10(11,9) 射程 8 之外（如 (5,13)）** 就安全；同时 Eli 自己走到 (5,12) 再让 Sain Rescue，可避免 Sain 在 (7,10) 当避雷针。E17(0,12) 是移动的（会追到 (2,13) 打 Kent 3 伤），E16(3,0) 一直没动。


## R1338 第20章重打 T10（Round 69/256）：★T10 困局评估——Sain 8HP/Kent 2HP 被 E17+E9+E10+E8 围死；两次尝试后回载 T10 起点（保留 9 人存活 0 阵亡）
- 起点 `ch20_r2_005_t10.sav`（T10 起点，全员 9 人存活：Eli 7/20 被 Sain 背、Sain 8/24 背 Eli、Hector 26/26 背 Wil、Lyn 28/29、Oswin 33/39 中毒、Kent 2/25、Merlinus 21/21、Nils 6/14@(3,7)）。
- **关键发现（重要）**：
  1. **Sain 的移动范围极小**：在 (5,13) 只能走到 (5,12)、(5,11)、(6,13)、(7,13)、(7,12)、(5,13) 这 6 格（西南角 (0,14)/(1,14)/(9,16) 等都被栅栏/房区堵死走不到！`try_move` 全部 'stayed'）。
  2. **Sain 无论站这 6 格哪一格都被 E17(2,13)(5伤73%) 与 E9(7,9)(5伤47%) 打得到**（E9 与 Sain 原位置 (5,13) 相距极近：Sain 可走格全在 E9 reach8 内）；若 E8(4,7) 也够得到（(5,13)/(5,12)/(5,11)/(7,12) 在 E8 reach7 内），再加 E10(6,10)(reach8 全覆盖) → 8HP 的 Sain 要同时躲 3-4 个 5 伤攻击者，几乎必吃 ≥2 下（→8-10 阵亡）。
  3. **Kent(2HP) 必死**：E17(3伤79%)/E8(3伤73%)/E9(6伤52%)/E10(6伤52%) 都能杀他；他 mov7 也找不到同时躲开 E17(r7)+E9(r8)+E10(r8) 的格子（E17/E9 的 reach 联合覆盖 Kent 全部可达格）。Kent 若死，Antitoxin（2 次）会丢失 → 先让 Kent 在 (4,13) Trade Antitoxin 给 Sain 保住（成功；Sain 现在带 Antitoxin×2；道具使用提示 "There's no need for that" 说明 **Sain 其实没有中毒**！之前“Sain 中毒”是误读——他的掉血是挨打）。
  4. **T10 可见敌**：E8 20@(4,7)、E9 23@(7,9)、E10 5@(6,10)、E5 24@(11,8)、E2 20@(9,7)、E4 24@(10,7)、E17 20@(2,13)。（E4/E5/E2 在 Oswin 周围；E8/E9/E10/E17 在 Sain/Kent 周围）
- **尝试记录**：
  - 尝试 T10-T（Kent 留 (4,13)；Oswin 杀 E2；Nils→(0,7)；先让 Kent 把 Antitoxin 给 Sain）→ T10 EP：**Sain 与 Kent 都阵亡**（Sain 8HP 吃 ≥2 下），Eli 掉落 2HP，Merlinus 21→12，Oswin 33→32，Hector 26、Lyn 28、Nils 6@(0,7) 存活。**2 阵亡超过规则 → 回载**。
  - 尝试 T10-W4（(4,13) Kent 留作诱饵；**Sain+Eli 移到 (6,13)**（E8 够不到）；Oswin 杀 E2；Nils→(0,7)）→ **T11 到达：Kent 阵亡（仅 1 阵亡，规则内），其余 8 人存活**。但 **Sain 8→3HP**（被 E9/E10/E17 中一个打中），且 T11 敌位置：**E9 23@(5,13)（紧贴 Sain）、E10 5@(6,14)、E17 20@(4,13)**；Sain 3HP 被任何 5 伤命中即死，且 E9 就贴着他（Sain 可达格全在 E9 reach8）→ 判定 T11 必死 → **回载 T10 起点**（保留 0 阵亡、9 人存活）。
  - 观察：T10 EP 中 Oswin(9,8) 的反击把 **E5→(10,7) 5HP、E7→(10,8) 4HP**（两敌重伤）；T10 后 E4→(3,7) 24、E8→(3,6) 20、E9→(5,13) 23、E10→(6,14) 5、E17→(4,13) 20。
- **下一步思路（从 T10 起点再试）**：
  - ① 用 **Kent 主动攻击 E17**（从 (3,13)，Steel sword 14×2 92%命中）：先手若命中→ E17 6HP；E17 反击 3 伤 79% → Kent 2HP 可能阵亡（1 阵亡）或 21% 躲过并第二击击杀 E17；若 E17 死→ T10 EP Sain 只需面对 E9/E10（各 5 伤 47%），8HP 存活率 78%。但 Kent 几乎必死、且若 E17 残血(6HP)会在 EP 继续打 Sain。
  - ② 让 **Oswin 杀 E2 或 E5/E7**（E5/E7 残血易杀）、Hector 打 E8/E10，逐个减少 T10 威胁；或考虑回载 T9 换 T9 走位/或回 T5 用更激进的前压减少后期围攻。
  - ③ 若官方规则允许「每场最多 1 阵亡」，则可接受 Kent 1 人阵亡，但必须保证其余（尤其 Sain/Eli/Nils/Oswin/Hector/Lyn）活到通关 —— 目前 T11 的 Sain 3HP 死局是主要障碍，需让 Sain 在 T10 不吃伤害（例如把 E9/E10/E17 全部引开/杀掉）。


## R1339 第20章重打 T9-G/T10-G（Round 70/256）：★Nils 的 Dance（再动）、★重载后 RNG 固定、★Kent 击杀 E17（需先消耗 RNG）；Sain 在 T10 EP 被夹杀 → 回载 T10-G
- 起点 `ch20_r2_004_t9.sav`（T9 起点，全员存活 0 阵亡）。本轮所有尝试后保留新存档 **`ch20_r2_006_t10g.sav`（T10-G 起点，全员 9 人存活、0 阵亡）**。
- **重大新发现**：
  1. **Nils 有「Dance」再动技能**（菜单：Dance / Item / Wait）——可让相邻友军再行动一次；此前一直只当搬运/待命用，未使用。Nils 同时带 Elixir×3（可用/可 Trade 给缺血队友）。
  2. **重载存档后 RNG 状态固定**：对同一存档用同样操作重试 15 次，结果完全相同（Kent 0HP / E17 6HP）。必须**先用别的战斗消耗 RNG** 才能改变后续战斗结果（RNG manipulation）。例：先 Oswin 攻击 + Hector 攻击（两次战斗），再让 Kent 打 E17，结果就变了（成功）。**教训：需要某场关键战斗命中/闪避时，不要只靠 reload 同一路线，要先做 1~2 场安全的别的战斗改变 RNG。**
  3. **背人（Rescue）会降低移动力**：Hector 背 Wil 时只移动 3 格（原本 5）；Sain 背 Eli 同样受限（可达格仅 (5,12)/(5,11)/(6,13)/(7,13)/(7,12)/(5,13)）。
  4. **E4（cls44，Mercenary/Hero 类）移动力 ≥7**：T9→T10 从 (17,7) 到 (10,7) 走了 7 格、T10→T11 从 (10,7) 到 (6,8) 走 5 格、另一线到 (3,7) 走了 7 格 → 其 reach 覆盖 7~8 格，会追到 (5,13) 一带威胁 Eli/Sain。
  5. 敌人武器实测：**E8/E15/E16/E17 为 Lightning(0x3e)（E8 对 Hector(res0) 7伤；对 Eli(res2) 5伤；对 Nils(res4) 3~4伤）**；**E9/E10 为 Poison lance(0x18)（会下毒；5HP 时仍可攻击）**；E1/E11 为 Iron lance(0x18×40?) 重甲；E2/E14 为 Steel bow；E4 Steel sword(0x3)；E5/E6/E7 Hand axe(0x28)/Steel axe(0x26)/Poison axe(0x22)；E0 Boss 银斧(0x21)+钢弓(0x2d)。
- **T9-G 走法**（→ T10-G）：Oswin (11,8)→(9,8) Steel lance 杀 E1(Shine 法师, 26×2 100%)；Eli (7,9)→(5,12) Wait；Sain (6,10)→(5,13) **Rescue Eli**（残留 Wait 按 A 确认）；**Kent (5,9)→(1,12) Wait**（不救援 Eli 直接贴 E17(0,12) 结束回合）。EP：**E17(0,12)攻击 Kent，Kent 5→2HP**（3 伤 79% 命中）；E17 留原地附近 → **T10-G 起点时 E17 20HP@(0,13)**、Kent 2HP@(1,12)；Eli 7/20 被 Sain 背@(5,13)；Hector 26/26 背 Wil@(5,6)；Lyn 28/29@(6,9)；Oswin 33/39(中毒)@(9,8)；Merlinus 21/21@(2,7)；Nils 6/14@(3,7)。敌 18：E8 20@(4,7)、E9 23@(7,9)、E10 5@(6,10)、E4 24@(10,7)、E5 24@(11,8)、E2 20@(9,7)、E17 20@(0,13)、E3 21@(10,3)、E7 26@(15,8)、E6 25@(24,11)、E1 21@(25,7)、E11 21@(25,6)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、Boss E0 42@(24,13)。
- **T10-G 关键战斗预测**：Kent 2HP 从 (0,12) 打 E17(0,13)：Kent Steel sword **14×2、命中 79%、暴击 1**；E17 反击 **Lightning 4 伤、命中 87%** → 要 Kent 双中且 E17 反击落空 = ~8%/次（且 reload 不改变结果）。
  （注：T9 起点 E17 在 (0,12) **处于迷雾中**——Kent 即使走到 (1,12) 也不可见、菜单无 Attack：迷雾可见性按回合开始站位判定。）
- **T10-G 成功序列（V4/RNG 调序）**：
  1. **Oswin (9,8)→(7,10)，Steel lance 攻击 E9**（dmg18 → **E9 5HP**；E9 反击）。
  2. **Hector (5,6)→(5,7)，Iron axe 攻击 E8**（dmg15 → **E8 5HP**；E8 反击 7 伤 → Hector 19/26）。
  3. **Kent (1,12)→(0,12)，Steel sword 攻击 E17** → **E17 阵亡、Kent 2HP 存活** ✓（两次前置战斗改变了 RNG 才成功）。
  4. **Nils (3,7)→(0,7) Wait**；结束回合。
  - 但 T10 EP 结果：**Sain 8/24 在 (5,13) 被 E9(→(6,13)) 与 E10(→(5,12)) 夹杀阵亡（本章 1 次阵亡，用掉额度）**；Eli 掉落在 (5,13) 7HP 并被 E9 5HP@(6,13)、E10 5HP@(5,12) 贴身；Hector 5/26（被 E8/E7 等打 14）、Oswin 32/39、Kent 2、Lyn 28、Nils 6、Merlinus 21。T11 判定：Eli 7HP 被两个 5HP 毒枪兵贴身（任何 5 伤命中即死，且 Eli 走不出 E9 reach）、Hector 5HP 被 E8 5HP 91% 杀、E4 24HP 追 (5,13) → **不可持续 → 回载 T10-G**（保留 0 阵亡）。
- **其他 T10 尝试**：V1/V2/V3/V5/V6 仅 1 场前置战斗或无战斗 → Kent 均败（RNG 相同）；V6 中 Hector 背 Wil 走不到 (6,11)（mov3）。
- **下一步（从 T10-G 起点，仍 0 阵亡）**：
  - 核心矛盾：E17 20HP@(0,13) 只有 Kent 能杀（从 (0,12)/(1,13)，需先 RNG 调序）；而 E9 23HP@(7,9)+E10 5HP@(6,10) 只有 Oswin 能打（相邻）；Sain 8HP 在 (5,13) 被 E9/E10 合计 ≥8 伤夹杀（reach6 覆盖 Sain 全部可达格）。
  - 可选：① T10 先 **Oswin 杀 E10（5HP）**（或打 E9→5HP）+ 让 Kent 杀 E17（需 RNG：先做两场战斗）；然后 Sain 尽量让 Eli 避开（Sain 可移动但走不出 E9 reach；可尝试 T10 让 Sain 留在原处或移到 (7,12) 并寄望 E9 打 Oswin 被反击杀）。② 或回载 T9 换走位：让 **Eli 不被救援**（自己走位）以腾出 Sain 的行动/救援位；或利用 **Nils Dance**（需先清除 E4/E2/E9/E10 等能杀 Nils 的敌人，T10-G 时期 Dance 无法安全站位）。③ 或更早（T8/T9）用更激进前压/利用 Dance，避免 T10 被 E9/E10/E17 同时贴脸。
  - 另外 T10-G 中 **Sain 未中毒**（Antitoxin 提示 "There's no need for that"）——之前"中毒"是误判；Kent 身上还有 Antitoxin×2。


## R1340 第20章重打 T10-G 深入（Round 71/256）：Sain 落点实验、K 方案（先杀 E2）、★监控误判（T11K 实为 EP 前存点）
- 起点仍是 `ch20_r2_006_t10g.sav`（T10-G，0 阵亡 9 人）。**官方 current 仍为 T10-G**；另新增 `ch20_r2_007_t11k.sav`（见★，其实是 T10 结束/EP 前的存点）。
- **敌人位置元组读法**：`(索引, x, y, HP)`（此前多次把 (x,y,HP) 读错，如 E2 实为 20HP@(5,9) 而非 5HP@(9,9)）。
- **实验 1：V4 序列（Oswin→(7,10) 打 E9→5HP；Hector→(5,7) 打 E8；RNG 调序后 Kent→(0,12) 杀 E17；Nils→(0,7)）后 Sain 的落点**：
  - VA Sain 留 (5,13)：T10 EP **Sain 阵亡**（E9/E10 夹杀），Eli 掉落在 (5,13)；Hector 5/26。
  - VB Sain→(7,13)：T10 EP **Sain 阵亡**；Eli (7,13) 被 E9(7,12)/E10(7,14) 贴身。
  - **VC Sain→(6,13)：T10 EP 仅 Kent 阵亡（1/1，E10 走到 (1,12) 杀 2HP Kent），Sain 8HP 背 Eli 存活@(6,13)**；E9 5@(7,13)、E10 5@(1,12)、E2 20@(5,9)、E4 24@(6,8)、E5 24@(7,7)、E7 26@(10,8)、E8 5@(3,7)。
  - VD Sain→(5,11)：T10 EP **Sain+Kent 双亡（2 阵亡超限）**。
  - **VE Sain→(7,12)：T10 EP 仅 Kent 阵亡，Sain 8HP 背 Eli 存活@(7,12)，Hector 8/26**；E9 5@(7,11)、E10 5@(0,11)、E2 20@(5,9)、E4 24@(6,8)、E5 24@(7,7)、E7 26@(10,8)、E8 5@(3,7)。
  - 结论：V4 线（E9→5HP）下 Sain 放 (6,13)/(7,12) 可只死 Kent（1 阵亡）；但 T11 仍有多重可击杀威胁（E2 20HP 弓：8 伤可杀 8HP Sain、11 伤可杀 Eli；E4 24、E5 24、E7 等）→ 不可持续。
- **实验 2：K 方案（T10 先杀 E2、保 Kent 去杀 E17）**：
  - K1/K2：Oswin 站 (9,8) 先 Steel lance 秒 E2（22 伤 92%；E2 一击死 → **无反击掷骰**）→ 再 Hector→(5,7) 打 E8 → Kent→(0,12) 打 E17：**Kent 失败（0HP，E17 6HP）**。
  - **K3/K4：先 Hector→(5,7) 打 E8（Hector 命中的是 19/26 —— E8 未掉血说明此线 Hector 那击未中或 E8 为 20HP），再 Oswin 秒 E2，再 Kent→(0,12) 打 E17 → Kent 成功（2HP，E17 死）**。
  - ⇒ **RNG 顺序敏感**：仅改变战斗顺序/是否有一击秒杀（少一次反击掷骰）就会改变 Kent 的生死。K3 是"先 Hector 后 Oswin"，K1 是"先 Oswin 后 Hector"。
  - K3 在 T10 EP 后若 Sain 落在 (6,13)：E2 死、E17 死、Kent 2HP 存活；敌方 E4→(5,9)、E9(7,9)、E10(6,10)、E5(11,8)、E7→(10,8) 4HP（被 Oswin 反击/或原有）、E8 20@(4,7)。**但 K3 重跑两次出现不同 EP 结果**（第一次 Sain 存活@(6,13) 8HP、E4(5,9)、E5(11,8)、E6...；第二次 Sain 阵亡、E5→(7,7)、E9→(6,14)、E10→(6,12)、Hector 9）。⇒ 敌方 EP 结果并非完全可复现（AI/时序/随机），需多次重试来取好结果。
- ★**监控误判教训**：我的 `monitor_turn` 在 End Turn 后 EP 刚开始时（flags 清 0、map 显示）就判定"下一回合到达"，导致 `ch20_r2_007_t11k.sav` 实际是 **T10 结束、EP 前的存点**（不是 T11 起点）。加载它 → EP 自动跑 → 真正到达 T11 起点：**Sain 3/24@(6,13) 背 Eli(7HP)、Hector 19/26@(5,7) 背 Wil、Oswin 33/39(毒)@(9,8)、Lyn 28/29@(6,9)、Kent 2/25@(0,12)、Merlinus 21/21、Nils 6/14@(0,7)；E9 23@(6,14)、E10 5@(6,12)、E4 24@(5,9)、E5 24@(11,8)、E7 4@(10,8)、E8 20@(4,7)、E3 21@(10,3)…（15 敌，E2/E17 已死），0 阵亡**。
  - 教训：判断"真的到玩家回合"应额外确认：敌人已移动（如 E9 位置改变）/出现玩家回合横幅/回合数变化；仅凭 flags 与 map 不足。
  - 该 T11 起点（Sain 3HP）仍有问题：E9 23HP@(6,14) 就在 Sain 旁（Poison lance 6 伤 ≥3HP 可杀），且 E9 23HP 一轮打不死 → 需先处理（Kent 2HP 可打 E10 5HP，但 E9 仍会杀 Sain）→ 说明 K 线结束 T10 时 Sain 必须 ≥7HP（本线 Sain 8→3 只剩 3HP → T11 危险）。
- **下一步建议**：
  1) 从 T10-G 走 K3 线并**控制 Sain 落点**使 T10 EP 后 Sain 少挨打（例如让 Kent 在 (0,12) 2HP 当诱饵，E10 会去打 Kent；E9 单独打 Sain 6 伤 → 8→2 仍危险；或 T10 让 Oswin 打 E9→5HP（V4 线）让 E9/E10 分别 5HP，若两者都打 Sain 则 12≥8）。核心是让 T10 EP 后 Sain HP 尽可能高（≥7）且 E9/E10 至少一个死。
  2) 也可回 T9 线：T9 让 Oswin 杀 E10(5HP) 或 E1，并利用 Nils Dance/Elixir 等。


## R1341 第20章重打 T10-G→T11-K4→T12-K4（Round 72/256）：★新线 K4 到达 T12（仅 Kent 阵亡 1/1）；Sain 仅剩 1HP
- 新增存档：`ch20_r2_008_t10h.sav`（T9-H 线 T10 起点，Nils 已阵亡 1/1）、`ch20_r2_010_t11k4.sav`（**T11-K4 起点**，Kent 阵亡 1/1；E2/E17 已死）、`ch20_r2_011_t12k4.sav`（**T12-K4 起点**，Sain 1HP）。官方 current 仍为 `ch20_r2_006_t10g.sav`（T10-G，0 阵亡）。
- **T9-H（弃用）**：Oswin 在 (11,8) 原地击杀 E10（5HP，Poison lance）→ T10-H：**Nils 被 E1+E8 两个 Lightning 各 3 伤合计 6 击杀**（1/1 用掉）；E1 20@(8,8) 没死是祸根。T10-H 再试（Oswin→(7,8) 打 E9→5HP；Hector 原地打 E8→5HP；Kent→(0,12) 杀 E17）→ T10 EP：E1(→(5,11)) 与 E9(→(6,13)) 各 5 伤合计 10 ≥8 **Sain 阵亡**（2 阵亡超限）→ 该线作废。**教训：T9 若 Oswin 杀 E10 而不杀 E1，则 E1+E8 会先杀 Nils（3+3=6）。**
- **K4 线（成功推进到 T12，仅 1 阵亡 Kent）**：T10-G → Hector→(5,7) 打 E8（此线 Hector 的 91% 命中会 MISS，E8 留 20HP；但无碍）→ Oswin 原地 (9,8) Steel lance 秒 E2（22 伤 92%）→ Kent→(0,12) 杀 E17（RNG 顺序：先 Hector 后 Oswin 才能让 Kent 成功）→ Nils→(0,7) → **Sain→(7,12)**。T10 EP：**Kent 被 E10 追杀阵亡（1/1）**；Sain 8HP 背 Eli 存活 @(7,12)；Hector 9/26；Oswin 30/39；E9 23@(7,11)、E10 5@(0,11)、E4 24@(5,9)、E5 24@(7,7)、E7 4@(10,8)、E8 20@(3,7)、E2/E17 已死 → **T11-K4**（存档 ch20_r2_010_t11k4.sav；15 敌）。
- **T11-K4（计划 A）**：
  1. **Oswin (9,8)→(5,8) 打 E4**：dmg 18（E4 实际 def9）→ E4 24→**6HP**（注意：E4 不是 3HP，是 6HP；且 Oswin 对 E4 命中仅 45%）。
  2. **Hector (5,7)→(5,10) 补刀 E4**：dmg 10 → E4 死 ✓（Hector 背 Wil mov3 走不到 (4,9)！只能到 (5,10)）。
  3. Nils 想撤到 (0,4)/(1,5)/(1,4)/(2,6) **全部不可达**（try_move 返回 stayed）→ Nils 留 (0,7)；E10 并未追 Nils。
  - T11 EP：**E7（Poison axe）命中 Sain 7 伤 → Sain 8→1HP（存活！）**；E5→(7,10)、E9→(8,12)、E10→(7,11)、E8→(3,6)；E5/E9/E10 未命中或未打 Sain。Merlinus 21→16。→ **T12-K4**（存档 ch20_r2_011_t12k4.sav）。
- **T12-K4 起点**：Eli 7/20@(7,12) 被 Sain 背、**Sain 1/24@(7,12)**；Hector 9/26@(5,10) 背 Wil；Lyn 28/29@(6,9)；Oswin 29/39@(5,8) 毒；Merlinus 16/21@(2,7)；Nils 6/14@(0,7)；Kent 阵亡（1/1）。敌 16：**E9 23@(8,12)、E10 5@(7,11)、E5 24@(7,10)、E7 4@(7,9)、E8 20@(3,6)** 贴着脸；另有 E1 21@(18,7)、E11 21@(18,6)、**E2 19@(23,14)、E4 23@(22,0)**（T11 新增强援）、E3 21@(10,3)、E6 25@(24,11)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、E16 21@(3,0)、Boss E0 42@(24,13)。
  - T12 危机：Sain 1HP，E9(5)/E10(5)/E5(6)/E7(7) 任一命中即死；E9 23HP@(8,12) 在 Oswin mov4 范围外（(5,8)→(6,11)/(6,10) 都够不到 E9）→ 只能杀 E10（Oswin→(6,11)）或 E5（Oswin→(5,10)?→(6,10)），希望 E9 等未命中；非常危险。
- ★**监控教训补充**：OCR 在回合切换瞬间可能返回空白 → 我的 monitor 对 "map 且 OCR 空" 会按 A，结果**选中了 Sain**（flags 0x51，Sain 被选中状态）并卡住（response: map/hud False/OCR ''，B 无效，按 A 两次才恢复）。**以后：map 且 OCR 空时应先截图或等待，不要盲目按 A；恢复方法：按 A → 出现 Wait/菜单 → 再 A。**（本次靠 A×2 恢复，Sain 变成已待命 0x52。）
- T9-H 的 T10-H 存档里 Nils 已死（1/1）→ 若要用该线，T11 之后不能再死任何人。


## R1342 第20章重打（Round 73/256）：★重大发现——商店可以买武器！给 Lyn 买 Iron sword，Lyn 成为双击主力；★带剑 Lyn 的 T10 → T11-LYN（0 阵亡）
- **商店机制（新发现，关键）**：地图上有 Armory (7,6) 与 Vendor (7,12)（还有村庄道具）。单位移动到 (7,6) 后菜单出现「Armory」→ 选它进入商店（可选 Buy/Sell）：
  - Armory 卖：**Iron sword 460G（46 耐久）**、Iron lance 360、Javelin 400、Iron axe 270、Hand axe 300。
  - Vendor (7,12) 卖：Heal 600、Fire 560 等（本队无人可用杖/魔法）。
  - **Lyn 的物品**：Red gem 1、Horseslayer 16、Longbow 20、Orion's Bolt 1、Torch 5——全是她用不了的（Lyn 只能用剑，且无剑 → 此前一直无武器）！  
  - **操作**：先腾格子——Lyn 的 Item 菜单 → Torch →（Down 选 Discard）→ A → 确认框（默认光标在 No！）→ **按 Up 选 Yes → A** → Torch 丢弃（Lyn 剩 4 格）。然后 Lyn 移动到 (7,6) → A(Armory) → A → A → A（"What would you like?" 买列表，默认 Iron sword）→ A（"460 gold. That sounds fair? Yes/No"，默认 Yes）→ A → **金币 9330→8870G，Lyn 获得 Iron sword（0x1，46 次）**。购物/丢弃会结束该单位行动（当回合不能再动）。
- **Lyn 带 Iron sword 的战斗力（Lv18 str12 skl17 spd20，Iron sword mt5 hit90）**：对 E4(def9) **8×2=16**；对 E5(def3) **14×2=28（可杀 24HP）**；对 E8(def2) **15×2=30（杀 20HP）**；对 E2(def5) **12×2=24（杀 20HP）**；对 E9/E10(def9) **8×2=16（杀 E10 5HP、打 E9 23→7）**；对 E17(def1) **16×2=32（杀）**；对杂兵(马甲骑士 def10/11)约 7×2。命中极高（skl17+Iron sword90）。
- **带剑 Lyn 的 T10（K4 线）**：存档 `ch20_r2_012_t10lyn.sav` = **T10-G 起点 + Lyn 已完成购物**（Lyn 2/5 在 (7,6) 持 Iron sword、flag 0x2；金币 8870G；其他单位未动；E2 20@(9,7)、E17 20@(0,13) 等原样）。
  随后：Hector→(5,7) 打 E8（MISS，E8 留 20HP）；Oswin(9,8) 杀 E2；Kent→(0,12) 杀 E17；Nils→(0,7)；Sain→(7,12) → T10 EP → **T11-LYN（0 阵亡！Kent 2HP 存活）**（存档 `ch20_r2_013_t11lyn.sav`，注：该档被监控误按 A 在 Vendor 买了东西，金币 70G，建议从 012 重做）。
- **T11-LYN 状态（确定性复现）**：Eli 7@(7,12) 被 Sain 背；**Sain 2/24@(7,12)**；Hector 8/26@(5,7) 背 Wil；Oswin 32/39(毒)@(9,8)；**Lyn 28/29@(7,6) 持 Iron sword**；Kent 2/25@(0,12)；Merlinus 21/21@(2,7)；Nils 6/14@(0,7)。敌 15：**E4 14@(5,8)**（T10 EP 攻击 Hector 被 Iron axe 反击 10）、**E5 24@(7,7)**、**E7 4@(10,8)**、**E8 20@(3,7)**、**E9 23@(7,11)**、**E10 5@(6,12)**、E3 21@(10,3)、E1 21@(22,7)、E11 21@(22,6)、E6 25@(24,11)、E13–E16、Boss E0 42@(24,13)；E2/E17 已死。（T10 EP 中 E9+E10 合计打了 Sain 6 伤 → 8→2。）
- **T11-LYN 计划（下轮）**：Lyn 在 (7,6) 直接可打 E5(7,7)（＝>铁剑 14×2=28 杀 24HP ✓✓）；或 Lyn→(6,8) 可杀 E4 14HP（8×2=16 ✓）；Oswin 也可杀 E5（(8,7)/(7,8) Steel lance 24 杀）。**问题：Sain 2HP 被 E9(5)/E10(5)/E7(7)/E4/E5 都能杀**；T11 可用「Lyn→(7,10) 打 E9→7HP + Oswin→(8,11) 补刀杀 E9」或先杀 E5/E4，但 Sain 仍被多个敌人贴住；需靠击杀/引开降低威胁或接受 Sain 阵亡（用掉 1/1 而 Kent 还活着）。
- **更好的做法（下轮优先）**：**从 T8 提前准备**——T8 让 Lyn 丢弃 Torch（用她本来也没用的行动）；T9 让 **Lyn 移动到 (7,6) 买 Iron sword**（T9 其他照 T9-G：Oswin 杀 E1、Eli→(5,12)、Sain→(5,13) Rescue Eli、Kent→(1,12)）；这样 **T10 时 Lyn 已经带剑且可以立即攻击**（T10 可杀 E10 5HP@(6,10)（Lyn→(6,9)）/ E5 / E4 / E2 / E8 / E17 等），彻底改变 T10/T11 的威胁结构！
- ★**监控事故教训**：monitor 的 "timeout" 期间若还在对话/菜单界面按 A，会误入商店并**乱买东西**（本次在 Vendor 花掉 8800G→70G；Sain 正站在 Vendor (7,12) 上！）。**必须**：1) 只在明确是战斗/对话/关卡过场时按 A；检测到 T11（map+HUD+flags 正常）就立即停手；2) 或者干脆在 End Turn 前保存（=T10 结束/EP 前存点），之后只按固定次数 A 过 EP；3) 不要长时间空跑 monitor。


## R1343 第20章重打（Round 74/256）：提前给 Lyn 备剑——T7 完成（丢弃 Torch）并存档 `ch20_r2_015_t8prep.sav`；End Turn 游标/支援对话反复卡住
- 目标：让 Lyn 在 T9 之前拿到 Iron sword，这样 T10 就能参战。路线：**T7 丢 Torch → T8 让位购剑 → T9 Lyn 可杀 E8 → T10 起 Lyn 战斗**。
- 事实核查：
  - T7 起点（ch20_r2_002_t7.sav）：Eli 19@(7,9)、Hector 26@(5,6) 背 Wil、Lyn 28@(6,9)、Oswin 38/39 毒@(8,8) 背 Nils、Sain 11@(7,10)、Kent 8@(6,8)、Merlinus 21@(2,7)；金币 9600G。敌：E1 20@(16,7)、E8 20@(17,7)、E2 20@(23,0)、E4 24@(22,14)、E5 24@(19,10)、E7 26@(19,11)、E9 23@(18,1)、E10 23@(22,10)、E17 20@(0,12) 等 16 敌。
  - **T7 已完成并保存：`ch20_r2_015_t8prep.sav`**（T7 动作已执行、尚未 End）：Oswin 在 (8,8) 原地 **Drop Nils → (7,8)** ✓（先 A(Drop) → 提示 "Select which space to drop the unit into." → Left → A）；**Kent 用 Antitoxin**（Use；3→2 次，已解毒，HP8）✓；**Lyn 丢弃 Torch** ✓（菜单 ['Support','Item','Trade','Wait'] → 选 Item（是第 2 项，要 Down×1）→ 物品列表第 5 项 Torch → A → ['Use','Discard'] → 选 Discard → 确认框显示 ['Use','Trade','No']（实际 Yes/No 被 OCR 弄乱）→ **Up 选 Yes → A** → Torch 消失，Lyn 物品变 4 件：Red gem 1/Horseslayer 16/Longbow 20/Orion's Bolt 1）✓。金币 9600（没买铁斧，省 270；Hector 已有 Iron axe 18）。
  - 该状态在 T7 玩家回合末尾（Eli/Hector/…/Lyn 已待命），**下轮只需 End Turn** 即可进入 T8（对照 ch20_r2_003_t8：Eli 19@(7,9)、Hector 26@(5,6)、Lyn 28@(6,9)、Oswin 37@(8,8)、Sain 10@(7,10)、Kent 5@(6,8)、Nils 6@(7,8)）。
  - 注意：**015 的文件名带 t8prep 但内容是 T7 末尾**；`ch20_r2_014_t9lynprep.sav` 是从 T8 走位后的 T9 起点（Torch 尚未丢；用不上可忽略）。
- T8 计划（下轮）：Hector 在 (5,6)（不挡 (7,6)）；**Lyn (6,9)→(7,6) 进 Armory 买 Iron sword（460G；9330→8870G）** —— 已实测：Hector 不在 (7,6) 时 Lyn 可达 (7,6) 且菜单 ['Armory','Item','Wait'] ✓；然后 Nils→(3,7)、Sain→(6,10)、Oswin→(11,8)、Kent→(5,9)，Eli 留 (7,9)；EP → T9。
- T9 计划：**Lyn (7,6) 直接攻击相邻的 E8 (7,7)**（Iron sword 15×2=30 杀 20HP；E8 反击 4 伤）✓；**Oswin (11,8)→(9,8) 攻击 E1 (8,8)**（26×2 杀）✓；Eli→(5,12)；Sain→(5,13) Rescue Eli；Kent→(1,12)；EP → T10（此时 E8/E1 已死，Lyn 带剑在 (7,6)，可 T10 参战）。
- ★**UI/脚本教训（本轮踩坑）**：
  1. 单位菜单选项顺序随上下邻人变化：如 Lyn 在 (6,9) 的菜单可能是 ['Support','Item','Trade','Wait']，**Item 不是第一项**！要用 OCR 的 menu_options 找 'Item' 的索引再按 Down×index + A。
  2. **使用道具/丢弃后残留菜单**：屏幕变 map 且 HUD 消失/OCR 空白时，要按 **A**（出现 ['Wait'] 再 A）恢复，按 B 无效。（clean 函数必须处理这种状态）
  3. **A 键乱按会触发支援对话**（Eliwood/Lyn "Lady Lyndis..."）——普通对话，按 A 看完即可，但会打断 End Turn 流程。
  4. **End Turn 失败**：地图上按 Right+A 有时打开的是单位菜单 ['Status','Options','Suspend']（无 End）→ 需要移动游标（Down/Right）再 A，直到 menu 含 'End'，然后 **Up → A**。本轮多次在此处卡住，导致 T7 已做的动作反复浪费；建议：End Turn 用「每步读 menu_options，含 End 才 Up+A」的循环。


## R1344 第20章重打（Round 75/256）：★「提前给 Lyn 备剑」路线打通：T9→T10→T11→T12→**T13**，0 阵亡，敌只剩 11！
- 路线（本轮实际走通，全部存档）：
  - `ch20_r2_015_t8prep.sav`（T7 动作完成：Drop Nils(7,8)、Kent 解毒、Lyn 丢 Torch；金币 9600）→ End Turn → T8（`016_t8`）；
  - **T8：Lyn→(7,6) 买 Iron sword（460G；金币 9600→9140G）**；Nils→(3,7)、Sain→(6,10)、Oswin→(11,8)、Kent→(5,9) → End → **T9（`017_t9armed`）**：Eli 7@(7,9)、Hector 26@(5,6)、**Lyn 28@(7,6) 带剑**、Oswin 36@(11,8)、Sain 7@(6,10)、Kent 8@(5,9)、Nils 6@(3,7)、Merlinus 21；敌 15（E1 20@(8,8)、E8 20@(7,7)、E9 23@(11,6)…E10 已被杀/消失）。
  - **T9：Lyn (7,6) 攻击相邻 E8(7,7)**（Iron sword 12×2 杀 20HP；Lyn 未受伤）✓；**Oswin→(9,8) 攻击 E1(8,8)**（22×2 杀）✓；Eli→(5,12)、Sain→(5,13) Rescue Eli、Kent→(1,12) → End → **T10（`018_t10armed2`）**：敌 14（新增强援 E1 23@(25,7)、E8 22@(25,6)；E17 20@(4,13) 贴 Sain；E2 20@(9,7)、E4 24@(10,7)、E5 24@(11,8)、E3 21@(10,3)、E7 26@(15,8)、E16 21@(3,0)…）；Sain 2HP（T9 EP 掉到 2）。
  - **T10：Oswin→(10,8) 打 E4**（Steel lance 22 → **E4 2HP**；Oswin 对 E4 命中 45% 但这次命中！Steel lance 用光）→ **Lyn→(8,7) 杀 E2（12×2=24）** → **Kent→(3,13) 杀 E17（14×2=28）** → Nils→(0,7)、Hector→(5,8) → End → **T11（`019_t11armed`）**：**敌只剩 11**——E4 2HP 被 Oswin 反击死、E2/E17 死；Lyn 28@(8,7)、Oswin 31(毒)@(10,8)、Hector 26@(5,8) 背 Wil、Kent 8@(3,13)、Sain 2 背 Eli@(5,13)（安全）、Nils 6@(0,7)、Merlinus 21；敌：E5 24@(10,7)、E7 26@(11,7)、E3 21@(10,3)、E16 21@(3,0)、E1 23@(22,7)、E8 22@(22,6)、E6 25@(24,11)、E13/E14/E15、Boss。
  - **T11：Oswin 原地 (10,8) Javelin 打 E5（未中！56% 命中 MISS，E5 仍 24）**；**Lyn→(11,8) 杀 E7（12×2=24 ≥26? 实为 12×2…E7 26→0：两次 14? fc '12 | 100 | Poisonaxe' 两次共杀）**；Hector→(7,8) → End → **T12（`020_t12armed`）**：E5 24@(12,7)；Lyn 28@(11,8)、Oswin 29@(10,8)、Hector 26@(7,8)、Kent 8@(3,13)；敌 12（新增强援 E2 19@(23,14)、E4 24@(22,0)、E1 23@(18,7)、E8 22@(18,6)、E3 21@(10,3)、E16 21@(3,0)、E6/E13/E14/E15/E0）。
  - **T12：Lyn→(11,7) 杀 E5 ✓**；Oswin 到不了 E3（(10,4) 不可达）；Oswin→(12,8)、Hector→(9,8)；Kent→(8,11) 不可达留 (3,13) → End → **T13（`ch20_r2_021_t13armed.sav`，新官方 current）**：
    - 我方：Eli 7/20@(5,13) 被 **Sain 2/24** 背；**Lyn 28/29@(11,7)（Iron sword 39 次）**；**Oswin 27/39（毒）@(12,8)（只剩 Javelin 20）**；**Hector 26/26@(9,8) 背 Wil(4/28)**；**Kent 8/25@(3,13)**；Merlinus 21/21@(2,7)；Nils 6/14@(0,7)。**全员存活 0 阵亡**；金币 9140G。
    - 敌 11：E1 23@(14,7)、E8 22@(15,7)（两重甲逼近）、E3 21@(10,3)、E4 24@(20,5)、E2 19@(22,8)、E16 21@(3,0)、E6 25@(24,11)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、Boss E0 42@(24,13)。
- **下一步（T13）**：目标清掉剩余 10 个后打 Boss。
  - 重甲 E1 23 / E8 22（def10-11）：Lyn 对重甲 7×2=14，Oswin Javelin 约 14，Hector Iron axe 约 7；**E1 23 需要 Lyn+Oswin 两击（14+14）**；E8 22 也需两击；E3 21 是法师（Lyn 12×2=24 可杀；E3 对 Lyn 约 4 伤）。E16 21@(3,0) 慢慢来；后方 E4/E2/E13/E14/E15/E6/E0 远。
  - 建议 T13：**Lyn→(13,7) 打 E1（14）** + **Oswin→(14,8)? Javelin 打 E1（14）** 杀 E1；Hector 向 (12,7) 靠；注意 E8（15,7）对 Lyn 约 10 伤（28HP 可扛两下+E3 的 4 伤要小心）。Sain 2HP 在 (5,13) 仍安全（敌人都远）。
  - 注意：Steel lance 已在 T10 用光；Oswin 现在只有 **Javelin 20 次**（dmg 约 19-21，hit 56-97% 依目标回避；Javelin 可反击/远程）。


## R1345 第20章重打（Round 76/256）：T13→T14→T15→**T16**，0 阵亡，敌只剩 5（含 Boss）！
- T13（021_t13armed）→：**Oswin→(14,8) Javelin 打 E1(14,7)**：E1 是 Poison lance 兵（非重甲）→ 12×2=24 杀 23HP ✓；Lyn 未动。Hector→(12,8)；Kent 回 (5,11)。EP：E8 22@(15,7) 消失（被反击/或战死），Lyn 28→13（被 E8/E3 打合计约 15）。
- **T14（022_t14armed）**：敌 9——E2 19@(16,7)、E4 **24@(15,7)（Hero：def 高，Lyn 只能 1×2=2 伤！）**、E3 21@(10,3)、E16 21@(3,0)、E6 25@(24,11)、E13 21@(20,3)、E14 22@(24,1)、E15 21@(21,6)、Boss。
  - Hector→(15,8)（想打 E4 但 try_move 返回无 Attack——最后留在 (15,8) 未行动，后回到 (12,8)）；**Lyn→(14,7) 打 E4**：1×2 → **E4 2HP**；E4 反击 11 伤（27% 命中）落空 → Lyn 仍 13 ✓；**Oswin→(16,8) Javelin 打 E2**：19 伤 85% 命中 → **E2 0（杀）** ✓；Kent→(8,10)。
  - T14 EP：E4 2HP 出手后被反击死（E4 消失）；E15 也在 EP 中消失 → **T15（023_t15armed）：敌 6**——E3 21@(10,3)、E16 21@(3,0)、E6 25@(24,11)、E13 21@(20,3)、E14 22@(24,1)、Boss。Lyn 13@(14,7)、Oswin 21(毒)@(16,8)、Hector 26@(12,8)、Kent 8@(8,10)。
- **T15**：Lyn→(16,7)、Oswin→(18,8)、Hector→(15,8)；Kent（(8,10)）与 Nils（(0,7)）的移动尝试失败（走不到/被堵；Nils 在 (0,7) 似乎动不了）→ 留原地。EP：**E13 21@(20,3) 被反击/战死** → **T16（024_t16armed.sav，新官方 current）：敌 5**——E3 21@(10,3)、E16 21@(3,0)（两法师在后）、E6 25@(24,11)、E14 22@(24,1)、**Boss E0 42@(24,13)**。
- **T16 起点（ch20_r2_024_t16armed.sav，0 阵亡、9 人存活）**：
  - Eli 7/20@(5,13) 被 Sain 2/24 背；**Lyn 13/29@(16,7)**（Iron sword 35 次）；**Oswin 19/39（毒）@(18,8)**（Javelin 18 次）；**Hector 26/26@(15,8) 背 Wil(4/28)**；**Kent 8/25@(8,10)**；Merlinus 21/21@(2,7)；**Nils 6/14@(0,7)**；金币 9140G。
  - 敌 5：E3 21@(10,3)（后方法师，正靠近）、E16 21@(3,0)（后方法师）、E6 25@(24,11)（战士）、E14 22@(24,1)（弓手）、Boss E0 42@(24,13)（银斧+钢弓）。
- **T16 计划**：先等/清后方两法师（E3 会靠近；Lyn 13HP 小心 Lightning 4 伤；Oswin 19HP 有毒）；东侧 E6 25@(24,11)、E14 22@(24,1)、Boss 42@(24,13)。注意：**Boss 银斧对 Oswin(def16) 约 15 伤**——Oswin 19HP 只能挨一下（之后 4HP），需 Javelin + 占森林/让 Lyn/Hector 输出；Lyn 13HP 不能吃 Boss 斧（15 伤即死）。Kent 8@(8,10) 可在左近支援/当诱饵；Sain 2HP 留在 (5,13) 安全。
- **UI/流程备注**：T14 的 End 一直只出 ['Status','Options','Suspend']（单位菜单）→ 解法：B 后用 Right+A 找到 ['Status','Options','End'] 再 Up+A。T15 Kent/Nils 移动 try_move 失败（stayed）→ 留在原地即可。


## R1346 第20章重打（Round 77/256）：T16→T17→T18→**T19**：敌只剩 4（Boss 北移到 (24,8)！E6 死、E14→(22,3)）
- **关键发现：E3/E16/E6/E14/Boss 起初都是「不移动的守卫」**：T16、T17 的 EP 里它们完全不动也不攻击（只在自身武器射程内才打；E6 斧射程1、E3/E16 Lightning 射程1-2、Boss 银斧1+钢弓2、E14 弓2）。所以可安全接近/布置。
- T16（024_t16armed）→：Lyn→(19,8)、Oswin→(20,9)、Hector→(18,8)、Kent→(8,9)（Kent (8,10)→(13,10)/(14,10)/(12,10) 走不到，改 (8,9)）→ T17（025_t17armed）：敌 5 原封不动（确认守卫不追击）。
- T17：**Oswin→(21,9) 失败（'stayed'，从 (20,9) 走不到右边！）**→ 留 (20,9)；Hector→(21,8)→失败→(20,8)；Lyn→(20,7) → T18（026_t18armed）。
- T18：Oswin→(22,11)/(23,10)/(22,10) 全失败（仍走不动，留 (20,9)）；Hector→(21,10)/(21,9)/(22,10) 失败（留 (20,8)）；**Lyn→(22,8) 成功** → End。
  - T18 EP：**E6 25@(24,11) 攻击 Lyn（22,8）被反击/或战死（E6 消失）**；**Boss E0 42 从 (24,13) 北移到 (24,8)**（因为 Lyn (22,8) 进入了 Boss 的射程 7 → Boss 主动追来，进入钢弓射程 2）；E14 →(22,3)；E3/E16 不动 → **T19（027_t19armed）：敌 4**。
- **T19 起点（ch20_r2_027_t19armed.sav，0 阵亡、9 人存活）**：
  - Eli 7/20@(5,13) 被 Sain 2/24 背；**Lyn 13/29@(22,8)**（Iron sword）；**Oswin 17/39（毒）@(20,9)**（Javelin）；**Hector 26/26@(20,8) 背 Wil**；**Kent 8/25@(8,9)**；Merlinus 21@(2,7)；Nils 6@(0,7)；金币 9140G。
  - 敌 4：**Boss E0 42@(24,8)**（银斧+钢弓；已进入主动追人模式）、**E14 22@(22,3)**（弓手，会动）、E3 21@(10,3)（守卫法师）、E16 21@(3,0)（守卫法师）。
- **T19 的危机/打法（下轮）**：
  - Liz 13HP 在 (22,8) 距 Boss (24,8) 2 格 → 在 Boss 钢弓射程内（Boss 钢弓 vs Lyn 约 21 伤 ≥13 → 可杀）；Lyn 若不动，T19 EP Boss 会射杀她。
  - Boss 伤害：银斧 vs Oswin(def16)=15（Oswin 17HP→2HP 存活）、vs Hector(def12)=19（26→7 存活）、vs Lyn=27（13HP 必死）；钢弓 vs Oswin=9、vs Hector=13、vs Lyn=21。
  - 方案：① 用 **Oswin/Hector 顶在 Boss 射程内当肉盾**（各能挨一下），Lyn 退到 Boss 打不到或不可达处；② Boss 42HP：Oswin Javelin 约 12（可在距 2 反击）、Hector Iron axe 约 5、Lyn Iron sword 约 10（5×2；贴脸会被银斧反杀——需 Boss 被 Oswin/Hector 卡住或计算好）；Kent Steel sword 约 3×?；约需 3-4 回合磨；③ 注意 Oswin 每回合毒 -2~-3，17HP 吃一斧 15 伤后只剩 2HP 极危险，可能需要先让 Oswin 站森林/或换 Hector 顶；④ E14 22@(22,3) 弓手 & 两后方法师是流窜威胁，注意 Lyn/Hector 被射。
  - 注意：从 (20,9)/(20,8) 向右走不了（Oswin/Hector 'stayed'，可能栅栏/墙堵路）；Lyn 能到 (22,8)。下一轮先探明可走格。


## R1347 第20章重打（Round 78/256）：T19 危机——★Rescue 背起 Lyn 保命；E14+Boss 连击曾杀 Hector（028 线作废）→ 修正后 **T20**（Boss 42→32，Oswin 8HP）
- **T19 起点（027_t19armed）**：Lyn 13@(22,8)（距 Boss (24,8) 2 格 → 钢弓 21 伤可杀！）；Oswin 17(毒)@(20,9)；Hector 26@(20,8)；Kent 8@(8,9)。
- **★T19 解法：Rescue 背起 Lyn**——探明 **Oswin (20,9)→(22,7) 可达（Lyn 正上方），菜单有 Rescue**（Aid 13 ≥ Lyn Con 5）→ 背起后 Lyn 不再是敌方目标 ✓。**T19-v1（028 线，失败）**：只做 Oswin→(22,7) Rescue Lyn，Hector 留 (20,8) → T19 EP：**E14（22,3）弓手飞射 Hector（26→19）**，随后 **Boss 从 (24,8) 移动+银斧（19 伤）补刀 → Hector 阵亡**（出现遗言 "No! Not here! Not now!"；Lord 死）→ **028 存档作废**（别用）。
- **T19-v2（成功，029）**：Oswin→(22,7) Rescue Lyn；**Hector→(19,8)**（退出 E14 的 7 格射程：E14 (22,3)→(19,8) dist 8>7）→ End。
  - T19 EP：**Boss（24,8）攻击 Oswin（钢弓 9 伤：17→8）**；Oswin 用 Javelin 反击 12 → **Boss 42→32**；Boss 移到 (24,7)。E14 移到 (23,6)。（E3/E16 不动。）
  - 其他怪事：T20 时 Eli 7/20 被放在 (5,12)（0x0，未背）、Sain 2/24@(5,13)——可能上一回合 EP 里发生掉落/或存档时机；两人都活着，暂且不管。
- **T20 起点（ch20_r2_029_t20boss2.sav，新官方 current；0 阵亡、9 人存活）**：
  - Eli 7/20@(5,12)（未背、可行动）；Sain 2/24@(5,13)；**Oswin 8/39（毒）@(22,7) 背着 Lyn 13/29**；**Hector 26/26@(19,8) 背 Wil(4/28)**；Kent 8/25@(8,9)；Merlinus 21@(2,7)；Nils 6@(0,7)；金币 9140G。
  - 敌 4：**Boss E0 32@(24,7)**；**E14 22@(23,6)**（弓手）；E3 21@(10,3)；E16 21@(3,0)。
- **T20 分析（下轮）**：
  - Boss 32HP def12、银斧+钢弓；伤害：银斧 vs Oswin 15 / Hector 19 / Lyn 27 / Eli? / ；钢弓 vs Oswin 9 / Hector 13 / Lyn 21 / E14 约 12。
  - **Oswin 只剩 8HP**：Boss 钢弓 9 伤 ≥8HP → Boss 可击杀 Oswin（旁边是 Lyn 13；E14 (23,6) 距 Oswin (22,7) 2 格）。若什么都不做，T20 EP Boss 大概率射杀 Oswin（1 阵亡允许但损失主力肉盾 & Lyn 掉落）。
  - 可选：① **Oswin 主动 Javelin 打 Boss（12 → Boss 20）**，但 Boss 反击钢弓 9 → Oswin 8→-1 阵亡（Oswin 死、Boss 20、Lyn 掉落 (22,7) 13HP）→ 之后 Boss 20HP 仍难杀（Lyn 贴脸会被银斧反杀；Hector 追不上）——需另想办法；② Oswin 带 Lyn 往左退（mov4 最多走到 dist≤6 格，仍在 Boss reach7 内，Boss 可能追）；③ 用 Hector/Kent/Eli 做诱饵或卡位；④ 也许回退 027（T19）换别的 T19 走法（如不救 Lyn 而让 Boss 打 Oswin/Hector？但 Lyn 13 会被 Boss 杀）。
  - **教训**：Boss 会「移动+攻击」；**E14（弓手）会先削血，再由 Boss 补刀杀 26HP 的 Hector**——要警惕弓手+Boss 的连击；Lord 死 = GAME OVER/必须回载。
  - 重要：**Lyn 13HP 被 Boss 一击即死**（银斧 27/钢弓 21）→ 她只能打「Boss≤5HP」的收尾刀或完全安全时；Oswin 17HP 只能挨一斧（剩 2）、Hector 26HP 只能挨一斧（剩 7）。


## R1348 第20章重打（Round 79/256）：T20 走位——Oswin 背 Lyn 左退 (18,7)；Hector 当诱饵被打到 5HP → **T21**（Boss 32@(20,8)、E14 22@(20,7) 贴脸）
- T20 起点（029_t20boss2）：Oswin 8(毒)@(22,7) 背 Lyn 13；Hector 26@(19,8) 背 Wil；Boss 32@(24,7)；E14 22@(23,6)；E3/E16 守卫。
- **T20 尝试**：**Oswin（背 Lyn）→(18,7)**（可达；从 (22,7) 向左 4 格）✓；Hector 留 (19,8)。End。
  - T20 EP：**Boss (24,7)→(20,8)，对 Hector 用斧（19 伤：26→7）；E14 (23,6)→(20,7)，射 Hector（7 伤：7→0? 实际存活 5）** → **Hector 5HP 存活**（0 阵亡）；Oswin 8 未受伤（Boss 没打他！）；Lyn 被背安全 ✓。
  - → **T21（ch20_r2_030_t21boss.sav）**：敌 4——**Boss E0 32@(20,8)**、**E14 22@(20,7)**、E3 21@(10,13?)（实为 21@(10,3)）、E16 21@(3,0)。
- **T21 起点**：Eli 7@(5,12)；Sain 2@(5,13)；**Hector 5/26@(19,8) 背 Wil**；**Oswin 8/39(毒)@(18,7) 背 Lyn 13**；Kent 8@(8,9)；Merlinus 21@(2,7)；Nils 6@(0,7)。0 阵亡、9 人存活。
- **T21 危机分析**：
  - **Boss 32@(20,8) 与 E14 22@(20,7) 紧贴我方**：Hector 5@(19,8) 与 Boss 相邻（斧 19 伤 ≥5 → **Boss 可杀 Hector，Lord 死=GAME OVER**）；Oswin 8@(18,7)：Boss 钢弓 9 / 斧 15 均可杀（距 3，Boss 可移动来打/或 E14 先射 3 伤再…）；E14 弓（对 Oswin 3、Hector 7、Lyn 15（≥13 可杀）、Eli/…）。
  - 我方输出：Oswin Javelin 对 Boss 12 / 对 E14 约 20；Hector Iron axe 对 Boss 5；Lyn 被背（要放下来得 Oswin 用 Drop，且 Lyn 当回合不能动）；Kent/Eli/Sain 太远。
  - **现状评估：很可能是死局**——① 若 T21 不打：Boss 杀 Hector（或 Oswin），E14 可能补刀；② Oswin 打 Boss（12→20）：Oswin 被 Boss 弓 9 反死（1 阵亡）→ Lyn 掉 (18,7) → E14 弓 15 杀 Lyn（Lord 死=GAME OVER）→ 不行；③ 先杀 E14：Oswin Javelin 20 → E14 2HP 未死，Boss 仍杀 Hector；④ Hector 打 Boss（5→27）后被斧 19 反死。→ 需回退更早（T19 或 T18）找别的方案。
- **回退建议（下轮）**：
  - 回 **027_t19armed（T19 起点）**：Boss 42@(24,8)；E14 22@(22,3)；Lyn 13@(22,8)；Oswin 17@(20,9)；Hector 26@(20,8)；Kent 8@(8,9)。此前 v2（Oswin→(22,7) Rescue Lyn；Hector→(19,8)）= 029/T20/030 线；v1（Hector 留 (20,8)）= Hector 死。
  - **可能的 T19/T20 替代**：a) T19 就让 Oswin 背 Lyn 往左走更远？Oswin 到 (22,7) 后只剩…（同回合不能 move again）；b) T19 不救 Lyn，而是让 **Hector（26HP）**顶在 (22,8) 附近替 Lyn 吃伤害（但 E14 (22,3) 先射 Hector 7 → 19，Boss 再 19 伤 axe → 0 会死）；c) **T18（026_t18armed）**：Lyn 13@(20,7)、Hector 26@(20,8)、Oswin 17@(20,9)、Boss 42@(24,13)、E6 25@(24,11)、E14 22@(24,1)：不把 Lyn 送到 (22,8)（Boss 触发线），改用 Oswin→(22,7)（可达）等——让 Boss 不北移，或先把 Oswin 送到 (22,7) 再由 Oswin 接近 Boss；hmm；需细试。
  - 关键数据：Boss 银斧 27/19/15（Lyn/Hector/Oswin），钢弓 21/13/9；E14 钢弓 15/7/3（Lyn/Hector/Oswin）；Oswin Javelin 对 Boss 12、对 E14 约 20、对普通兵 18-24；Hector Iron axe 对 Boss 5；Lyn Iron sword 5×2=10（对 Boss；仅 Boss≤5HP 可先手杀免得被反）。


## R1349 第20章重打（Round 80/256）：T19-v3 也死于 E14+Boss 连击；确认 T21 死局 → 官方 current 回退到 **026_t18armed（T18 起点）**
- **T21（030_t21boss）确认死局**：Boss 32@(20,8) 与 E14 22@(20,7) 贴我方：Hector 5@(19,8) 与 Boss 相邻（斧 19 可杀，Lord 死）；Oswin 8@(18,7) 背 Lyn 13（Boss 弓 9 / E14 3 可杀 Oswin；Oswin 死→Lyn 掉 (18,7)→E14 15 杀 Lyn）。无解。
- **T19-v3 尝试**：Oswin→(22,7) Rescue Lyn；**Hector→(22,8)**（与 Oswin 同排靠近 Boss，想替 Oswin 吸引火力）→ T19 EP：**E14 先射 Hector（7 伤 26→19），Boss 再斧 19（19→0）→ Hector 阵亡**（031_t20boss3 作废）。结论：Hector 在任何 Boss/E14 可及处都会被连击击杀；V2（Hector 退到 (19,8) 躲 E14）只能让 Oswin 挨 Boss 弓 9（→8HP），并把死局推到 T21。
- **结论与回退**：T19 起点（027）无论怎么走都会进入 T20(029) 的 Oswin 8HP 困局 → T21 死局。**官方 current 回退到 `saves/states/ch20_r2_026_t18armed.sav`（T18 起点）**：
  - T18 起点：Eli 7/20 被 Sain 2/24 背@(5,13)；Hector 26/26 背 Wil@(20,8)；**Lyn 13/29@(20,7)（持 Iron sword）**；Oswin 17/39（毒）@(20,9)；Kent 8/25@(8,9)；Merlinus 21@(2,7)；Nils 6/14@(0,7)；金币 9140G。0 阵亡。
  - 敌 5：**E6 25@(24,11)**（守卫战士，Lyn 反击可杀）、**Boss E0 42@(24,13)**（尚未触发，仍在原位）、**E14 22@(24,1)**（弓手，会动）、E3 21@(10,3)、E16 21@(3,0)。
- **T18 起新思路（下轮）**：
  - ① **不要先把 Lyn 送到 (22,8) 触发 Boss 北移**（上次就是因此把 Boss 引到 (24,8)/Lyn 射程内 → 一连串困局）。可先让 **Oswin→(22,7)**（可达，且不在 Boss 的 7 格范围内：Boss (24,13)→(22,7) dist 8）等位；Hector 亦可在 (19,8)/(20,8)。
  - ② **分步清理**：先杀 E6 25@(24,11)（Lyn 从旁 adj 13×2=26 杀；注意先探明可行路径与站位；E6 不动，只反击/若挨打才反击）、再清 E14 22@(24,1)、最后 Boss。
  - ③ Boss 42@(24,13) 是静止守卫（只在武器射程 1-2 内打），**可先布阵**：让 **Oswin 站森林/或距 2（Javelin 12 伤，Boss 钢弓 9 反伤）**、Hector 距 2/1 反击 5 伤（19 反伤）…；Lyn 留到最后收 Boss ≤5HP 的先手刀。
  - ④ 也可考虑用 Oswin 的 Javelin 与 Hector 的 Iron axe **交替磨 Boss**（Oswin 17HP 吃两下弓（9+9=18）会死→小心；吃一弓后 8HP，下一击前需撤/换 Hector 顶）。
  - 回退点：026_t18armed（T18）；027_t19armed（T19：Boss 已移到 (24,8)、E14 22@(22,3)、Lyn 在 (22,8) 危险）；029_t20boss2（T20，Oswin 8 背 Lyn）；030_t21boss（T21，死局）。028/031 为 Hector 死亡线（勿用）。


## R1350 第20章重打（Round 81/256）：T18-P1 主动迎 Boss——**Boss 单独南下 (22,10)，E6/E14 原地不动！→ T19（032）**
- 从回退点 026_t18armed 走 **T18-P1**：**Oswin→(22,7)**（距 Boss 8 格、范围外）；**Hector→(22,8)**（距 Boss 7 格 → 触发 Boss）；**Lyn 留 (20,7)**（距 Boss 10 格，安全）；Kent→(12,8)。
- T18 EP：**Boss 从 (24,13) 南下到 (22,10)**（朝 Hector 来）；**E6 25@(24,11) 与 E14 22@(24,1) 都没动**（继续当守卫）；Hector 26 与 Oswin 17 均未受伤（Boss 似乎没打中/未打）；→ **T19（ch20_r2_032_t19probe.sav）**：敌 5——**Boss E0 42@(22,10)**、E6 25@(24,11)、E14 22@(24,1)、E3 21@(10,3)、E16 21@(3,0)。
- **T19 起点（032）**：Eli 7/20 被 Sain 2 背@(5,13)；**Hector 26/26@(22,8) 背 Wil**；**Oswin 17/39(毒)@(22,7)**（Javelin）；**Lyn 13/29@(20,7)**；**Kent 8/25@(12,8)**；Merlinus 21@(2,7)；Nils 6@(0,7)；金币 9140G。0 阵亡、9 人存活。
- **T19 形势**：**Boss 42@(22,10) 距 Lyn (20,7) 5 格 → 在 Boss reach7 内 → T19 必须先把 Lyn 撤远**（如 →(16,7)/(17,7)/(16,8)：距 Boss ≥8）。Boss 距 Hector (22,8)=2（弓 13，不致死）、距 Oswin (22,7)=3（弓 9）。
  - 可选：① Oswin→(21,9)（距 Boss 2 格）Javelin 打 Boss（12 → 30；Boss 弓 9 → Oswin 8）；Hector 伺机；② 若 Oswin 继续挨打会死（8HP<9）——可用 Oswin 当一次牺牲（1 阵亡允许）换 12 伤，之后 Boss 30 仍难（Hector 5/次、Lyn 10 仅≤5HP 安全）；③ 也可以先退开再让 Boss 追（Boss 会追向 Hector/Oswin），躲避 E6/E14。
- 重要：**Boss 会主动追向它 7 格内的目标**；**E6/E14 目前确实不动**；只要 Lyn 不在 Boss 7 格内、Boss 就会优先找 Oswin/Hector。


## R1351 第20章重打（Round 82/256）：T18-P1 也失败（Hector 被 Boss+E14 连击杀）；032 实为 GAME OVER 线 → current 回退 **026_t18armed（T18）**
- **032 的真相**：载入 032 后画面是 dialogue，推进 A 后依次出现 **Hector 死亡遗言**："No! Not her... No! Not here! Not now. Forgive me, Eliwood. Tell my brother..." → **GAME OVER**。内存：Hector 0/26 flag 0x5。所以 T18-P1 的 EP 里 **Hector 还是死了**（Boss 银斧 19 + E14 弓 7 连击 = 26 → 0）；上一轮报告读到 26/26 是**战斗动画开始前的旧内存**（monitor "timeout" 时游戏还停在动画/对话中）。
- **教训（关键）**：`monitor` 返回 map 且 flags 看起来正常时，也可能是在 **EP 战斗动画前的瞬间**/死亡对话前；**保存前必须确认「真的进入下一玩家回合」**（例如：所有敌人已行动完/数据库位置改变；或用「连续两帧 map+HUD 且无对话」且**读到的 HP 与预期一致**；最好是 **End Turn 前存档**（EP 前存点））。本轮多次把「死亡线」当成 T19 存下来（028、031、032 都是）。
- **T18+ Boss 战至今全部失败**：
  - 026→027→029→030（T18 旧 → T19-v2 → T20-a → T21）：T21 死局（Boss 32 贴 5HP Hector）。
  - 026→T19-v3：Hector 被 E14+Boss 连击死（031）。
  - 026→T18-P1（Oswin→(22,7)、Hector→(22,8)、Lyn 留 (20,7)、Kent→(12,8)）→ Boss 南下 (22,10)（E6/E14 不动）→ EP 中 **Hector 26 被 Boss（斧 19/弓 13）+E14（7）连击死**（032）。→ **Hector 只要在 Boss+E14 能同时打到的位置、且血线被削到可杀，就会在 EP 被连击死**；而 Hector 只有 26HP、吃一斧 19 就 7、吃一弓 13 就 13。
- **官方 current 回退到 `saves/states/ch20_r2_026_t18armed.sav`（T18 起点，0 阵亡）**：Eli 7 被 Sain 2 背@(5,13)；Hector 26@(20,8) 背 Wil；Lyn 13@(20,7)（Iron sword）；Oswin 17(毒)@(20,9)；Kent 8@(8,9)；Merlinus 21@(2,7)；Nils 6@(0,7)；金币 9140G；敌 5：Boss 42@(24,13)（未触发）、E6 25@(24,11)、E14 22@(24,1)、E3 21@(10,3)、E16 21@(3,0)。
- **下一步建议（必须换思路）**：
  1. **先治疗/强化**：Nils 有 **Elixir×3**（回满血）——但 Nils 在 (0,7) 似乎动不了（需验证是否被卡/或可走）；若能把 Nils 弄到前线给 Oswin/Hector 回满，Boss 战会容易得多（Oswin 39HP 可吃 2 斧/4 弓、Hector 26）。**下轮先测 Nils 能否移动**（(1,7)/(0,8)/(1,8)/(0,6)...）与 Merlinus 的关系。
  2. **回更早（T7/T8）利用商店**：给 Hector 买 **Hand axe（300G，射程 1-2，可在 Boss 2 格外打，避免被斧反 19 伤 → 只吃钢弓 13）**；给 Sain 买 **Iron lance/Javelin**（Sain 目前空手，2HP 但可做远程 Javelin 输出/诱饵）；给其他人买备用武器/Elixir 类（商店有卖？）。
  3. 或 **接受 1 阵亡**：让 Oswin 或 Kent 牺牲换伤害/时间，但要保证 Lord 三人 + 之后战线够用。
  4. 每次 End Turn 前先 `fe7ctl save`（EP 前存点），并只按固定次数 A 过场，避免把死亡线误存为下一回合。


## R1352 第20章重打（Round 83/256）：★★ 第20章 CLEARED！T21→T31，**0 永久阵亡（9/9 存活）**！Boss Oleg 磨至 1HP，Lyn 100% 命中收尾
- **★关键突破：把 Nils 的 Elixir×3 送到前线**。Nils 可移动（mov 5）；从 (0,7) 起沿第 7 列东进：T21→(5,7)、T22→(10,7)、T23→(14,7)、T24→(18,8)、T25→(19,9)（每回合只动 Nils，其余人不动；EP 里敌人都不动，无风险）。T26：**Nils Trade Oswin** 给出 Elixir×3（Nils 换得 Pure water×2）→ 同回合 **Oswin Item→Elixir→Use → 39/39 满血**。
- **Ninis's Grace 用不了**：Nils 选 Ninis's Grace 时子菜单里只有 ['Trade','Discard']（**没有 Use**）。描述是「Increases allies' Def and Res for a turn.」但本作里 Nils 无法使用——所以只能靠 Elixir 硬奶。
- **移动/地形**：Oswin 从 (20,9) 的可达区只有 (22,7)、(20,10)、(19,9) 等——(21,9)/(22,9)/(22,11)/(21,10) 都被栅栏/墙挡住；到 (22,7) 必须**穿过队友** (20,8) Hector、(20,7) Lyn（可穿过不可停留）。T27 试 (22,11) 失败 → 空过一回合（051_t28 同 050）。
- **T28**：Oswin→(22,7)（距 Boss (24,13) 8 格、范围外）→ Wait；End。
  - T28 EP：**Boss (24,13)→(23,8)，钢弓射 Oswin（9 伤：39→30），被 Javelin 反击 11 → Boss 42→31**；**E6 (24,11)→(23,7) 攻击 Oswin 被反击（E6 25→7）**；**E14 (24,1)→(22,3)**（全部敌人都向 Oswin 聚拢）。
  - → **T29 起点（053_t29）：Oswin 30/39@(22,7)；Boss 31@(23,8)；E6 7@(23,7)；E14 22@(22,3)；Lyn 13@(20,7)；Hector 26@(20,8) 背 Wil；Nils 6@(19,9)。**
- **T29（先保人、再杀 E6）**：**Lyn→(16,7)**（距 Boss 8 格、E14 射程外）；**Hector→(15,8)**（背 Wil，距 Boss 8、E14 射程外）；**Nils→(17,10)**（距 Boss (23,8)=8）；**Oswin 原地 Attack E6**（Javelin 预测 18×2、命中 76%）→ **E6 阵亡**。End。
  - T29 EP：**E14 (22,3)→(23,6) 射 Oswin，被反击 18 → E14 只剩 4HP**；**Boss 贴身到 (22,6) 用银斧砍 Oswin，被反击 → Boss 31→1HP**；Oswin 30→**14/39**（E14 约 3-4 伤 + Boss 约 11-15 伤，合计 -16）。
  - → **T30 起点（057_t30）：Oswin 14/39@(22,7)；Boss 1HP@(22,6)（贴脸）；E14 4@(23,6)；E3 21@(10,3)；E16 21@(3,0)。**
- **T30**：Oswin 用 Elixir（14→39/39，剩 1）→ End。EP：**E14 攻击 Oswin 被反击死（E14 阵亡）**；**Boss 1HP 从 (22,6) 退到 (18,7)，没打 Oswin**（其银斧似乎已经用尽/失效）。
  - → **T31 起点（059_t30after）：Oswin 39/39@(22,7)；Boss 1HP@(18,7)；E3、E16 仍在后方；E6/E14 已死。**
- **T31 收尾**：**Oswin→(19,7) Attack Boss**：Javelin 预测 11 伤、命中 80%、暴击 4%；**Oleg 武器只剩「Steel bow」，Mt/Hit/Crit 全为「--」→ 贴身不能反击**；结果 **MISS（20%）**（Javelin 10→9，Boss 仍 1HP，Oswin 无伤）。随后 **Lyn→(17,7) Attack Boss**：Iron sword，预测**命中 100%** → **命中 → Oleg 阵亡！enemies=[] → 第20章 CLEARED！**
- **结果（ch20-restart-02 通关）**：**0 永久阵亡、9/9 存活**——Eliwood 7/20、Hector 26/26、Lyn 13/30（击杀 Boss 后升级，maxHP 29→30）、Oswin 39/39、Sain 2/24、Kent 8/25、Wil 4/28、Merlinus 21/22（升级）、Nils 6/14；金币 9140G。章末剧情：**Isadora 带剑来援并加入**；Ch.21 开场（Black Fang 四齿/Sonia/Jaffar/Linus/Lloyd/Ursula、Eubans 与 Heath 的对白）→ **Ch.21 Preparations**（Defend Nils）。
- **Ch.21 重打准备（ch21-restart-02；存档 ch21_r2_014_prep.sav，8/8 人部署）**：
  - Eliwood Lv3 20/20@(11,2)（Rapier29/Mine1）
  - Hector Lv8 26/26@(9,1)（**Iron axe 18** —— 现在 Hector 有武器了！）
  - Lyn Lv20 30/30@(11,1)（**Iron sword 31**、Horseslayer16、Longbow20、Orion's Bolt1、Red gem1）
  - Oswin Lv20 39/39@(12,1)（Javelin 9、Thunder35、**Elixir 1**）
  - Sain Lv9 24/24@(9,2)（空手）
  - Kent Lv9 25/25@(10,2)（Steel sword19、Armorslayer14、Silver bow20、Red gem1、Antitoxin2）
  - Wil Lv10 28/28@(13,2)（Steel bow28、Iron bow25、Torch5、0x69×1）
  - **Nils Lv1 14/14@(10,3)**（Ninis's Grace15、Pure water2）——这次 Nils 是我方第 8 人（旧线是绿色 NPC）
  - 名单里还有 Isadora Lv15 34/34（Iron sword27 等）、Merlinus 22/22 等
  - 敌 12：**E0 Boss 38@(10,21)**、E1 24@(10,19)、E2 26@(4,11)、E3 26@(18,14)、E4 26@(17,11)、E5 19@(1,17)、E6 26@(3,12)、E7 19@(11,15)、E8 19@(16,14)、E9 20@(5,14)、E10 20@(11,19)、E11 24@(10,15)、E12 25@(21,15)。
- **本次重打关键经验**：
  1. **Elixir 比 Ninis's Grace 实用**（后者 Nils 用不了）；39HP 的 Oswin 能硬吃 Boss 2-3 下，每回合反击 11。
  2. **别让 Lord 落单在 E14+Boss 的联合射程内**：Hector 26 会被 7+19 秒、Lyn 13 一碰就死；T29 先把 Lyn→(16,7)、Hector→(15,8) 撤出，只留满血 Oswin 顶前。
  3. **先杀 E6**（Hammer 对重甲特效，命中 53% 仍危险）；E6 7HP 时 Oswin 一击 18 秒杀。
  4. **Javelin 射程 2 能反击 Boss 的弓（贴脸反 11）**——Boss 主动贴上来反而每回合送 11 反伤。
  5. 命中波动：80% 也会 miss（T31 Oswin 就 miss 了）→ 留后手（Lyn 100% 命中收尾）。
  6. Boss 的银斧似乎在 T29 EP 后耗尽（T31 预测只剩 Steel bow 且 Mt/Hit/Crit 全「--」→ 贴身无反击）。
  7. 重打线的存档：052_t28preEP、053_t29、054_t29moved、055_t29nils、056_t29afterE6、057_t30、058_t30preEP、059_t30after、060_t31win（Oswin miss）、**061_t31win2（击杀 Oleg！）**、062_postwin（胜利剧情后）、ch21_r2_010/011/012/013_prep（Ch21 剧情推进）、**ch21_r2_014_prep（Ch21 准备画面）**。


## R1353 第21章重打（Round 84/256）：★第21章 Kinship's Bond（Defend Nils）**CLEARED**！T1→T11，0 永久阵亡（9 人上阵 + Merlinus 全存活、Isadora 也活下来了）
- **准备**：`ch21_r2_014_prep.sav`（8/8 部署：Eliwood/Hector/Lyn/Oswin/Sain/Kent/Wil/Nils）→ START「Fight!」→ T1 `ch21_r2_015_t1.sav`。
  - T1 我方：Eli 20/20@(11,2)、Hector 26/26@(9,1)、Lyn 30/30@(11,1)、Oswin 39/39@(12,1)（Javelin 9/Elixir 1）、Sain 24@(9,2)、Kent 25@(10,2)、Wil 28@(13,2)、**Nils 14/14@(10,3)（我方单位！）**、Merlinus 22@(8,2)；敌 14：Boss Eubans 38@(10,21) 等。
- **★工具/操作教训（本轮踩坑）**：
  1. Ch.21 的 L 键循环槽位：0 Eli、1 Hector、2 Lyn、3 Oswin、4 Sain、5 Kent、6 Wil、7 Nils、8 Merlinus、**22 Isadora**（自动加入的蓝军，可控）。旧 tctl 名字表不适用。
  2. OCR 名字会糊：Nils→「Ninian/Ninio.n」、Isadora→「lso.dora.」、Lyn 名字有时整个缺失（只剩 HP30/30）。select 需模糊匹配 + HP 回退 + 黑名单 token（**HUD 的「Defend Nils」含 'nils'** 会误配 Nils！）。
  3. **选中单位时 HUD 会隐藏（map_hud=False）**：clean() 必须先看选中 flag（bit0 且非 0x66）→ 按 B 取消；不能因 hud False 就按 A（否则打开动作菜单把状态搞乱）。本轮前半段大量失败都源于此。
  4. 攻击菜单 index 按 OCR token 找（menu_options 有时漏项，如 Take/Attack）。
- **T1**：Nils→(11,0)（(10,1) 走不到）；Oswin→(10,3)；Hector→(11,3)；Kent→(12,2)；Wil→(10,2)；Eli/Lyn/Sain 待命；End → T2：敌推进（E1 24@(10,12)、E10 20@(11,12)、E2→(6,14)…）。
- **T2**：全员待命 End → T3：敌推进（E10→(11,8)、E12→(14,8) 等；E1 26@(1,22)/E4 26@(14,22) 似在绕路）。
- **T3**：全员待命 End → EP 出现**增援**（E8/E10/E14/E15/E16/E17 等，T4 敌 18：E8 21@(9,22)、E10 22@(12,22)、E14/E15 22@(10,22)/(11,22)、E16 20@(18,21)、E17 23@(0,16)…）。
- **T4**：全员待命 End → T5：E2（Merc Poison axe）冲到 (11,4) 剩 11HP；我方全满（Hector 26/26）。
- **T5**：**Oswin 原地 Javelin 打 (11,4) 的 E2 → 20 伤/72% → E2 阵亡**（Oswin 39/39 无伤；E2 无法反击）。End → T6：
  - EP：E3/E4/E6（Merc 等）在攻击后被反击死（敌剩 17）；**Isadora 自动加入**（蓝军 Lv1 28/28@(12,6)，Silver sword 18、Iron sword 16、Short spear 18、0x5a×1）。
  - **发现 E13 = Heath**（Wyvern Rider 18/28HP，Axereaver；Eliwood 可 Talk 说服——Isadora 打他预测 18×2/100 会直接杀死，**不要杀**）。
- **T6**：**Isadora→(11,5)**（旧线同款站位）；其余待命；End → T7：敌群逼近（E14 22@(11,11)、E15 22@(12,11)、E8 21@(12,12)、E10 22@(11,12)、E16 20@(12,10)…），Isadora 28/28 无伤。
- **T7**：全员待命 End → T8：敌群到楼梯口：E14 22@(11,7)、E15 22@(11,8)、E1 26@(10,8)、E8 21@(12,8)、E10 22@(11,9)、E11 24@(6,8)；Isadora 28/28 无伤。
- **T8**：**Isadora 撤回房间 →(12,1)**（穿过 (11,4)/(11,3)Hector/(11,2)Eli/(11,1)Lyn；成功）；End → T9：**Hector 21/26（-5）、Oswin 32/39（-7）**；敌 E14 22@(11,4) 贴 Hector、E15 22@(11,5)、E16 12@(11,6)、E11 24@(9,6)。
- **T9**：**Oswin 原地 Javelin 杀 (11,4) E14（12×2/97%，敌不能反击）→ 敌 22→0**；**Isadora→(10,5) 用 Silver sword 杀 (11,5) E15（15×2/92%）→ 敌阵亡**（Isadora 28 无伤，E15 反击 55% miss）；其余待命；End → T10：**Hector 20/26**、Isadora 28/28；E11 5@(11,4)（被 Oswin 打剩 5）、E16 12@(11,5)、Heath 18@(12,6)。
- **T10**：**Oswin 原地 Javelin 打 (11,4) E11（19 伤/91%）→ E11 24→5HP**；**Isadora 原地 Silver sword 杀 (11,5) E16（12×2/93%）→ 敌阵亡**；Hector 对 E11 菜单里未出现 Attack（OCR 漏/或未判定相邻）→ 未攻击；其余待命 End → T11：**Isadora 被集火 28→7HP（重伤存活）**；E2 20@(12,6)、Heath 18@(11,6)、E11 5@(9,6)。
- **T11（HUD「Last Turn」）**：**Isadora 撤回房间 →(12,1)**（7/28）；全员待命 → End → EP 全员存活 → **第21章 CLEARED**！（enemies=[]；章末存档菜单「Ch.21: Kinship's Bond 75:40.18」）
- **结果（ch21-restart-02 通关）**：**0 永久阵亡**——Eliwood Lv3 20/20、Hector Lv8 26/26、Lyn Lv20 30/30、Oswin Lv20 39/39、Sain Lv9 24/24、Kent Lv9 25/25、Wil Lv10 28/28、Nils Lv1 14/14、**Isadora Lv1 28/28（这次活下来了！）**、Merlinus Lv10 23/23（未上阵）。旧线 ch21-restart-01 阵亡 Isadora+Heath → 作废。
- **章末剧情**：Leila 报告/Nergal 与龙/Hector 与 Uther/Mark 与 Ninian → Ch.22「The Nabata Desert」开场（酷热、Nils 中暑、Pent/Louise/Athos/Hawkeye、Paul & Jasmine 强盗）→ **Ch.22 Preparations**。
- **Ch.22 重打准备（ch22-restart-02；存档 ch22_r2_001_prep.sav）**：
  - 「Chapter22 / Preparations / Defeat enemy / Pick 0 more units **9/9**」：Eliwood Lv3 20/20@(19,4)（Rapier29/Mine1）、Hector Lv8 26/26@(19,1)（Iron axe 18）、Lyn Lv20 30/30@(18,2)（Iron sword 31 等）、**Oswin Lv20 39/39@(17,3)（Thunder 35、Elixir 1；Javelin 已耗尽！）**、Sain Lv9 24/24@(19,3)（空手）、Kent Lv9 25/25@(20,3)、Wil Lv10 28/28@(18,4)、Nils Lv1 14/14@(18,5)、**Isadora Lv1 28/28@(20,5)**（Iron sword 16、Silver sword 18、0x5a×1）；**Merlinus Lv10 23/23 未上阵**（flag 0x9）。
  - 敌 20（E0–E19）：E0 47@(6,2) cls72 lv8（0x24×20）、E1 46@(11,6) cls72 lv9（0x20×30/0x28×20/0x67×1）、E2 21@(0,13)、E3 26@(6,6)、E4 24@(4,10)、E5 20@(1,1)、E6 22@(13,1)、E7 26@(14,1)、E8 24@(15,8)、E9 24@(13,2)、E10 24@(7,12)、E11 24@(9,6)、E12 22@(8,5)、E13 20@(9,14)、E14 21@(11,8)、E15 24@(10,12)、E16 20@(9,1)、E17 21@(14,14)、E18 21@(13,10)、E19 20@(0,9)。


## R1354 第22章重打（Round 85/256）：Ch.22 The Nabata / Living Legend T1→T3：Left 20→10；T2 杀 E6/E7、救下 Nils 与 Eli
- **任务/机制（实测）**：HUD「Defeat enemy / Left 20」→ **全歼 20 敌**（每死 1 敌 Left 减 1）。**T1 EP 里 NPC 友军（Pent 一行）击杀了 7 名敌人**（E4/E11/E12/E13/E14/E15/E18 → 死位坐标 (5,9)/(9,8)/(8,9)/(9,12)/(10,9)/(9,12)/(11,10)），T2 起点 HUD **Left 13**。
- **我方 T1 初始（9/9+Merlinus）**：Eli 20/20@(19,4)、Hector 26/26@(19,1)、Lyn 30/30@(18,2)、Oswin 39/39@(17,3)（**无可用武器：只剩 Thunder 35 + Elixir 1；Javelin 已耗尽**）、Sain 24/24@(19,3)（空手）、Kent 25/25@(20,3)、Wil 28/28@(18,4)、Nils 14/14@(18,5)、Isadora 28/28@(20,5)、Merlinus 23/23@(21,2)。
- **敌 20（T1）**：E0 47@(6,2) cls72 lv8、E1 46@(11,6) cls72 lv9（疑双 Boss）、E2 21@(0,13)、E3 26@(6,6)、E4 24@(4,10)、E5 20@(1,1)、E6 22@(13,1)、E7 26@(14,1)、E8 24@(15,8)、E9 24@(13,2)、E10 24@(7,12)、E11 24@(9,6)、E12 22@(8,5)、E13 20@(9,14)、E14 21@(11,8)、E15 24@(10,12)、E16 20@(9,1)、E17 21@(14,14)、E18 21@(13,10)、E19 20@(0,9)。
- **敌 AI（T1→T2）**：Near 组 E6 (13,1)→(16,5)、E7 (14,1)→(17,5)、E9 (13,2)→(17,2)、E8 (15,8)→(18,8)、E16 (9,1)→(14,1)、E17 (14,14)→(14,9) 主动逼近；E0/E1/E3 原地不动（守备）；E5 游走 (6,1)→(6,1)→…；后方法师/弓手缓慢移动。
- **T2（`ch22_r2_003_t2.sav`）**：
  - **Sain→(18,6) Rescue Nils**（Nils 被背，脱离目标；Sain 得按 A 确认残留 Wait 菜单，flag 0x51→0x52）。**Drop 光标默认位置不熟（试 Up 曾把 Nils 落在 (18,7)）——本轮 T3 已回载 T3 起点，未用 Drop。**
  - **Lyn→(16,4) Attack E6**：预测 12×2、命中 100%（E6 不能反击）→ **E6 阵亡**（E6 是 Steel bow Bandit 22HP）。
  - **Wil（18,4）射 E7（17,5）**：11 伤/74%。
  - **Eli→(17,4) Attack E7**：Rapier 13 伤/91%（E7 反击 11/62%）→ E7 26→13（Eli 被打 11 → **20→9** 并 **升级 Lv4 HP 21**）。
  - **Isadora→(17,6) Attack E7**：Silver sword 13×2/90% → **E7 阵亡**；**Left 11**。
  - **Oswin Rescue Eli**（Eli 9/21 被背起；Oswin 0x12、Eli 0x23）——因 E8/E9/E16/E17 任一都能在 EP 杀掉 9HP 的 Eli。
  - 其余（Hector）待命；**Kent→(18,7) 移动失败**（pos 仍 (20,3)）。
  - **T2 EP**：敌 E8→(19,7)、E9→(20,2)、E16→(17,1)、E17→(17,7)；**Sain 24→5（被集火 -19）**、**Hector 26→13**；其余无伤。T3 起点 HUD **Left 10**（E2 也变了：26@(2,15)；E4 26@(0,4) 出现——疑为增援/占位）。
- **T3 起点（`ch22_r2_004_t3.sav`，clean）**：Eli 9/21 被 Oswin 背（0x21/0x10）；Hector 13/26@(19,1)；Lyn 30@(16,4)；Oswin 39/39@(17,3)（背 Eli）；Sain 5/24@(18,6)（背 Nils）；Nils 14/14@(18,6)（0x21）；Kent 25@(20,3)；Wil 28@(18,4)；Isadora 28@(17,6)；Merlinus 23@(21,2)。敌 10：E0 47@(6,2)、E1 46@(11,6)、E2 26@(2,15)、E3 26@(6,6)、E4 26@(0,4)、E5 20@(5,5)、**E8 24@(19,7)、E9 14@(20,2)、E16 20@(17,1)、E17 21@(17,7)**。
- **T3 威胁分析（下轮用）**：**E8（19,7 钢弓）、E9（20,2 Steel lance）、E16（17,1 Thunder）、E17（17,7 Thunder）四者都能在本 EP 杀死 5HP 的 Sain**（E8 6 伤≥5、E9 11、E16 10、E17 10）。可选：① 杀掉 E8/E9/E17/E16（Isadora 可杀 E8(22×2/96%)或 E9(13×2/92%)；Lyn 可杀 E17(16×2)或 E16(16×2，从 (17,2))；Kent 15/E16 76%、Wil 16/E16、Hector 13/E16 但会吃 10 反伤）；② **Nils 已自由？否——Nils 被 Sain 背着**：得先 Drop/Dance 才可再动（Drop 光标坑待解）；③ 或让 Sain 带 Nils 逃到远处（如 (13,6)/(14,5)，需离 E9/E5/E1 足够远）；④ 挨打可接受 1 阵亡但尽量 0。
- **新工具坑**：Ch.22 槽位 Isadora=**slot 8**、Merlinus=**slot 9**（不是 Ch.21 的 22/8）；St. 见 t85lib NAMES 已更新。


## R1355 第22章重打（Round 86/256）：★发现「NPC Pent 阵亡 = GAME OVER」；Sain 阵亡（1/1 名额用满）；T4 重排 → T5b（Left 5）
- **T3（004_t3 → 005_t4）**：
  - **Isadora→(19,2) 杀 E9**（13×2/92%，被反 12 → 16/28）；**Lyn→(16,7) 杀 E17**（16×2；被反 10 → 20/30）；**Kent→(17,2) 打 E16**（15 伤/76% → 8HP，被反 9 → 16/25）；**Wil→(16,2) 射 E16 → 死**。**Left 10→7**。
  - **Sain 撤退失败**（(13,5)/(13,6)/(12,5)/(14,5) 全走不到——**沙地移动消耗 2/格**，Sain 背着 Nils mov 很短）→ 留在 (18,6) 5HP。**T3 EP：E8（19,7 钢弓）射杀 Sain → Sain 阵亡（flag 0x5；本关 1 阵亡名额用完）；Nils 落在 (18,6) 14/14 存活**。
  - T3 EP：NPC 友军再杀 **E8、E2、E4、E5** → **T4 起点（005_t4）：HUD Left 3**（仅 E0 47@(6,2)、E1 46@(11,6)、E3 26@(6,6)）。
- **T4 首版（待命）→ T5（006_t5）**：Left 5。T4 EP：NPC 把 **Paul（E0）47→13**、杀 E3(6,6)；**增援：E2 26@(4,15)、E3 27@(0,2)、E4 20@(4,2)**。
  - T5 首版（推进：Oswin→(14,4)背Eli、Lyn→(14,7)、Wil→(14,3)、Hector→(15,2)、Nils→(15,5)）→ EP：**GAME OVER**（007_t6 成标题画面，作废）。
- **★★GAME OVER 诊断（重放 T5 EP 逐帧）**：`Pent | Paul | 26 | 13` → 对白「Urrg… Let my guard down…」→ **GAME OVER**。⇒ **NPC 援军 Pent 阵亡 = 直接 GAME OVER**（本关必须保 Pent 存活！）。首次是 Pent 被 Paul 的 0x24（Brave axe 类：二连 10-13×2）反杀 26→0。
- **T4 重排（005_t4preEP → 006_t5b）**：提前把队伍压上：**Isadora→(13,2)、Wil→(12,3)、Oswin（背 Eli）→(13,3)、Lyn→(14,7)、Hector→(15,2)**（Kent→(11,2)/(12,2)/(11,3) 与 Nils→(14,6)/(15,6)/(14,5) 失败：沙地走不到）。
  - T4 EP：**E1=Jasmine 移到 (12,5) 攻击 Wil**（Steel axe 22 伤：**Wil 28→10**；Wil 反击 Steel bow 10 → **Jasmine 46→36**）；Paul 47→13；E3(6,6) 死；增援 E2/E3/E4 同上。
  - → **T5b（`ch22_r2_006_t5b.sav`，HUD Left 5）**：Eli 9/21 被 Oswin 背@(13,3)；Hector 13@(15,2)；Lyn 20@(14,7)；Oswin 39@(13,3)；Kent 16@(17,2)；**Wil 10/28@(12,3)**；Nils 14@(18,6)；**Isadora 16/28@(13,2)**；Merlinus 23@(21,2)。
  - 敌 5：**E0 Paul 13@(6,2)**（0x24×20=Brave axe 类）、**E1 Jasmine 36@(12,5)**（Hand axe）、E2 26@(4,15) cls28、E3 27@(0,2) cls28、**E4 20@(4,2) cls140（Thunder 法师）**。
  - 实测伤害：Jasmine 对 Wil 22（HIT 67）、对 Isadora 15（HIT 33，Isadora 不双击）；Isadora Silver sword 对 Jasmine 19 单伤/85%（HIT）；Lyn/Iron sword 对 E1 约?（T5 时从 (14,7) 走不动）。
- **T5 试验（006_t5bpreEP：Isadora 试 →(7,2) 杀 Paul 失败[沙地走不到，留 (13,2)]；其余待命；End）**：EP 顺序：
  1. **Pent 杀 Paul**（Paul 遗言「I can't believe we lost, Brother… Aaah… It's a tragedy, Jasmine.」；**Pent 被反 20 → 26→6**）；
  2. **Jasmine 杀 Wil**（Steel axe 22 伤 HIT67：10HP Wil 阵亡，遗言「That's it. I'm finished..」）；
  3. **Bandit（27HP，疑 E3@(0,2)）杀 6HP Pent** → 「Urrg.. Let my guard down..」→ **GAME OVER**。
  ⇒ 教训：① **Pent 就算赢了 Paul 也只剩 6HP，随后会被 27HP Bandit 补刀**；② Jasmine 必须处理（否则 Wil 必死：22≥10；本关 1 阵亡名额已被 Sain 用掉，不能再死人！）；③ **沙地移动 2/格**——我方推进/撤退都要提前算。
- **下轮思路（从 `ch22_r2_006_t5b.sav` 或更早回载）**：
  a) **救 Wil**：让 Wil 远离 Jasmine（沙地走 2 格）或 **让 Isadora/Oswin Rescue Wil**（Isadora 在 (13,2)；Wil (12,3) 不相邻；可先让 Isadora→(12,4) 再下回合 Rescue？）；或直接干掉 Jasmine（36HP：Isadora 19 + Lyn? + Hector? 沙地难凑）。
  b) **保 Pent**：要么我们（或 RNG）让 Pent 不挨 Paul 的 Brave axe；要么在 T5 干掉 Paul 周边 Bandit（E3 27@(0,2)、E4 20@(4,2)、E2 26@(4,15)）——太远；或者回载 T3/T4 调 RNG/位置，使 T4 EP 后 Paul 直接死/不反击（Paul 若死，NPC 继续打 Bandit，Pent 仍需 6HP+不被 Bandit 摸到）；也试试 **Talk（Eliwood 对 Pent？）** 或让 Pent 被 NPC 同伴（Hawkeye/Louise）挡住。
  c) 若无法保 Pent：需从更早（T3 或 T4）重排大量 RNG；注意 Pent 是「蓝发紫袍」那位。


## R1356 第22章重打（Round 87/256）：★★ 第22章 The Nabata / Living Legend **CLEARED**！T1→T6（Left 20→0），仅 1 阵亡（Sain）；Pent 存活、Wil 存活
- **起点**：`ch22_r2_006_t5b.sav`（T5b，Left 5：Paul 13@(6,2)、Jasmine 36@(12,5)、E2 26@(4,15)、E3 27@(0,2)、E4 20@(4,2)；我方 Eli 9 被 Oswin 背@(13,3)、Hector 13@(15,2)、Lyn 20@(14,7)、Kent 16@(17,2)、Wil 10@(12,3)、Isadora 16@(13,2)、Nils 14@(18,6)、Merlinus 23）。
- **★通关走法（Variant B：只让 Isadora 出手、Wil 待命）**：
  1. **Isadora (13,2)→(12,4) Attack Jasmine**：Silver sword 19 伤/85%（Jasmine 36HP vs Isadora 16HP；Jasmine 反击 Hand axe 15 伤/33%）→ **Jasmine 36→17**；Isadora **升级 Lv2（16/29）**（反击未命中）。
  2. **Wil 原地待命（不攻击）**；Hector/Lyn/Oswin/Kent/Nils 待命；End。
  3. **T5 EP（重放记录）**：① `Pent | Paul | 26 | 13` → `Pent | Paul | 26` → Paul 遗言「I can't believe we lost, Brother… It's a tragedy, Jasmine.」→ **Paul 阵亡，Pent 26HP 未受伤**（Paul 的 Brave axe 未造成伤害）；
     ② `Isadora | Jasmine | 16 | 12` → **Jasmine 攻击 Isadora 被 Silver sword 反击 → Jasmine 阵亡**（遗言「I got hit, but it feels gooood... These people are too strong, Paul.」）；
     ③ `Pent | Bandit | 26 | 27` → … → **Pent 存活**（被 Bandit 打伤：26→12 左右，但没死）；NPC 同伴与反击清掉其余 Bandit（E2/E3/E4）；
     ④ **enemies=[] → Left 0 → 第22章 CLEARED**！（Player Phase → 剧情：Pent「That's about it, eh? Say, Eliwood?」→ Hawkeye「I'm Hawkeye, defender of this desert.」→「The master is waiting. Follow me.」→ Archsage **Athos** 长对白：Scouring/八神将/Nergal/Shrine of Seals/Hawkeye 加入/Pent & Louise 加入 → Pherae 场景（母亲）→ 待续）。
- **结果**：**Sain 阵亡（T3 EP，1/1 规则内）**；其余 9 人存活：Eliwood Lv4 9/21（被 Oswin 背）、Hector Lv8 13/26、Lyn Lv20 20/30、Oswin Lv20 39/39（无枪）、Kent Lv9 16/25、**Wil Lv10 10/28**、Nils Lv1 14/14、**Isadora Lv2 16/29**、Merlinus Lv11 23/24。**NPC：Pent 存活（26→12）、Hawkeye/Pent/Louise 加入剧情**。
- **★关键教训（RNG 与玩家阶段行动）**：
  - 同一存档（006_t5b）下试了两条 T5 线：
    - **Variant A**：Isadora→(12,4) 攻 Jasmine + **Wil→(13,4) 射 Jasmine**：Wil 命中/被反击：Jasmine 死后 Wil 被反 10 伤→10HP Wil 阵亡（遗言「That's it. I'm finished..」）；同样清关（enemies=[]、Pent 26 存活）但 **2 阵亡（Sain+Wil）→ 不合规**。
    - **Variant B**：只 Isadora 攻击，**Wil 待命** → 全部存活（Wil 10/28）✓ 采用。
    → **FE7 RNG 序列：玩家阶段的战斗/行动会改变随后的 NPC 与敌方阶段结果**；重载同一存档 = 同一起点，改行动即可改 RNG 走向（上轮 T5 试验线是 Pent 被 Paul 反 20 后 6HP 被 Bandit 杀 → GAME OVER；本轮只多了一次 Isadora 战斗就把 Paul 的命中/伤害「转」掉了）。
  - **不要在同一回合对已残血（10HP）的弓手做会被反击的攻击**：Wil 射 Jasmine（Hand axe range2 会反击 10 伤）→ 直接阵亡；让坦克/医生位先手（Isadora 16HP 有 Silver sword 反击杀）。
  - 沙地移动 2/格 → 灵活反应空间小；提前 1-2 回合布阵很重要（T4 重排仍是关键）。
- **存档链**：006_t5b（T5b）→ 006_t5bB_preEP（T5 出手后 EP 前）→ 007_t6B（T5 EP 清关后/剧情）→ ch22_r2_030/031/032_story → ch23_r2_001_prep（story/后续）。


## R1357 第23章重打（Round 88/256）：Ch.23 Four-Fanged Offense（Defeat Lloyd）开始——准备画面 9/9（+Hawkeye 50HP）
- **剧情衔接**：Ch.22 通关（1 阵亡 Sain）→ Hawkeye 引见 Athos（Scouring/八神将/Nergal/Shrine of Seals；Athos 给 Mark「Afa's Drops」= Eliwood 物品 0x88×1）→ Hawkeye/Pent/Louise 随行 → Pent&Louise 去 Bern 打探 Shrine of Seals（Heaven Seal 交 Hawkeye）→ Pherae 母亲场景 → Ch.23 开场（Biran；Nino/Lloyd/Linus「Four Fangs」；Linus 被派去报信，Lloyd 迎战）→ **Chapter23 / Preparations / Defeat Lloyd / Pick 0 more units 9/9**。
- **Ch.23 我方（全部满血；存档 `ch23_r2_002_prep.sav`）**：
  - P0 **Eliwood Lv4 21/21**@(2,22)（Rapier 28、Mine 1、**Afa's Drops 1（0x88）**）
  - P1 Hector Lv8 26/26@(2,20)（Iron axe 18）
  - P2 Lyn Lv20 30/30@(1,21)（Iron sword 26、Red gem1、Horseslayer16、Longbow20、Orion's Bolt1）
  - P3 Oswin Lv20 39/39@(3,21)（Thunder 35、Elixir 1 —— **仍无可用枪**）
  - P4 **Kent** Lv9 25/25@(4,21)（Steel sword18、Armorslayer14、Silver bow20、Red gem1、Antitoxin2）
  - P5 **Wil** Lv10 28/28@(0,22)（Steel bow26、Iron bow25、Torch5、0x69×1）
  - P6 **Nils** Lv1 14/14@(3,22)（Ninis's Grace15、Pure water2）
  - P7 **Isadora** Lv2 29/29@(5,22)（Iron sword11、Silver sword18、0x5a×1）
  - P8 **Hawkeye** Lv4 **50/50**@(1,23)（0x24×20 —— 新加入；Berserker 类 cls104）
  - 未上阵：Merlinus Lv11 24/24（flag 0x9）；Sain 在名单中 flag 0xd（已阵亡）；Pent（P21 cls68 Lv3 36HP flag 0x9）等在名单。
  - **★槽位变化**：Sain 死亡后槽位前移：4=Kent、5=Wil、6=Nils、7=Isadora、8=Hawkeye（t85lib 按名字匹配无碍，SLOTS 0-9 覆盖）。
- **敌 18（准备画面扫描）**：
  - **E0 41@(7,3) cls76 lv12（0x4×20）＝ Lloyd（Boss，「Defeat Lloyd」目标）**
  - E1 29@(7,10) cls84 lv15（0x3×30=Steel sword）、E3 26@(6,12) cls84 lv10、E4 25@(8,12) cls84 lv10（0x1×46）
  - E2 30@(16,20) cls148 lv7（0x2e×20、0x65×1）
  - E5 25@(15,7) cls60 lv15（0x3f×30）、E6 23@(3,16) cls60 lv10、E10 23@(5,16) cls60 lv10（0x3e×35）
  - E7 22@(6,4) cls164 lv10（0xe×18、0x75×1）、E8 22@(8,4) cls164 lv10（0x6×25）、E17 22@(13,9) cls164 lv9、E14 22@(18,3) cls164 lv10（0x12×15）、E15 22@(16,3) cls164 lv10（0x12×15）
  - E9 23@(15,12) cls156 lv10（0x16×30）
  - E11 27@(2,4) cls28 lv9、E12 26@(1,5) cls28 lv9（0x14×45）、E13 27@(2,6) cls28 lv9
  - E16 23@(10,1) cls236 lv9（0x2d×30 弓）
  - 我方初始位置在左下角 (0-5,20-23)；敌分布于 (1-18, 1-20)。
- **下轮**：按 START（Fight!）进 T1 并保存 `ch23_r2_003_t1.sav`；目标 **击杀 Lloyd（41HP@(7,3)）**；注意 E1（Lv15 Swordmaster 29HP）威胁大；Hawkeye 50HP 是主坦；Oswin 无枪只能当肉盾；留意商店/宝箱（Oswin 补枪）。

- **T1→T2（`ch23_r2_004_t2.sav`）**：START 后「Merlinus became level 11!」→ T1 地图（HUD「Eliwood | Defeat Lloyd | HP21/21 | Plain」；我方起始左下 (0-5,20-23)；敌 18 与准备画面一致）。
  - **★操作教训**：本关移动后用「按 OCR token index 按 Down 数」找 Wait 的旧方法失灵（OCR 夹杂垃圾 token → 按错项，误开 Item/Trade/Rescue/Dance；失败重试后又把已移动单位 revert 回原位）：结果只有 Hawkeye(3,19)、Oswin(4,19)、Lyn(1,18)、Hector(4,18) 成功 Wait；Kent、Eli、Wil、Isadora、Nils 均被退回原位未动。→ 改用 **Up 键（FE7 菜单循环：Up 从首项绕到末项 Wait）→ A** 并校验 flag 0x40（已写入 t85lib.choose_wait_verify）。
  - **T1 EP**：敌方主动推进：**E6（cls60 mage 类）(3,16)→(4,16)**、**E10（cls60）(5,16)→(5,17)**、**E3 →(5,15)**、**E4 →(6,14)**、**E2 30@(16,20)→(16,19)**；其余 E0/E1/E5/E7/E8/E11-E17 未动（守备）；**E9 23@(15,12) 消失**（原因不明，疑被 NPC/事件清除——待查）。**Hector 被魔法打 17 伤：26→9**（⚠ 危险）。
  - **T2 起点（`ch23_r2_004_t2.sav`）**：Eli 21/21@(2,22)；**Hector 9/26@(4,18)**；Lyn 30@(1,18)；Oswin 39@(4,19)；Kent 25@(4,21)；Wil 28@(0,22)；Nils 14@(3,22)；Isadora 29@(5,22)；**Hawkeye 50/50@(3,19)**；Merlinus 24@(7,24)。敌 17：E0 41@(7,3)、E1 29@(7,10)、**E2 30@(16,19)、E3 26@(5,15)、E4 25@(6,14)、E6 23@(4,16)、E10 23@(5,17)**、E5 25@(15,7)、E7 22@(6,4)、E8 22@(8,4)、E11 27@(2,4)、E12 26@(1,5)、E13 27@(2,6)、E14 22@(18,3)、E15 22@(16,3)、E16 23@(10,1)、E17 22@(13,9)。
  - **下轮 T2**：Hector 9HP 须退后/保护；E6/E10 像法师（0x3f 30 发/0x3e 35 发，射程 2，打 Hector 17 伤），E3/E4 剑士、E2 独立一队；用 Hawkeye(50)/Oswin(39)/Isadora(29)/Kent(25)/Lyn(30)/Wil 迎击；目标仍是击杀 Lloyd 41@(7,3)（是否需全灭待实测）。


## R1358 第23章重打（Round 89/256）：Ch.23 T2→T3b：Isadora/Lyn/Hawkeye 击杀 E10/E6 两法师；T2 EP 反击清掉 E3/E4/E2；0 新阵亡
- **T2 首版（作废：`ch23_r2_005_t3.sav`）**：Isadora→(5,16) 杀 Lightning 法师 ✓、Lyn→(4,17) 杀 Shine 法师 ✓、Hawkeye→(4,15) 打 E3（77% 命中 miss，Hawkeye 47/50）、Hector→(2,20)、**Kent→(5,17)**、Wil→(2,19)…；处理 Nils 时「Up+A」实际已让 Nils 待命 → **全员行动完 → EP 自动开始**！脚本误判 flag 0x0 为失败、继续 B/重试/存 preEP/do_end，混在 EP 中；**Kent（25HP@(5,17)）被 E3 等打死（0/26, flag 0x5）→ 本章 2 阵亡不合规 → 作废**。
- **★关键机制/教训**：
  1. **所有可行动单位都待命后，玩家阶段会立刻自动结束进入 EP**（Merlinus 不阻止自动结束）。所以最后一名单位（如 Nils）的 Wait 要留到最后、**在它之前先存 preEP**；按下后直接交给 advance()，不要再做 flag 校验/重试/clean。
  2. 残血/脆皮（Kent 25HP、Hector 9HP）不要放在敌剑士（E3 26@(5,15) Steel sword、E4 25@(6,14)）的触手范围；Kent 在 (5,17) 被 E3 秒逼到死。
  3. `Up` 绕到末项 Wait 在单位菜单可用（Nils 菜单 ['Dance','Item','Trade','Wait'] 实测：Up+A → 待命 → 自动 EP）。
- **T2 修正版（`ch23_r2_004_t2b_preEP.sav` → `ch23_r2_005_t3b.sav`，采用）**：
  - Isadora (5,22)→(5,16) 用 Silver sword 打 **Black Fang Lightning** 法师：预测 21×2、命中 100%（敌 23HP；反击 1 伤/63%）→ **击杀**；Isadora 升 **Lv3 29/30**（无伤）。
  - Lyn (1,18)→(4,17) 用 Iron sword 打 **Black Fang Shine** 法师：15×2、命中 100%（敌 23HP；反击 7 伤/41%）→ **击杀**；Lyn 30。
  - Hawkeye (3,19)→(4,15) 用 Killer axe 打 E3（Black Fang Steel sword 26HP）：预测 23×2、命中 77%、暴击 52%；**77% miss**，被 E3 反击 3 伤（47/50）；E3 剩 26。
  - Hector→(2,20) 退后（9/26）；Wil→(2,19)；Oswin、Eliwood、**Kent 留 (4,21)** 待命；**Nils 最后**（Up+A→待命→自动 EP）。
  - **T2 EP**：E3（26HP）与 E4（25HP）冲到前排攻击 → 被 **Isadora/Lyn/Hawkeye** 反击死（E3/E4 死；E2 30HP 也死——疑被 NPC/反击；Isadora 29→**17/30**（吃了一下 12）；Hawkeye 47；其他人无伤）；**E5 25@(15,7)→(16,11) 剩 4HP**（不知被谁打残/位置异常）；E6/E10 已死（我方 T2 击杀）→ **T3b 起点（`ch23_r2_005_t3b.sav`）：敌 12**。
  - **T3b 我方**：Eli 21/21@(2,22)、Hector 9/26@(2,20)、Lyn 30@(4,17)、Oswin 39@(4,19)、Kent 25@(4,21)、Wil 28@(2,19)、Nils 14/14@(3,22)、**Isadora 17/30@(5,16)**、**Hawkeye 47/50@(4,15)**、Merlinus 24@(7,24)。
  - **T3b 敌 12**：E0 Lloyd 41@(7,3)、**E1 29@(7,10)**、E5 4@(16,11)、E7 22@(6,4)、E8 22@(8,4)、E11 27@(2,4)、E12 26@(1,5)、E13 27@(2,6)、E14 22@(18,3)、E15 22@(16,3)、E16 23@(10,1)、E17 22@(13,9)。
  - 下轮 T3b：前排 Isadora 17、Hawkeye 47、Lyn 30、Oswin 39（无枪）；E1 29@(7,10) Lv15 将靠近；目标仍是击杀 Lloyd 41@(7,3)；0 新阵亡（Ch.23 尚无阵亡）。


## R1359 第23章重打（Round 90/256）：T3→T9b（多波增援）；T8 首版 GAME OVER（Hector 被后排法师杀）；确认 Lloyd 可攻击但极危险（T10 试打 Hawkeye 阵亡→回载）
- **T3→T4**：Hawkeye→(6,12) 等待；EP：E1 (7,10)→(7,12) 攻击 Hawkeye（47→43），被反击 → E1 29→**8HP**；同时新敌 **E2 27@(8,5)**、**E3 23@(7,5)**（cls164、Slim sword）出现，原 E5（4HP@(16,11)）消失。
- **T4（`ch23_r2_006_t4.sav`→`..._t4mid/t4preEP`）**：Isadora (5,16)→**(7,14)** 用 **Short spear（射程2，不被反击）** 打 E1：伤害 20、命中 91%、暴击 7% → 击杀；Isadora 升 **Lv4 17/31**。Hawkeye→(6,11)、Lyn→(6,15)、Oswin→(5,17)、Kent→(4,19)；Wil 的 L 循环选人失败（OCR 找不到名字）→ 略过。EP：E2→(7,9)、E3→(7,8)；E16 (10,1)→(11,1)；**新法师 E1 23@(7,16)** 出现在我方身后！
- **T5**：Lyn→(7,15) 用 Iron sword 打后排 mage E1@(7,16)（Shine；FC 13×2、100%）→ **击杀**。Hawkeye→(7,10) 打 E2（27HP Slim sword）：FC 24 伤/54%/暴击52% → **未命中**。Isadora→(6,14)。EP：E2→(6,13) 打 Isadora（-3 → 14/31），被 Short spear 反击 → **E2 27→6**；E3→(6,10) 打 Hawkeye（0/1×2），被反击 → **E3 死**（Hawkeye 43→41）。
- **T6**：Isadora (6,14)**原地**用 Silver sword 击杀 6HP 的 E2@(6,13) ✓。Hawkeye 想打 E3 但已死（(7,9)/(7,7)/(8,8) 均无 Attack）→ 退回 (7,10) 未行动。Lyn→(6,12)、Oswin→(6,16)、Kent→(5,17)。EP：E1 27@(4,0)（cls192、Iron axe）→(5,2)；**新 E2 22@(10,6)（Iron sword）与 E3 22@(10,5)（Lightning 法师）** 出现。
- **T7（`009_t7.sav`→`010_t8.sav`）**：Hawkeye→(8,6)、Lyn→(7,8)、Isadora→(6,13)、Oswin→(6,14)、Kent→(7,14)。**EP 大变动**：
  - **Hawkeye 41→33、升 Lv5**（EP 中至少击杀一敌），侧后大乱：**E7(6,4)/E8(8,4)/E11(2,4)/E12(1,5) 消失**；出现 **E4 22@(7,5)（Steel sword）、E2 25@(8,5) Lv15（Slim sword）**；
  - **E13 27@(2,6)→15HP@(6,8)**（cls28、Steel lance）并攻击 Lyn（未命中；Lyn 反击 12）；
  - **★左侧后排出现 E5 23@(0,15)（Lightning 法师）与 E6 22@(0,16)（Steel sword）**——增援从左边来包抄。
- **★谜之现象（Attack 菜单缺失）**：T7 时 Hawkeye 站 **(8,5)**（与 “E8 22@(8,4)” 相邻）菜单只有 Item/Wait，**没有 Attack**；T8 时 Isadora 能走到 **(1,15)**、**(2,15)**（(2,15) 是民家，菜单有 Visit），紧邻 **E5(0,15)**、或距 E5 两格（Short spear 射程 2）却同样**没有 Attack**。但 E5/E6 在 EP 确实会行动并杀人。→ 推测：这类“侧后增援”在玩家阶段不可被攻击（EP 才激活/正式上场），或存在未明状态位（敌方记录 offset 0x0E：新出现/刚移动过的多为 0x40，但这不能完整解释，E13 是 0x00 仍会攻击）。
- **★T8 首版 = GAME OVER（作废）**：T8 站 T7 的位置：Lyn 原地打 E13（15HP）→**只打掉 12 伤剩 3HP**；Hawkeye→(8,4) 打 E1（27HP cls192 Iron axe）：26×2、86%、暴击52% → **击杀**（Hawkeye 33/50 未伤）；Oswin→(5,16)、Kent→(5,17)。**EP：后方 E5 法师 (0,15)→(0,20)，Lightning 打 9HP 的 Hector (2,20) 17 伤 → Hector 0/26 阵亡 → 立刻 GAME OVER（GBA 重启回标题/“2004 Nintendo Presents”）**。同 EP：Lyn 17/30（被 E13/E2 打 13）、E4 被反击死、E2 1HP@(7,7)、E13 死、E3 22@(9,8)。→ **教训：在 FE7 艾利乌德篇 Hector 阵亡 = GAME OVER；9HP 的 Hector 必须待在 E5 法师（mov 5 + 射程 2 = 7 格威胁）够不到的格子**。
- **T8 重打（`010_t8b...`/`011_t9b.sav` 采用）**：同样先杀 E13（剩3HP）与 E1（Hawkeye→(8,4) 击杀）；**Hector→(2,21)**（距 E5 ≥8 格，安全）、**Wil→(4,20)**（距 E5 9 格/E6 8 格）；Isadora/Oswin/Kent 原地待命。EP：**E5 法师→(4,14) 打 Oswin（-2 → 37/39）**、**E6→(4,17)**；E13 攻 Lyn（Lyn 30→23，被反击死）；E2 攻击后剩 1HP@(7,7)。**全员存活 ✓**。
  - **T9b 起点（`ch23_r2_011_t9b.sav`，敌 10）**：Eliwood 21/21@(2,22)；Hector 9/26@(2,21)；Lyn 23/30@(7,8)；Oswin 37/39@(6,14)；Kent 25/25@(7,14)；Wil 28/28@(4,20)；Nils 14/14@(3,22)；Isadora 14/31@(6,13)；Hawkeye Lv5 33/50@(8,4)；Merlinus 24/24@(7,24)。
  - 敌 10：**E0 Lloyd 41@(7,3)**、E1 23@(10,6) cls164、E2 1@(7,7)、E3 22@(9,8) 法师、E4 23@(10,5) 法师、E5 23@(4,14) 法师、E6 22@(4,17)、E14 22@(18,3)、E15 **1@(16,3)**（莫名 1HP）、E16 23@(11,1) 弓。
- **T9b 行动（`011_t9b_preEP.sav`）**：Lyn 原地击杀 1HP E2 ✓；**Isadora→(5,14) 不可达**（停在 (6,13) 未行动）；Kent→(5,17) 打 E6：Steel sword 12 伤 → **E6 22→10**，Kent 被反 8（25→17）→ 升 Lv10 17/26；Wil→(4,19) 探测 E6（Steel bow 15 伤/71%）未确认；**Hawkeye→(8,3) 探测 Lloyd FC**：见下。
- **★★Lloyd 情报（关键！）**：Hawkeye 站 **(8,3)** 时菜单有 Attack，目标是 **Lloyd（41HP、Silver sword）**：预测 **Lloyd 伤害 18×2、命中 100、暴击 8；Hawkeye 伤害 21（Killer axe）、命中 31%、暴击 36**。
  - → Lloyd **可被攻击**（之前 (7,4) 只是自动选中了 E4）。
  - Hawkeye 没有出手（探测后 B 掉；改 move_wait 到 (8,3) 待命）。
  - **T9b EP：Lloyd 主动攻击相邻的 Hawkeye (8,3)**：18×2 → **Hawkeye 33→0 阵亡（flag 0x5）**；Hawkeye 的 31% 反击命中一次 → **Lloyd 41→20**。同 EP：Nils 14→4（E6 10HP@(3,21) 打 Nils 10 伤）、Lyn 23→14、Kent 17→12；E5→(4,16)；E1/E14 消失；E15 1@(12,2)；E16 未动。
  - **T10 试打（`ch23_r2_012_t10.sav`，作废）**：Hawkeye 阵亡（本关第 1 名，但属违规试打，**已决定回载 011_t9b.sav 重打 T9b，不计入永久阵亡**）。
  - **★教训**：**绝不要在 EP 结束时让任何单位（含 Hawkeye）留在 Lloyd 相邻格**——Lloyd 的反击/主动攻击是 18×2=36 伤害、近 100% 命中，可秒杀 33HP 的 Hawkeye；要打 Lloyd 必须用 **2 格射程（Isadora Short spear / Wil Steel bow）**，Lloyd（Silver sword 射程 1）不能反击；或先让单位满血（≥37HP，如 Hawkeye 吃 Oswin 的 Elixir 到 50）再贴身。


## R1360 第23章重打（Round 89/256）：T9b 重打→T12 **★第23章 Four-Fanged Offense CLEARED（0 阵亡、10/10 存活）**——Isadora Short spear 三连击 41→24→7→0 击破 Lloyd
- **T9b 重打（`011_t9b.sav`→`012_t10.sav`）**：Lyn 原地 Iron sword 击杀 1HP E2（15×2/100%）✓；Kent→(5,17) Steel sword 打 E6（22HP）：12 伤 → **E6 10HP**，Kent 被反 8 → 17/26 升 Lv10；**Wil→(4,19) Steel bow 射 E6（15 伤/71%）→ 命中击杀**（Wil 升 Lv11 28/29）；E6 死 → Nils/Hector 安全。Isadora→(7,9)；**Eli→(1,22)、Hector→(2,22)**（距 E5/E6 威胁 ≥7 格）；Oswin/Hawkeye 待命；Nils 最后（自动 EP）。
  - **T9b EP**：Isadora 14→**7/31**（被 E3/E4/E1 围攻）；E3(22@9,8)/E4(23@10,5)/E14 消失；**E1 剩 1HP@(8,9)**；E5→(4,16)；E15 1@(12,2)；E16 未动@(11,1)。→ **T10 敌仅 5**（Lloyd 41、E1 1、E5 23、E15 1、E16 23）。
- **T10（`012_t10.sav`→`012_t10mid.sav`→`013_t11.sav`）**：**Isadora (7,9) 7HP→(7,5)**（2 格射程位），用 **Short spear 打 Lloyd**：预测 **Lloyd 41HP、反击栏 “--”（射程外不能反击）**；Isadora 7HP、17 伤、命中 55%、暴击 0 → **命中 → Lloyd 41→24**；Isadora 升 **Lv5**（exp 1）。Lyn→(8,8) 杀 E1（1HP@(8,9)，Iron sword 15 伤/100%）；**Kent→(4,17) Steel sword 打 E5 法师：击杀**（Kent 吃 5 → 7/26）；Wil 待命；其余待命；Nils 最后（自动 EP）。
  - **T10 EP**：E16 弓 (11,1)→(9,3)，射 Hawkeye (8,4) 2 伤 → **33→31**；其余不动。
- **T11（`013_t11.sav`→`014_t12.sav`）**：**Lyn (8,8)→(9,4) Iron sword 杀 E16 弓（23HP@(9,3)，15×2、命中 100%）** ✓；**Isadora (7,5) 原地 Short spear 打 Lloyd（24HP）：55% → 命中 → Lloyd 24→7**（exp 13）；其余待命；Nils 最后（自动 EP）。EP 无事。→ T12 敌仅 Lloyd 7@(7,3) + E15 1@(12,2)。
- **T12（`014_t12.sav`）**：Isadora 原地 Short spear 打 7HP Lloyd：命中 → **Lloyd 0/41 → 击败 Lloyd** → **第23章 CLEARED！**（Isadora 升 Lv6 exp 6）。三发 Short spear **全中**（55%×3）。
- **章末剧情**：Lloyd 被打倒后 → Pent/Louise 回来：`Lord Pent! Lady Louise!` `Sorry to have kept you waiting.` → 「Queen Hellene is looking for something...」「We have until the morning of the tenth day from today.」「The decision is yours.」「We'll do it.」→ 存档菜单：**Ch.23: Four-Fanged Offense | PLAYTIME 77:10.02**（Ch.22 通关时 76:23.14）→ Save/Quit → **Ch.24: Unfulfilled Heart（暂译「未竟之心」）开场**（Bern 王家、Fire Emblem 失窃、潜入王宫；Zephiel/Guinivere/Murdock 等长剧情进行中；`ch24_r2_000_story.sav`）。
- **第23章总结**：T1→T12，**0 永久阵亡**（Sain 的阵亡属 Ch.22）；10/10 存活（Eliwood 21/21、Hector 9/26、Lyn 23/30、Oswin 37/39、Kent 7/26、Wil 28/29、Nils 14/14、Isadora Lv6、Hawkeye Lv5 31/50、Merlinus 24/24）。**MVP：Isadora**（2 格 Short spear 三连击 41→24→7→0 击破 Lloyd；Lv4→Lv6）。
- **★FT 教训汇总**：
  1. **Lloyd 是“守卫型”：只有当我方单位停在 Lloyd 相邻格时，它才会在 EP 主动攻击**（18×2、命中 100、暴击 8）→ 绝不让 EP 结束时有单位与 Lloyd 相邻；**用 2 格射程（Isadora Short spear 射程1-2 / Wil Steel bow）**，Lloyd（Silver sword 射程1）无法反击（FC 反击栏 “--”）。
  2. Isadora Short spear 对 Lloyd：17 伤、命中 55%、暴击 0；T10 起每回合原地输出；命中 3 连 → 3 回合击破。若 miss 就等下一回合（无风险）。
  3. **Hector 阵亡=GAME OVER**（T8 首版教训）；E5 法师 (0,15)/(4,14)/(4,16) 威胁半径 7；Hector 必须躲在安全格（(2,22)/(2,21)）。
  4. 波次增援不断：E1/E2/E3/E4/E5/E6/E7/E8/E11-E16 槽位会被复用；T7-T9b 每回合都有新敌从 Lloyd 旁（(7,5)/(8,5)/(10,5)/(10,6)）和左侧后排（(0,15)/(0,16)）出现。清完后 T10 只剩 5 敌，才能专心打 Lloyd。
  5. **击杀顺序**：先清靠近后排的 E2(1HP)/E6(10HP)（保 Hector/Nils），再处理 E16 弓（它会射 Hawkeye/威胁 7HP Isadora），最后只留 Lloyd。


## R1361 第24章 Unfulfilled Heart（Round 90/256）：章末剧情→Ch.24 准备画面→T1 开始（Survive Turn1/11；敌 23；新我方弓手 slot22）
- **Ch.23→Ch.24 剧情**（`ch24_r2_000_story.sav`→`ch24_r2_002_prep.sav`）：章末 Pent/Louise 报告 Queen Hellene 任务后 → **Ch.24: Unfulfilled Heart（未竟之心，暂译）** 开场：Bern 王族（“The Bern royal family is a pageant of power, love, and hate.”）；Fire Emblem（Bern 家族宝物）失窃；Zephiel/Guinivere/Murdock 王宫剧情（国王对 Zephiel 的敌意、Guinivere 的狐狸、Vaida?/Sonia 密谈「the Emblem is secreted within the Black Fang fortress…」）→ Ninian/Nils 场景（Ninian 独自思考、被 Vaida 一行盯上：「Light green hair, crimson eyes…」「It's… It's Nils!」）→ Vaida 宣战：「It's playtime! … The palace has promised to stay out of this!」→ 「**Chapter24 / Preparations / Survive**」。
- **Ch.24 准备画面（`ch24_r2_002_prep.sav`）**：`Pick 0 more units 9/9`——部署 **Eliwood、Hector、Lyn、Oswin、Kent、Wil、Nils、Isadora、Hawkeye**（9/9，同 Ch.23 阵容；Merlinus 自动部署）。**全员满血**（章间回复）：Eliwood Lv4 21/21@(10,10)（Rapier28、Mine1、Afa's Drops1）；Hector Lv8 **26/26**@(11,10)（Iron axe18）；Lyn Lv20 30/30@(9,10)（Iron sword 11 uses…）；Oswin Lv20 39/39@(10,16)（Thunder35、Elixir1）；Kent Lv10 **26/26**@(9,17)（Steel sword15、Armorslayer14、Silver bow20、Antitoxin2）；Wil Lv11 29/29@(11,17)（Steel bow25、Iron bow25、Torch5）；Nils Lv1 14/14@(12,17)；Isadora Lv6 **32/32**@(10,18)（Short spear 8、Silver sword 6、0x5a 1）；Hawkeye Lv5 **50/50**@(9,19)（Killer axe 12）；Merlinus Lv12 25/25@(12,16)。
- **T1 地图（`ch24_r2_003_t1.sav`）**：HUD「Eliwood | **Survive** | HP21/21 | **Turn1/11** | Plain」→ **目标 Survive（存活 11 回合）**；T1 前面有 Merlinus 升级剧情（“Merlinus became level 12!”、“Well then, I hope we'll work well together.”）。
  - **新我方单位（slot 22）**：**Lv4 28/28@(10,11)**、cls232、物品 **Silver bow 20、White gem 1**；菜单 Item/Trade/Wait（非舞者）。疑为 **Louise**（Pent/Louise 一行加入？）——待确认；characters.json 暂未收录该角色。
  - **敌 23**（T1）：E0 **60/43@(2,2)** cls24（boss 级；0x77×15）；E1 23@(1,25) cls36；E2 28@(3,1) cls28；E3 28@(1,1) cls28；E4 21@(17,8) cls220；E5 29@(8,23) cls192；E6 28@(20,26) cls192；E7 29@(10,22) cls192；E8 28@(20,10) cls192；E9 22@(1,26) cls36；E10 26@(19,5) cls52 lv5（0x39×30）；E11 23@(19,6) cls60（Lightning）；E12 22@(1,6) cls220；E13 22@(4,26) cls36；E14 26@(5,26) cls44（Armorslayer）；E15 25@(17,22) cls236 弓；E16 29@(8,14) cls192（贴我方！）；E17 22@(18,23) cls164；E18 27@(19,26) cls28；E19 28@(1,18) cls28；E20 28@(0,19) cls28；E21 22@(3,12) cls140；E22 25@(2,12) cls156。
  - 位置格局：我方在中央 (9-12,10-19)；敌分布四周：左侧 (0-5,1-6)/(2-3,12)/(1-3,18-19)/(1-5,25-26)；右侧 (17-20,5-10)/(17-20,22-26)；近处 **E16 29@(8,14)**（我方西侧 2-3 格）、E7 29@(10,22)、E5 29@(8,23)（南侧）。
  - **下轮计划**：Survive 11 回合 → 稳守：先侦察 E16/E5/E7 等是否主动进攻；Hector 26HP（满血但仍是 GAME OVER 条件）、Nils 14HP、Merlinus 25HP、新弓手 28HP 需保护；用 Hawkeye 50、Oswin 39、Isadora 32、Lyn 30、Kent 26、Wil 29 组成防线；不要让敌人集火低血单位；每场 ≤1 阵亡（当前 0）。

- **T1→T2 侦察（全部待命/End）**（`ch24_r2_004_t2.sav`）：**EP 无人被攻击、我方全员 HP 不变**（还是满血）。敌推进/变化：
  - E4 (17,8)→(15,9)；E5 (8,23)→(8,22)；E7 (10,22)→(10,20)；E8 (20,10)→(20,11)；E10 (19,5)→(17,9)；E11 (19,6)→(16,8)；**E16 (8,14)→(8,16)**（逼近我方，距 Oswin/Kent 2 格）；E18 (19,26)→(19,19)；E19 (1,18)→**(7,17)**；E20 (0,19)→**(7,19)**；E21 (3,12)→**(6,10)**；E22 (2,12)→**(4,10)**。
  - **E1 23@(1,25)、E6 28@(20,26)、E9 22@(1,26)、E13 22@(4,26)、E14 26@(5,26) 消失**（第24章同样存在“消失/隐藏”机制，疑为伏兵/增援或撤退）。
  - **T2 起点（`ch24_r2_004_t2.sav`，敌 18）**：我方仍全员满血/原位（Eli 21@(10,10)、Hector 26@(11,10)、Lyn 30@(9,10)、Oswin 39@(10,16)、Kent 26@(9,17)、Wil 29@(11,17)、Nils 14@(12,17)、Isadora 32@(10,18)、Hawkeye 50@(9,19)、Merlinus 25@(12,16)、P22 28@(10,11)）。
  - T2 敌 18：E0 60@(2,2)、E2 28@(3,1)、E3 28@(1,1)、E4 21@(15,9)、E5 29@(8,22)、E7 29@(10,20)、E8 28@(20,11)、E10 26@(17,9)、E11 23@(16,8)、E12 22@(1,6)、E15 25@(17,22)、**E16 29@(8,16)**、E17 22@(18,23)、E18 27@(19,19)、**E19 28@(7,17)、E20 28@(7,19)、E21 22@(6,10)、E22 25@(4,10)**。


## R1362 第24章 Unfulfilled Heart（Round 91/256）：T2→T3；击杀 E20/E16，但 EP 里 Eli/Hector/Wil 被重创（Eli 7/21、Hector 12/26、Wil 16/29）；敌 19 合围
- **T2（`ch24_r2_004_t2.sav`→`005_t3.sav`）**：
  - **Hawkeye (9,19)→(8,19) 用 Killer axe 打 E20（28HP@(7,19)，Steel lance）**：FC 20×2? / 命中 100% / 暴击 52%（敌 5 伤/11%）→ **击杀 E20**（Hawkeye 50 无伤）。
  - **Isadora (10,18)→(8,18) 用 Short spear（2 格）打 E16（29HP@(8,16)，Steel axe）**：FC 20×2、命中 72%、暴击 7%（敌反击栏 “--”）→ **命中并击杀 E16**（Isadora 32 无伤）。
  - **Kent 的 L 循环选人失败**（`select(4)` 误配：Hector 与 Kent 同为 HP26/26 → hp 回退把 Hector 当 Kent）→ Kent 没出手；**P22 的 cursor-select 失败**（anchor 用了已行动的 Eliwood，L 循环只绕可行动单位 → 找不到）→ P22 没出手；随后 Nils 待命 → 没自动 EP → do_end 结束回合（Kent、P22 空过，无伤大雅）。
  - **★T2 EP**：**Eliwood 21→7/21（-14）**、**Hector 26→12/26（-14）**、**Wil 29→16/29（-13）**；其余满血。
    - 推测：E4 (15,9)→**(13,10)**、E10 (17,9)→(15,9)、E11 (16,8)→(15,10)、E21 (6,10)→**(8,10)**、E22 (4,10)→**(7,9)** 在上方压上；E19 (7,17)→**(11,16)**（贴 Wil/Oswin/Merlinus）、E7 (10,20)→**(12,18)**、E18 (19,19)→**(14,17)**、E5→(8,21)、E8→(20,13)；**E6 28@(20,24)、E13 22@(14,24)、E14 26@(13,24) 重新出现**。
  - **T3 起点（`ch24_r2_005_t3.sav`，Survive Turn 3/11，敌 19）**：
    - 我方：**Eli 7/21@(10,10)⚠**、**Hector 12/26@(11,10)⚠**、Lyn 30@(9,10)、Oswin 39@(10,16)（无武器）、Kent 26@(9,17)、**Wil 16/29@(11,17)⚠**、Nils 14@(12,17)、Isadora 32/32@(8,18)、Hawkeye 50/50@(8,19)、Merlinus 25@(12,16)、P22 28@(10,11)。
    - 敌 19：E0 60@(2,2)、E2 28@(3,1)、E3 28@(1,1)、E4 21@(13,10)、E5 29@(8,21)、E6 28@(20,24)、E7 29@(12,18)、E8 28@(20,13)、E10 26@(15,9)、E11 23@(15,10)、E12 22@(1,6)、E13 22@(14,24)、E14 26@(13,24)、E15 25@(17,22)、E17 22@(18,23)、E18 27@(14,17)、E19 28@(11,16)、E21 22@(8,10)、E22 25@(7,9)。
  - **★教训/下轮计划**：① Eli（7HP）/Hector（12HP）/Wil（16HP）必须先撤到安全格（远离 E21/E22/E4/E10/E11 与 E19/E7/E18）；② 先清贴脸近敌：**Isadora→(10,17) Short spear 打 E19（2 格、无反击）**、**Hawkeye→(12,19) 打 E7（Killer axe 20×2/100%，可击杀）**；Lyn 原地打 E21（(8,10) 相邻）或配合 P22；③ Kent/Wil/Oswin 的 select 失败教训：**同名/同 HP 时 L 循环会误配（Eliwood/Hector/Kent 满血 26 等）→ 需要位置式选人（anchor 用“尚未行动”的单位，如 Nils/Kent）**；④ 每场 ≤1 永久阵亡（Ch.24 目前 0）；Eli 7HP/Hector 12HP 绝不能被打死（Hector 死=GAME OVER）。


## R1363 第24章 T3 侦察（Round 92/256）：**Louise 与 Pent 加入**；**Eliwood 在本回合不可选（flag 0x2，L 循环无他）**；关键 FC 数据
- **新我方单位确认（L 循环 + 内存 dump，`ch24_r2_005_t3.sav`）**：
  - **slot 22 = Louise（露易丝）**：Lv4 28/28、cls232、@(10,11)、**Silver bow 20、White gem 1**；FC 面板名字 “Louise”。（此前代号 P22）
  - **slot 23 = Pent（潘特）**：Lv6 33/33、cls52、@(11,11)、**0x39×30（火/暗魔法书？）+ 0x4d×15（Recover 杖 15 发？）**；L 循环显示 “Pent HP33/33”。
  - L 循环顺序（T3）：Hector → Lyn → Oswin → Kent → Wil → Nils → Isadora → Hawkeye → Merlinus → **Louise** → **Pent** →（回到 Hector）。
  - **★Eliwood 不在 L 循环里**：slot0 flag **0x2**（7/21@(10,10)）、光标移到 (10,10) 按 A 出现的是**地图菜单 Unit/Status/Options/Suspend/End**（无单位可选）。→ T3 里 Eliwood **不能行动**（原因未知：可能是剧情/状态“暂离/隐藏”机制，或 flag 0x2 的异常；另注意他的物品多了一个 **0x89×1**，未知物品）。
  - T3 时全员：Eli 7/21@(10,10)〔0x2，不可选〕、Hector 12/26@(11,10)、Lyn 30/30@(9,10)、Oswin 39/39@(10,16)、Kent 26/26@(9,17)、Wil 16/29@(11,17)、Nils 14/14@(12,17)、Isadora 32/32@(8,18)、Hawkeye 50/50@(8,19)、Merlinus 25/25@(12,16)、Louise 28/28@(10,11)、Pent 33/33@(11,11)。
- **T3 探测到的关键攻击预测（FC 面板数字，已对齐截图）**：
  - **Lyn 原地 (9,10) 打 E21 22HP@(8,10)（Black Fang / Elfire 法师）**：Lyn 13×2、命中 100%、暴击 9；E21 伤害 14、命中 38%、暴击 0 → **必定击杀 E21**（13+13=26≥22，双保险 100% 命中）。
  - **Louise (10,11)→(12,11) 用 Silver bow 打 E4 21HP@(13,10)（Black Fang / Flux 法师）**：Louise 23×2、命中 100%、暴击 14；E4 伤害 0、命中 9%、暴击 0 → **必定击杀 E4**。
  - **Louise→(9,11) 也能打 E21**（Silver bow 23×2 级别；E21 对 Louise 伤害仅 2×2、命中 36%）——E21 可二选一。
  - **Hawkeye (8,19)→(12,19) 打 E7 29HP@(12,18)（Black Fang / Steel axe）**：Hawkeye 25×2、命中 72%、暴击 52%；E7 伤害 6、命中 35% → 约 73% 击杀（两击 50≥29；若只中一击则 E7 剩 4HP）。
  - **Isadora (8,18)→(10,17) 用 Short spear（2 格）打 E19 28HP@(11,16)（Black Fang / Iron lance）**：E19 不可反击（“--”）；E19 对 Isadora 伤害 1×2、命中 81%、暴击 7%；Isadora 伤害/命中待截图细读（约 20×2 / 72%+）→ 可击杀（两击 40≥28）。
  - **Kent→(11,18) 菜单有 Attack**（可打 E7；Steel sword 武器列表）。**Kent→(10,17) 不可达**；（初始探测显示 (11,18) 可达）。
  - **Hector 可达**：(12,12) ✓、(11,12) ✓；**(12,13)/(11,13) 不可达**。**Eliwood 各向撤退格探测全部 select FAIL**（因不可选）。
  - **E22 25HP@(7,9)（Black Fang / Steel lance）**：威胁半径约 6（mov 4-5 + 近战）；**E11 23HP@(15,10)（0x3f×30 法师，Lightning/Shine 类）**、**E10 26HP@(15,9)（lv5，0x39×30）** 仍在；这三个是 Eli(7HP)/Hector(12HP) 的致命威胁（若命中 14-17 伤即死）。
- **T3 的困境/下轮策略**：
  - 若 T3 照打：可稳杀 E21（Lyn 原地）与 E4（Louise→(12,11)）；但 E11/E10 对 Eli(7HP)/Hector(12HP) 是致死威胁（E11 Lightning ~17 伤；E10 若为法师 ~8-14 伤），E22（Steel lance ~11-13）也够杀 Eli；而 Eli **不能移动**，无法自保。
  - 备选：**回载 `ch24_r2_004_t2.sav` 重打 T2**：例如 T2 让 Lyn 提前击杀 E21（避免 Eli 被 Elfire 打 14 伤），并调整 Hector/Wil 站位；T3 开始 Eli 满血（21）后再用 Lyn/Louise/Pent 处理 E21/E4/E11，Eli 至少能挨 1-2 下。
  - 或 T3 直接尝试：Lyn 杀 E21；Louise 杀 E4；Pent（Recover 杖/魔法）治疗 Hector 或攻击 E11；Hawkeye→(12,19) 打 E7；Isadora→(10,17) 打 E19；Hector 退 (12,12)；寄望 AI 不集火 Eli。
  - 每场 ≤1 永久阵亡（Ch.24 目前 0）；Hector 死=GAME OVER；Eli 死=GAME OVER。


## R1364 第24章重打（Round 93/256）：T3 首版 GAME OVER（Eli 7HP 不可选被 E22 杀）→ **回载 T2 重打**（Lyn 先杀 E21 保 Eli 满血）→ T3b→T4b→T5→T6→T7→T8→**T9（Survive Turn 9/11）**；Pent 的 Physic 远程杖、Louise Silver bow 大活跃
- **T3 首版（从 `005_t3.sav` 起，作废）**：Lyn 原地杀 E21（13×2/100%）；Louise→(12,11) 杀 E4（23×2/100%）；Pent→(13,10) 用 Elfire(30 发) 杀 E11；Hawkeye→(12,19) 杀 E7（25×2/72%/crit52 命中）；Isadora→(10,17) Short spear 杀 E19。**但 EP：E22 25@(7,9)→(10,9) 用 Steel lance 打 7HP 的 Eliwood（不可选、无法移动）→ Eli 阵亡 → GAME OVER（“FIRE EMBLEM Press START”）**。→ 得出 `006_t4.sav`（GO，作废）。教训：Eliwood 7HP + 不可选 = 致命；必须在 T2 就保住 Eli HP。
- **T2 重打（`004_t2.sav` → `005_t3b.sav`）**：
  - Hawkeye (9,19)→(8,19) 杀 E20（20×2/100%）；Isadora (10,18)→(8,18) Short spear 杀 E16（20×2/72% 命中）；**Lyn (9,10)→(7,10) 杀 E21（Elfire 法师 22HP：13×2/100%，E21 反 14/38%）**；其余（Oswin/Kent/Wil/Eli/Hector）待命；Nils 最后 → do_end → EP。
  - EP：**Eliwood 未受伤 → 21/21（可选中，flag 0x0）**；Hector 26→12（E4 打）；Wil 29→16（E7 打）；**Lyn 30 未伤、E22 被反击剩 15@(6,10)**；E4→(13,10)、E11→(15,10)、E10→(15,9)、E19→(11,16)、E7→(12,18)、E18→(14,17)。
  - **T3b 起点（`005_t3b.sav`，敌 18）**：Eli 21/21@(10,10)；Hector 12/26@(11,10)；Lyn 30/30@(7,10)；Oswin 39@(10,16)；Kent 26@(9,17)；Wil 16/29@(11,17)；Nils 14@(12,17)；Isadora 32@(8,18)；Hawkeye 50@(8,19)；Merlinus 25@(12,16)；Louise 28@(10,11)；Pent 33@(11,11)。
- **T3b（`005_t3b.sav`→`006_t4b.sav`）**：Lyn 原地杀 E22（15HP）；Louise→(12,11) Silver bow 杀 E4（21HP Flux，23×2/100%）；Pent→(13,10) Elfire 杀 E11（Shine mage）；Hawkeye→(12,19) 杀 E7（72% 命中）；Isadora→(10,17) Short spear 杀 E19；**Eli→(9,11)**（安全格：距 E10 的 (15,9) 8 格）；其余待命；Nils 最后（自动 EP）。EP：无人被打（Hawkeye 50→46，升 **Lv6 51HP**；击退/击杀 E8?）。→ **T4b（`006_t4b.sav`）**：Eli 21@(9,11)、Hector 12@(11,10)、Lyn 30@(7,10)、Oswin 39、Kent 26@(9,17)、Wil 16@(11,17)、Nils 14@(12,17)、Isadora 32@(10,17)、Hawkeye Lv6 46/51@(12,19)、Merlinus 25@(12,16)、Louise 28@(12,11)、Pent 33@(13,10)。敌 12：E0 60@(2,2)、E2 28@(3,1)、E3 28@(1,1)、E5 29@(8,20)、E6 28@(19,23)、E8 28@(18,16)、**E10 26@(13,11)**、E12 22@(1,6)、E13 22@(13,20)、E15 25@(17,22)、E17 22@(18,23)、**E18 27@(13,17)**。
- **T4b（`006_t4b.sav`→`007_t5.sav`）**：**Hawkeye→(13,18) 打 E18（20 伤 → E18 7HP）**；**Isadora→(12,18) Short spear 收掉 E18（14×2 → 死）**；**Louise→(12,12) Silver bow 杀 E10（26HP Elfire 法师）**；**Pent→(12,10) 用“Staff”→“Physic”（10 格远程治疗杖，15 发）治 Hawkeye（46→51 满）**；其余待命；Nils 最后（自动 EP）。EP：**Kent 26→14（E5 Steel axe 打）**、**Nils 14→7（E13 短弓射）**；E5 29→**5@(8,17)**（被 Kent 反击？）、E13 22@(12,19) 贴脸。→ **T5（`007_t5.sav`，敌 10）**。
- **T5（`007_t5.sav`→`008_t6.sav`）**：Kent 原地杀 E5（5HP）；Isadora 原地 Short spear 杀 E13（22HP，20×2/75%）；**Pent 原地 Physic 治 Nils（7→14 满）**；其余待命；Nils → do_end → EP：无人受伤。→ **T6（`008_t6.sav`，敌 7）**：E0 60@(2,2)、E2 28@(3,1)、E3 28@(1,1)、E8 22@(14,22)、E12 22@(1,6)、E15 25@(17,22)、E17 22@(18,23)（E6 消失）。
- **T6（`008_t6.sav`→`009_t7.sav`）**：全员待命 End → EP：E8 攻 Isadora 被反击 → E8 28→**7@(12,19)**；无人受伤。
- **T7（`009_t7.sav`→`010_t8.sav`）**：顶部新一波 4 敌出现：**E4 28@(16,0)、E5 28@(15,1)、E7 28@(16,2)、E10 28@(17,1)**（cls28、28HP、Iron/Steel lance —— 实际是 mov 7 的骑兵类！）。Isadora 原地杀 E8（7HP）→ **升 Lv7 33/33**；**Pent 原地 Physic 治 Isadora（32→33 满）**；其余待命；Nils → do_end → EP：无人受伤。→ **T8（`010_t8.sav`，敌 14）**：E4 28@(12,3)、E5 28@(12,5)、E7 28@(13,6)、E10 28@(13,4) 逼近；新 E8 27@(16,0)、E11 28@(15,1)、E13 29@(16,2)、E14 27@(17,1)；E12 22@(1,6)、E15 25@(17,22)、E17 22@(18,23)；E0/E2/E3 仍在 (2,2)/(3,1)/(1,1)。
- **T8（`010_t8.sav`→`011_t9.sav`）**：**Pent 原地 Staff“Physic”：目标光标 Down 一次选到 Hector（12/26）→ 治愈到 26/26 满** ✓（Pent 33；Physic 12→11）；其余全员待命；Nils → do_end → EP。
  - **EP：Hector 26→6/26（被 2 个骑兵长枪合击 -20）**；其余无人受伤。
  - **T9 起点（`011_t9.sav`，Survive Turn 9/11，敌 14）**：Eli 21/21@(9,11)、**Hector 6/26@(11,10)⚠**、Lyn 30@(7,10)、Oswin 39@(10,16)、Kent 14/26@(9,17)、Wil 16/29@(11,17)、Nils 14@(12,17)、**Isadora Lv7 33/33@(12,18)**、**Hawkeye Lv6 51/51@(13,18)**、Merlinus 25@(12,16)、Louise 28@(12,12)、Pent 33@(12,10)。
  - 敌 14：E0 60@(2,2)、E2 28@(3,1)、E3 28@(1,1)、**E4 28@(11,9)、E5 28@(10,10)、E7 28@(11,11)**（3 骑兵已贴住 Hector：E4 (11,9)/E7 (11,11) 相邻，E5 (10,10) 也在侧）、**E6 28@(2,24)**（新从左下出现）、E8 27@(12,3)、E11 28@(12,5)、E12 22@(1,6)、E13 29@(13,6)、E14 27@(13,4)、E15 25@(17,22)、E17 22@(18,23)。
  - **下轮计划（T9 危机）**：Hector 6HP 被 E4/E5/E7（各 28HP、Sil/Iron lance）围住；需保护/击杀。方案：① 用 Lyn（Iron sword 15×2）、Pent（Elfire 2 格）、Eli（Rapier 对骑兵特效？）、Louise（Silver bow）尝试击杀 2-3 个骑兵；② 或回载 `010_t8.sav` 重打 T8：提前调整站位（如让 Hector 后撤/让 Hawkeye/Isadora 上前接应；或 T8 先杀/打残冲上来的骑兵）避免 T9 被围。目标撑到 Turn 11；Eli/Hector 死=GAME OVER；每场 ≤1 永久阵亡（目前 0）。


## R1365 第24章 T9 首版尝试（Round 94/256）：**GAME OVER —— Lyn 15/30 被 E5 打死**；记录骑兵 FC 数据（Rapier 仅 2 伤！）
- **T9 首版（从 `011_t9.sav` 起，作废：`012_t10.sav` = “FIRE EMBLEM Press START”）**：
  - **Pent 原地 Physic 治 Hector：6→26/26 满** ✓（Physic 11→10；目标光标 Down 1 次到 Hector）。
  - **Lyn (7,10)→(9,10) 打 E5（28HP@(10,10)，Iron lance 骑兵）**：FC 面板：Lyn 伤 12、被 E5 打 15（**单发，无追击**）；结果 **E5 28→16、Lyn 30→15**（E5 命中 15）。
  - **Eli (9,11)→(10,9) 用 Rapier 打 E4（28HP@(11,9)）**：FC：Eli 伤 **2**（Rapier 对这类骑兵**无特效/极低**）、被反 14 → **E4 28→26、Eli 21→7**（亏）。
  - **Louise (12,12)→(13,11) Silver bow 打 E7（28HP@(11,11)）**：**伤害 14×2=28、命中 100 → 击杀 E7** ✓（Louise 28 无伤）。→ 对 28HP 骑兵：Louise Silver bow 正好 28 伤可稳杀（2 击全中）。
  - 其余待命；Nils 最后（do_end）→ EP：**Lyn 15HP@(9,10) 被 E5（16HP@(10,10)）15 伤击杀 → Lyn 阵亡（0/30）→ GAME OVER**（“FIRE EMBLEM Press START”）。同 EP：E4 26@(9,9) 移动（未杀 7HP Eli）；E6→(1,23)。→ T10 作废（`012_t10.sav`）。
- **★骑兵（cls28 28HP Iron/Steel lance）实测数据**：Lyn Iron sword 对其仅 12 伤/单发（E5 打 Lyn 15 单发）；Eli Rapier 仅 2 伤（无效）；Louise Silver bow 14×2=28（可杀）；Hawkeye 对其约 20 伤/单发（T4b 打 E18 得 20/97%/crit52 → 28HP 需两击或暴击）；Pent Elfire 未测（预计 14-18×?）。**Lyn 15HP 时不能再被 15 伤骑兵摸到；Eli 7HP 更不可被 14 伤骑兵摸到。**
- **教训**：
  1. T9 首版让 Lyn 站 (9,10)（15HP）打 E5 后仍暴露在 E5 旁 → E5 直接反杀 Lyn；**Lyn 是“领主”之一，Lyn 阵亡同样 = GAME OVER**（与 Eli/Hector 相同！）。
  2. T9 必须优先**保命**：把 Lyn 撤离骑兵 15 伤范围、Eli 撤离 14 伤范围；用 Pent Physic 把 Hector 治满（26）后，Hector 可抗 1-2 下（26-20=6 仍活；3 下危险）。
  3. 或**回载 `010_t8.sav` 重打 T8**：T8 时我方全员状态更好（Eli 21、Lyn 30、Hector 12→可治 26、Louise 28、Pent 33），可把 Hector 退到 (12,12)/Louise 退 (13,12)，只让 1 个骑兵在 T8 EP 摸到 Hector（26→~15），T9 再处理；避免 T9 被 3 骑兵 + 后援围杀。
  4. 下轮：回载 `010_t8.sav` 重打 T8（推荐）或 `011_t9.sav` 重打 T9：Pent 治 Hector→26；Louise 杀 E7（Silver bow 14×2 稳杀）；Lyn/Eli 撤离；再撑 T9/T10 EP → Turn 11 通关。


## R1366 第24章重打（Round 95/256）：**T8b 重打成功 → T9c → T10e（Survive Turn 10/11）**；但 T10e EP：E11/E13 双打 Eli（21HP）→ GAME OVER；只差最后 1 回合
- **T8b 重打（`010_t8.sav`→`011_t9c.sav`）**：
  - Pent 原地 Physic：Down 1 次选中 **Hector（12/26）→ 26/26 满** ✓（Physic 12→11）。
  - **Louise (12,12)→(13,12)**；**Hector (11,10)→(12,12)**；其余待命；Nils → 自动 EP。
  - **EP：只有 Hector 被摸到 1 下（26→19，-7）**；Louise 28、Pent 33、Eli 21、Lyn 30 全员无伤 ✓✓（比原 T8 的 Hector 26→6 好太多）。**E4/E10 消失**；E5→(13,11)、E7→(12,11)；E8→(12,3)、E11→(12,5)、E13→(13,6)、E14→(13,4)；E6 28@(2,24) 新出现。
  - **T9c 起点（`011_t9c.sav`，敌 13）**：Eli 21@(9,11)、Hector 19/26@(12,12)、Lyn 30@(7,10)、Oswin 39@(10,16)、Kent 14@(9,17)、Wil 16@(11,17)、Nils 14@(12,17)、Isadora 33@(12,18)、Hawkeye 51@(13,18)、Merlinus 25@(12,16)、Louise 28@(13,12)、Pent 33@(12,10)。
- **T9c 首版（`011_t9c.sav`→`012_t10c.sav`，作废）**：Pent Physic 治 Hector 19→26；**Louise→(14,12) Silver bow 杀 E5（28HP@(13,11)，14×2=28）** ✓；EP：**E7 (12,11)→(13,17) 用 Iron lance 杀 Nils（14→0）**；E8/E11/E13/E14 消失；→ T10c（Turn 10/11）但 Nils 阵亡（1/1 名额用掉）。→ 回载 `011_t9c` 重打。
- **T9c 重打 1（Nils→(9,16)，作废到 T10d）**：EP：E7→(9,15) 又追杀 Nils（14→0）→ 同样 Nils 阵亡。→ 回载重打。
- **T9c 重打 2（采用，`011_t9c.sav`→`012_t10e.sav`）**：Pent Physic 治 Hector 19→26 ✓；**Louise 原地 (13,12) 用 Silver bow 射 E7（28HP@(12,11)，距离 2）：FC 14×2=28、命中 100 → 击杀 E7** ✓✓（E7 死 → Nils 安全）；其余待命；Nils 待命 → 自动 EP。
  - EP：**无人阵亡 ✓**；**Wil 16→4/29**（E5 攻，-12）；**Louise 28→22**（E11/E13 打，-6）；Hector 26 ✓、Eli 21 ✓、Nils 14 ✓、其余无伤。
  - **T10e 起点（`012_t10e.sav`，Survive Turn 10/11，敌 10）**：Eli 21/21@(9,11)、Hector 26/26@(12,12)、Lyn 30@(7,10)、Oswin 39@(10,16)、**Kent 14/26@(9,17)**、**Wil 4/29@(11,17)⚠**、Nils 14/14@(12,17)、Isadora 33/33@(12,18)、Hawkeye 51/51@(13,18)、Merlinus 25@(12,16)、**Louise 22/28@(13,12)**、Pent 33/33@(12,10)（Elfire + Physic 10 发）。
  - 敌 10：E0 60@(2,2)、E2 28@(3,1)、E3 28@(1,1)、**E5 28@(11,16)**、E6 28@(1,23)、**E11 28@(13,11)**、E12 22@(1,6)、**E13 29@(14,12)**、E15 25@(17,22)、E17 22@(18,23)。
- **T10e 两版尝试（均 GAME OVER，作废）**：
  - 第 1 版：Pent Physic 治 Louise 22→28 满；Wil→(9,16)；**Isadora (12,18)→(11,17) Silver sword 杀 E5（18×2/88%）** ✓；其余待命；do_end → EP：**E11 (13,11)→(10,11) 与 E13 (14,12)→(9,12) 双双打 21HP 的 Eli → Eli 阵亡 → GAME OVER**（E11 25/28 被反击?）。
  - 第 2 版：同样 + 试图让 **Eli→(7,14)/(7,15)/(8,15)/(8,14) 全部不可达**（Eli 只能留在 (9,11)）→ EP 同样 Eli 阵亡。
  - **★关键：T10e 时 Eli (21HP@(9,11)) 被 E11 (28@(13,11)) 与 E13 (29@(14,12)) 两个骑兵同时够到（各 ~14 伤，合计 28 > 21）→ 必须处理掉至少一个（或让 Eli 躲开）**。Eli 从 (9,11) 向 (7,14) 方向不可移动（地形/移动力），可选撤退格待测。
  - 下轮方案（T10e，仅剩 1 个 EP → Turn 11）：
    ① **Pent 原地 Attack E11（Elfire，2 格，仅 E11 在射程内）**：需先 FC 确认伤害（若 Elfire ≥14×2 可杀 28HP；若单发 20 左右则 E11 剩 8）；② **Hector→(12,11) 打 E11**（Iron axe 约 20 伤，E11 8HP 可收）；③ **Louise→(15,11) 射**（E11 与 E13 都在 2 格内，默认目标未知；14×2=28：中 E11 可杀、中 E13 仅剩 1HP）；④ 或回载 `011_t9c3_preEP.sav` / 更早重打 T9c 让 Pent 在 T9c 就先打残/击杀 E11/E13、或让 Eli 换位。
    - 另：Isadora→(11,17) 杀 E5 已验证 ✓（18×2/88%）；Wil→(9,16) 安全 ✓；Pent Physic 治 Louise 22→28 ✓。T10e EP 其余：E11/E13 若只死 1 个，另一个打 Eli 1 下（21-14=7 ✓ 活）。


## R1367 第24章重打（Round 96/256）：**★ 第24章 Unfulfilled Heart CLEARED（Survive 11 回合，0 永久阵亡，12/12 存活）**
- **T10e 修正重打（`012_t10e.sav`→`013_t11b.sav`，采用）**：
  - 关键顺序修正：**先 Wil→(9,16) 让出 (11,17)，再让 Isadora→(11,17) 杀 E5**（上一版先让 Isadora 走 (11,17)，但 Wil 还站在那 → 移动失败 → E5 存活并杀了 4HP Wil）。
  - **Pent (12,10) 原地 Attack E11（28HP@(13,11)）用 Elfire**：FC 面板实测 **伤害 28×2、命中 100、暴击 17；E11（Iron lance 射程 1）反击栏 “--”** → 第一击即击杀 E11 ✓（Pent 29/33，无伤）。
  - **Wil (11,17)→(9,16)**（躲开 E5）；**Isadora (12,18)→(11,17) Silver sword 打 E5**：FC 18×2/88% → 击杀 E5 ✓（Isadora 33→22，被 E5 反击 11）。
  - 其余待命；Nils 待命 → 自动 EP：**E13 (14,12)→(13,17)** 打 Nils（14→**1**，13 伤）与 Isadora（33→22? hmm 实测 22/33）；E6 消失；→ **T11b「Last Turn」**（HUD「Survive | Last Turn」）。
  - **T11b 起点（`013_t11b.sav`）**：Eli 21/21@(9,11)、Hector 26/26@(12,12)、Lyn 30@(7,10)、Oswin 39@(10,16)、Kent 14/26@(9,17)、**Wil 4/29@(9,16)**、**Nils 1/14@(12,17)**、**Isadora 22/33@(11,17)**、Hawkeye 51/51@(13,18)、Merlinus 25@(12,16)、Louise 22/28@(13,12)、Pent 29/33@(12,10)。
  - 敌 7：E0 60@(2,2)、E2 28@(3,1)、E3 28@(1,1)、E12 22@(1,6)、**E13 29@(13,17)**、E15 25@(17,22)、E17 22@(18,23)。
- **T11b「Last Turn」（`013_t11b.sav`→`014_postclear.sav`）**：
  - **Hawkeye (13,18) 原地 Attack E13（29HP@(13,17)）用 Killer axe**：FC 20 伤/命中 97/暴击 52（敌 2 伤/10% 命中）→ **击杀 E13** ✓（30 伤暴击或 20+? 实测 E13 hp 0；Hawkeye 51 无伤）。
  - 其余全员待命/弃权（do_end）；**EP：无敌人能攻击 → 「Survive」达成 → 第24章 CLEARED！**
  - **章末状态**：全员存活（12/12）：Eli 21/21、Hector 26/26、Lyn 30/30、Oswin 39/39、Kent 26/26（回满）、Wil 29/29（回满）、Nils 14/14（回满）、Isadora Lv7 33/33、Hawkeye Lv6 51/51、Merlinus **Lv13 26/26**（升级）、Louise 28/28、Pent 33/33。**0 永久阵亡**（T3/T9/T10e 的 GAME OVER 试打与 T11 首版 [Wil+Nils 阵亡] 均已回载，不计）。
  - **章末剧情**：`ch24_r2_014_postclear.sav`（dialogue “Jaffar!”）→ **Jaffar/Nino 受命暗杀 Prince Zephiel**、Sonia 命 Kenneth 守 “item”、Eliwood 一行潜入被围（“I will watch you for a long, long time…”）→ 剧情进行中（`ch24_r2_015_poststory.sav`，未到下一章准备画面）。
- **第24章总结（T1→T11，Survive 11 回合，0 阵亡）**：
  - T8b 重打（关键）：Hector 治满 26 后从 (11,10) 退到 **(12,12)**、Louise 从 (12,12) 退到 **(13,12)** → T8 EP 只有 1 个骑兵摸到 Hector（26→19，-7）；E4/E10 消失。
  - T9c 重打 2（关键）：**Louise 原地 (13,12) 用 Silver bow 射 E7（12,11，距离 2）**：14×2=28、100% → 击杀 E7（否则 E7 会追 7 格杀 14HP Nils：逃 (9,16) 也被 E7→(9,15) 杀）。
  - T10e：Pent Elfire 杀 E11（28×2/100%）；**先 Wil→(9,16)** 再 **Isadora→(11,17) 杀 E5**（18×2/88%）。
  - T11b「Last Turn」：Hawkeye 原地 Killer axe 杀 E13（20 伤/97%/crit52）。
  - 我方成长：Isadora Lv4→Lv7（33/33）、Hawkeye Lv4→Lv6（51/51）、Merlinus Lv12→Lv13（26/26）。
  - 教训：① Eli/Hector/Lyn 任一阵亡=GAME OVER（三次 GAME OVER 分别是 Eli 被 E22、Lyn 被 E5、Eli 被 E11/E13）；② 骑兵（cls28 28HP，mov 7）会集火低 HP 领主；③ Rapier 对这类骑兵仅 2 伤（无特效）；④ 操作顺序：先让占位者离开目标格（Wil→(9,16) 再 Isadora→(11,17)）；⑤ Pent 的 Physic（10 格远程治疗）+ Elfire（对骑兵 28×2）是本节关键；Louise Silver bow 14×2=28 杀骑兵；Hawkeye Killer axe ~20/97%/crit52。


## R1368 第25章（Round 97/256）：Ch.24 章末剧情 → **Ch.25「Seize throne」准备画面 → T1 开始**
- **Ch.24 章末剧情**（`ch24_r2_015_poststory.sav`→`ch24_r2_016_prep.sav`）：Jaffar/Nino 受命暗杀 Prince Zephiel；Sonia 命 Kenneth 守 “item”；Eliwood 一行潜入黑之牙据点被围（“He's still close… in this building… somewhere.”“We've got to defeat him and destroy his barrier! Otherwise, we'll never get out!”“Mark! We have to find that man and escape this place!”）→ **Chapter25 / Preparations / Seize throne**。
- **Ch.25 准备画面（`ch24_r2_016_prep.sav`）**：`Pick 0 more units 11/11`——部署 **Eliwood、Hector、Lyn、Oswin、Kent、Wil、Nils、Isadora、Hawkeye、Louise、Pent**（11/11）；**Merlinus 自动部署 Lv13 26/26@(1,19)**（START 后“Merlinus became level 13!”）。全员满血。
  - 我方 prep 位置：Eli(6,21)、Hector(6,19)、Lyn(5,20)、Oswin(7,20)、Kent(3,21)、Wil(4,21)、Nils(8,21)、Isadora(5,22)、Hawkeye(7,22)、Louise(8,22)、Pent(5,23)。
- **Ch.25 T1 地图（`ch25_r2_001_t1.sav`）**：HUD「Eliwood | **Seize throne** | HP21/21 | Plain」→ **目标 Seize throne（占领王座）**。
  - 我方 T1（满血）：Eli Lv4 21@(6,21)、Hector Lv8 26@(6,19)、Lyn Lv20 30@(5,20)、Oswin Lv20 39@(7,20)、Kent Lv10 26@(3,21)、Wil Lv11 29@(4,21)、Nils Lv1 14@(8,21)、Isadora Lv7 33@(5,22)、Hawkeye Lv6 51@(7,22)、Louise Lv4 28@(8,22)、Pent Lv7 33@(5,23)（Elfire 22、Physic 10）、Merlinus Lv13 26@(1,19)。
  - **敌 25**：E0 41@(21,4) cls228 lv13（0x42×20）；E1 22@(21,6) cls140（0x38×35=Thunder）；E2 22@(20,10) cls140；E3 23@(22,10) cls140；E4 22@(21,10) cls220；E5 29@(7,3) cls28（0x16×30 Steel lance）；E6 28@(8,4) cls28；E7 28@(3,16) cls68 lv3（0x95×18 Short spear）；E8 29@(6,4) cls28；E9 28@(3,14) cls52 lv8（0x39×30 + 0x68×1）；E10 23@(10,8) cls140；E11 22@(19,16) cls140；E12 22@(20,16) cls140；E13 23@(13,9) cls60（0x3f×30 Lightning）；E14 27@(13,13) cls228 lv5（0x3f×30 + 0x41×5）；E15 25@(2,2) cls132 lv5（0x46×20、0x47×5）；E16 21@(1,2) cls220；E17 21@(3,2) cls220；E18 23@(12,13) cls60（0x3f×30）；**E19 22@(15,20) cls140（0x3a×5 = Bolting 类长射程书！）**；E20 23@(16,20) cls140；E21 28@(21,24) cls28；E22 30@(23,22) cls28；E23 21@(4,14) cls140；E24 22@(2,14) cls140。
  - 格局：我方在左下 (1-8,19-23)；敌分布：左中 (2-4,14-16)（E7 Short spear、E9、E23/E24 mage）；上方 (6-8,3-4)（E5/E6/E8 Steel lance）；中上 (10,8)/(13,9)/(12-13,13)（E10/E13/E14/E18 mages）；右侧 (19-22,4-16)（E0 boss?、E1-E4、E11/E12 mages）；右下 (15-16,20)（E19 Bolting+E20）、(21-23,22-24)（E21/E22）；左上 (1-3,2)（E15 法杖 + E16/E17）。
  - **下轮计划**：先侦察（王座位置；E19 Bolting 射程/伤害；E0 身份；敌军 AI）；目标：Eliwood 抵达王座 Seize（或先清路）；注意敌方大量 Thunder/Lightning 法师（低魔防单位危险，Hector/Oswin/Kent/Wil/Merlinus/Eli 需保护；用 Pent 的 Physic 治疗、Hawkeye/Isadora/Louise/Pent 等高机动/远程单位推进）；每场 ≤1 阵亡（Ch.25 目前 0）。


## R1369 第25章重打（Round 98/256）：T1→T2→T3 首版（**2 阵亡：Kent 与 Nils → 违规，回载 T2**）；★室外雪地移动 2/格；★E19 Bolting（0x3a×5，射程 3-10）
- **T1 行动（`ch25_r2_001_t1.sav`→`002_t2.sav`）**：Nils (8,21)→(8,23)（想躲 Bolting，但仍在其射程内：距 (15,20) 10 格）；Isadora/Lyn 试图打 E7（3,16）→ **因雪地移动力不足全部不可达**（Isadora→(4,16)、Lyn→(4,16)/(3,17)/(4,17)/(3,18) 均失败）；只能 do_end。
  - **★地形：室外雪地（snow）移动消耗 2/格**——我方在室外 (1-8,19-23) 雪地，移动力 5-7 实际只能走 2-3 格；宫殿内 floor 1/格。之前按 1/格估算的“可达格”全部作废。
  - T1 EP：**Kent (3,21) 26→13/26**（E7 Short spear 打 -13）；其余无伤（Nils 14 ✓、Eli 21 ✓…）。敌推进：E7 (3,16)→**(3,19)**；E5/E6/E8（Steel lance）→(7,6)/(8,7)/(6,7)；E14 (13,13)→(10,15)；E19 (15,20)→**(14,19)**；E21 (21,24)→(20,22)；E22 (23,22)→(21,22)。
  - **T2 起点（`002_t2.sav`，敌 25，Kent 13/26⚠）**：Eli 21@(6,21)、Hector 26@(6,19)、Lyn 30@(5,20)、Oswin 39@(7,20)、Kent 13@(3,21)、Wil 29@(4,21)、Nils 14@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)、Merlinus 26@(1,19)。
- **T2 首版（作废：`003_t3.sav`，2 阵亡）**：Kent 想撤到 (6,20)/(6,21)/(5,19)/(7,21) 全部不可达（雪地 2/格）；Isadora→(4,19) 不可达；**Lyn→(4,19) 打 E7**：FC：Lyn 仅 **2 伤**（E7 是 Short spear 重甲型/高防：cls68 lv3 28HP；Lyn 被反 0?）→ E7 28→26；Lyn 30 无伤。do_end → EP：
  - **★Kent (3,21) 13HP 被打死（0/26，E7→(2,20) 26HP 与 E9→(3,19) 夹击）**；**★Nils (8,23) 14HP 被 E19 (14,19) 的 Bolting 打死（0/14）** → **2 阵亡违规 → 回载 `002_t2.sav`**。
  - 新敌出现：**E25 28@(0,8) cls28、E26 28@(0,10) cls28**（左缘 Steel lance 增援）；E23→(3,18)。
- **★Ch.25 教训**：
  1. **雪地 2/格**：制定“可达/可撤”必须按 2 格算（或先实测）。Kent 无法在单回合内撤出 E7/E9 威胁圈。
  2. **E19（0x3a×5 = Bolting，射程 3-10）**：会优先打 14HP 的 Nils（T2 EP 一发自 Nils 14→0 阵亡）。Nils 雪地走不远（2 步），逃不出 10 格射程（需离 (14,19) ≥11 格）。对策：① **Nils 用 Pure water（+7 魔防）**：Bolting 伤害若 14-16，减 7 后 7-9：Nils 14→5-7 存活；② 或 **Ninis's Grace**（待测）；③ 或尽快击杀/压制 E19（22HP@(14,19)，离我方约 7-9 格，雪地慢）；④ 或让有高魔防/更高 HP 的单位成为 Bolting 目标（Nils 必须先自保）。
  3. **E7（cls68 lv3 28HP Short spear，高防近战 1-2 格）**：Lyn Iron sword 仅 2 伤（打不动）；靠魔攻/银武/弓；Short spear 反击 13。
  4. **Kent 13HP**：T2 必须先保：**Pent Physic 治 Kent（13→26 满）**，并且杀/挡 E7/E9 至少其一（否则 26 也扛不住 13+16=29）；或把 Kent 移到 E7/E9 够不到的格子（雪地受限，需实测 (5,21)? 等）。
  5. 下轮 T2 方案：① **Nils：Item → Pure water → Use**（+7 魔防）保命；② **Pent Physic 治 Kent（13→26）**；③ 尝试 Kent→(5,21)（靠 Eli/Lyn 挡 E7 近战位）；④ 用 Louise（Silver bow）/Wil（Steel bow）/Pent（Elfire）远程打 E7（(3,19)）与 E9；⑤ 不要浪费行动在 Lyn 打 E7 这类 2 伤攻击上。


## R1370 第25章重打（Round 98/256 续）：T2 重打 4 版（`v1b/v1c/v1d`）与探索结论——**Pure water 可行（Nils +7 魔防）；★E19 Bolting 对 21HP Eliwood 一击毙（≥21 伤害）；Nils 在 (7,23) 仍在 E19 射程（E19 移到 (13,19)）；E14 射程约 9（从 (10,15)/(11,15) 打 (6,19) 9 格）**
- **T2 重打 v1b（`t166_t2r2.py`，`002_t2`→`003_t3c.sav`）**：Pent (5,23) Staff→Physic **target0 即 Kent 13/26**（OCR 'kent'/'Rent'；修正：接受含 'ent' 且 '13/26'）→ **Kent 13→26 ✓**（Physic 10→9）；Kent (3,21)→**(5,21)** ✓（菜单 Rescue/Item/Trade/Wait → Wait）；Nils (8,23)→**(7,23)** ✓。do_end → EP：
  - **Nils 死（0/14）@(7,23)**：E19 (14,19)→**(13,19)**，dist (13,19)→(7,23)=6+4=10 ✓ → 击杀；**Hector 26→7**（E14 (10,15)→**(11,15)**，dist 9 → 19 伤）；Kent 26/26 ✓（E7 (3,19)→(3,21) 未造成伤害：Kent 26 未变——E7 打空/未打）；其余满血。敌推进：E7→(3,21)、E9→(3,19)、E14→(11,15)、E19→(13,19)、E21→(16,22)、E22→(18,22)、E5→(7,9)、E6/E8→(8,10)/(6,10)；新敌 **E25 29@(0,8)、E26 28@(0,10)**。→ T3c（27 敌，1 阵亡 Nils，在 ≤1 允许范围内，但 Hector 7HP 危机）。
- **T2 重打 v1c（`t168_t2r3.py`，→`003_t3d.sav`）**：同 v1b 但 Nils 原地 (8,23) 用 Pure water —— **失败**：`sel_pos` 选中后菜单为 `[]`（未弹出；需再按一次 A 才开菜单），纯水未用（items 仍 2）。EP：Nils 仍死（E19 (14,19)→**(15,20)**，dist 10）；Hector 7；其余同 → T3d（E19 在 (15,20)）。
- **T2 重打 v1d（`t169_t2r4.py`，→`003_t3e.sav`，作废 GAME OVER）**：修正：sel_pos 后 `T.pressA(1.1)` 再 OCR → 菜单 ['Dance','Item','Trade','Wait'] → **Item → Down（Pure water）→ A → 菜单 ['Use','Trade','Discard'] → A 即直接使用（无 Yes/No 确认）→ Nils hp 14/14、flag 0x2、Pure water 2→1 ✓**。（物品菜单：Ninis's Grace 不能用（只有 Trade/Discard），纯水可用）。EP：**★Eliwood 21→0 阵亡 → GAME OVER**：E19 (14,19)→(15,20)，dist 到 Eli (6,21)=9+1=10 ✓ → **一击 ≥21 伤害（0x3a Bolting 对 Eli 秒杀）**；**Nils 14/14 存活 ✓（Pure water +7 魔防起效，不再是 E19 目标/伤害大减）**；Hector 26/26 ✓ 无伤（E14 这次未打他：E14 (10,15) 未动）。→ T3e 作废。
- **结论/分析（未完成）**：
  - **★E19（0x3a×4，Bolting 类，射程 3-10）**：对 21HP Eliwood 伤害 ≥21（秒杀）；对 14HP Nils 伤害 ≥14（秒杀）；**Pure water（+7 res）后 Nils 14 存活**（伤害降到 11 左右）。E19 目标偏好：有可击杀目标时优先击杀（Eli 21 被秒 / Nils 14 被秒）；Nils 加纯水后改打 Eli；无击杀时打最低 HP/最高伤害（Hector 26 → 7? 待验证）。
  - **E14（0x41×4 + 0x3f×30，cls228 lv5 27HP；0x41 射程约 3-9）**：对 Hector 19 伤（26→7）；从 (10,15)/(11,15) 打 (6,19)（9 格）；Eli (6,21) 距 10 未被其打（v1b Eli 无伤）→ 推断 0x41 最大射程 9。
  - **T2 雪地困局**：Eli (6,21)、Hector (6,19)、Kent 26、Nils 14 都在 E19/E14 射程内。T3c/T3d（1 阵亡 Nils + Hector 7）在规则允许内但 T3 Hector 会被 E14 (19)/E19 (22)/E7 (16)/E9 (16) 集火（雪地走不出）。
  - **T2 v3 方案（下轮）**：① **Eli→(6,23)（2 步雪地，理论可达，需实测）**：距 (15,20)=12/(14,19)=12/(13,19)=11 → 脱 E19 射程；② **Hector→(4,19) 或 (4,20)**（从 (6,19) 2 步 ✓ 4≤5）：距 E14 (11,15)=11/(10,15)=10 → 脱 E14 射程；③ **Nils 用 Pure water**（原地 (8,23) 或 (7,23)：已验证存活）；④ Kent Physic 治→26 & →(5,21)；⑤ 目标：E19 打 Nils（14→3 左右存活）；E14 打 Oswin (39→20)；Eli/Hector 脱射程；T3 才可打。
  - 实测移动（T2，雪地 2/格）：Nils→(7,23)/(6,23)/(9,23) ✓；Kent→(5,21)/(4,20)/(3,22)/(2,21)/(1,21) ✓；Eli (6,21)→(4,22) ✗（3 步=6>mov5）；Eli 2 步可达 (6,23)/(5,21)/(5,22)??（(5,22) Isadora 占）/…（下轮实测）。
  - 敌物品：E19 0x3a×4（Bolting）；E14 0x41×4 + 0x3f×30；E9 0x39×30（Elfire）；E13/E18 0x3f×30；E1/E2/E3/E10/E11/E12/E20/E23/E24 0x38×35（Thunder）；E4/E16/E17 0x44×45；E5/E6/E8/E21/E22/E25/E26 0x16×30（Steel lance）；E7 0x95×17（Short spear）；E15 0x46/0x47（杖）。
- **备选存档（1 阵亡 Nils，规则允许，暂未采用）**：`ch25_r2_003_t3c.sav`（E19@(13,19)）、`ch25_r2_003_t3d.sav`（E19@(15,20)）；两者 Hector 7/26、其余满血、27 敌、Nils 阵亡。作废：`003_t3e`（Eli 阵亡 GAME OVER）、`003_t3`（2 阵亡）。


## R1371 第25章重打（Round 99/256）：T2 v3/v4/v5b 三版——**Eli→(6,23) 成功脱射程 ✓；Pure water 使 Nils 14 存活但 E14+E19 集火杀 Hector（GAME OVER ×3）；不加纯水则 Nils 死（1 阵亡）+ Hector 7 → T3f 为最佳规则内状态；★E14 射程也是 10 格**
- **T2 v3（`t171_t2v3.py`，`002_t2`→`003_t3f.sav`）**：Pent Physic 治 Kent 13→26 ✓；Kent→(5,21) ✓；**Eli (6,21)→(6,23) ✓**（2 步雪地；该格地形 **Forest：DEF+1 AVO+20**）；Nils 纯水失败：`sel_pos(6, 8, 23)` 的 anchor `L.select(0)` 找不到（Eli 已离开 (6,21)）→ Nils 未用纯水 → EP：**Nils 死 (8,23)**（E19 (14,19)→(15,20) dist 10 击杀）；**Hector 26→7**（E14 (11,15) 19 伤）；Eli 21 ✓ 安全（(6,23) 距 E19/E14 12 格）；Kent 26、其余满 → T3f（27 敌，1 阵亡 Nils：E19 22@(15,20)、E14 27@(11,15)、E7 28@(3,21)、E9 28@(3,19)、E5 (7,9)、E6 (8,10)、E8 (6,10)、E21 (16,22)、E22 (18,22)、E25 29@(0,8)、E26 28@(0,10)）。
- **T2 v4（`t172_t2v4.py`，→`003_t3g.sav`，作废 GAME OVER）**：同 v3，Nils 改用 **`L.select(6)`** 直接选（OCR found:ninian ✓，不依赖 anchor）+ 纯水 → 生效（flag 0x2、Pure water 2→1、hp 14/14）。EP：E14 (10,15)→**(11,15)** 打 Hector 19 → **26→7**；E19 (14,19)→**(15,20)** 22 伤 → **Hector 0/26 阵亡 → GAME OVER**（E19 先杀可击杀目标：Hector 7）；**Nils 14/14 存活 ✓（+7 魔防生效）、Eli 21 ✓**。→ T3g 作废。
- **T2 v5b（`t174_t2v5b.py`，→`003_t3i.sav`，作废 GAME OVER）**：+ **Hector (6,19)→(6,20)**（以为脱 E14 射程，实际 E14 从 (11,15) 打 (6,20) 10 格 ✓）→ E14 19（26→7）+ E19 → 杀 → **Hector 0 → GAME OVER**；Nils 14 ✓、Eli 21 ✓。→ T3i 作废。
- **关键结论**：
  1. **★E14 射程 = 10**（0x41 与 E19 的 0x3a 同为 10 格远程书；从 (11,15) 打 (6,20) 10 格 = 19 伤）。
  2. **E14+E19 集火规则**：E14（slot 14）先动，打 Hector 19（26→7）；E19（slot 19）随后"可击杀→优先杀"→ 杀 Hector（22 伤）。Nils 带纯水时伤害仅 11（14→3）不再是靶；Eli 在 (6,23) 脱射程；→ 最低 HP/最痛目标 = Hector → 被双打致死。**不加纯水（Nils 被杀，1 阵亡）则 Hector 只挨 E14 19 → 7**。
  3. **Eli→(6,23) 可达且安全**（2 步雪地；Forest DEF+1 AVO+20；距 (14,19)/(15,20)/(13,19) 12/12/11、距 (10,15)/(11,15) 12/13）。
  4. **Hector 从 (6,19) 2 步内可达的格子全在 E14/E19 射程（10）内**：(4,19) 距 (14,19)=10、(6,20) 距 (11,15)=10 等 —— 移 Hector 不能脱双远程。
  5. **T3f = 目前最佳规则内状态**（1 阵亡 Nils，Hector 7/26，Eli 21@(6,23)，E14@(11,15)，E19@(15,20)，E7@(3,21)，E9@(3,19)）。T3 需：Pent Physic 治 Hector 7→21 + 让 Hector 避开 E14/E19/E7/E9 集火：候选 (4,19)（脱 E14/E19，但 E9 邻 16 + E7 可到 16 → 若两者都打会死）、(4,20)/(5,18)/(5,19)/(6,18) 等均在 E7/E9 或 E14 射程；需实测/尝试（或让 E7 像 T2 那样咬 Kent/Wil）。
  6. **备选下轮思路**：① T2 不保护 Nils（1 阵亡、Hector 7）→ 从 T3f 继续；② T1 重打：Eli→(6,23)、Kent→(5,21)（避 E7 首击）、Nils (8,23) 用纯水（T1 EP E19 只移动不攻击）→ T2 起点更好（Kent 26 不需治、Eli 已安全）；③ T2 中让 E14/E19 目标改为别人（如把 Hector 移出它们射程不可能；或给 Nils 纯水同时让 Hector 有更高伤害目标——无）。
- **存档**：T2 起点 `ch25_r2_002_t2.sav`（current）；备选 T3c/T3d/T3f（1 阵亡 Nils，T3f 最佳：Eli (6,23)）；作废 T3e/T3g/T3i（GAME OVER，Hector/Eli 阵亡）。v3/v4/v5b 的 preEP：`002_t2v3_preEP`、`002_t2v4_preEP`、`002_t2v5b_preEP`。


## R1372 第25章 机制考证（Round 100/256）：**Pale Flower of Darkness（Kenneth 路线）——★雪暴（Snowstorm）天气是周期性开关的！**；另有 Harken/Karel 第 10 回合增援、飞龙/法师增援、宝箱；T2 v6 → T3j（Kent 死 1、Nils 活、Hector 7）
- **外部资料（fireemblemwiki / fireemblemwod / 中文攻略）**：
  - 章节 = **第25章 黑暗的白花（Pale Flower of Darkness）Kenneth 版**（艾篇 25 / 赫篇 27）；目标 Seize throne；败北条件 Eliwood/Hector/Lyn 任一死亡；分支：魔法系（Serra/Erk/Priscilla/Lucius）经验 ≥ 物理系（Dorcas/Bartre/Guy/Raven）→ Kenneth 版（我们就是）。
  - **★雪暴（Snowstorm）**：无雾战；仅影响**室外**移动——**步兵/游牧民每格 2；骑马单位（除游牧民）每格 3**；室内（Floor 等）不受影响；本来就有移动消耗的室外格（森林/山）不额外增加（森林仍按 2）。**雪会周期性停/下**（"stops or starts every fifth turn, until turn 30 when it resumes"；fireemblemwod 列出：下雪回合 1,2,3,4；10-14；20-24；30+ → 即 5,6,7,8,9 停、15-19 停、25-29 停）。**Normal 模式 Nils 会在两次变化前一回合预告**："It's snowing... You can move without hindrance indoors, but outside... your progress will be impeded. ... the enemy will attack from afar with magic. Move with caution."（Nils Augury）。
    - **实测本档**：T3j（第3回合起）雪仍在：Lyn (5,20)→(4,17) ✗、Hector (6,19)→(4,20) ✗、Eli (6,23)→(4,22) ✗、Hector→(4,19) ✓ → 雪至少持续到第3回合（与 FE7 Legacy PDF 的 Normal "T3 雪停" 不符；更接近 wod 的 1-4 下雪 → 第5回合起停雪、第10回合再下）。
  - **Kenneth**：Bishop Lv13，41 HP，Aura，**不移动**，站王座（Seize 点）。
  - **增援（艾篇/Kenneth）**：第2回合：2 Wyvern Rider（Steel lance）自中西部角落（已见 E25 28@(0,8)、E26 29@(0,10)）；第3-4回合：再 2 Wyvern Rider（自起点附近/上方）；第4-5回合：东侧阶梯 +Mage(Thunder) +Monk(Lightning)；第6-7回合：Shaman(Flux)+Mage；第8-9回合：Thief（不战斗，开箱/门后逃向北阶梯）+Mage 等。→ **飞龙不受雪影响**（Augury 提示"能飞会有利"）。
  - **Harken/Karel（第 10 回合）**：Kenneth 版——**第 9 回合结束前击破 {Sage(Elfire E9), Bishop(Purge/Shine E14), Druid(Nosferatu/Eclipse)} 中至少 2 个 → Karel 出现**（NPC Swordmaster Lv8 31HP Wo Dao；Eliwood/Lyn 可说得的）；**否则 Harken 出现**（敌方 Hero Lv8 38HP Brave sword；Eliwood/Hector/Oswin/Isadora（还有 Marcus/Lowen）可说得）。→ 若想收 Harken（Brave sword），前 9 回合别杀 2 个以上这三个；且第 10 回合要有人靠近他说得（他是"敌方"）。Karel 则反之。
  - **宝箱**：左上=Guiding Ring、中间=Blue Gem、右下=Talisman（需 Chest key（Sage 掉落）或盗贼 Lockpick）；**掉落**：Bolting（Bolting 法师，Normal）、Aura（Kenneth）、Speedwings 等。
  - **→ 战略含义**：雪停的回合（预计第 5/6 回合起，或据 wod 第 5 回合起）我方可以正常移动 → 应在雪停前**保存实力/守势**，雪停后（T5/T6-T9）快速推进、击杀 E19（Bolting，4 发）/E14（Purge，4 发）与 E9/E23 等，再直取 Kenneth。
- **本轮实测（Round 100）**：
  - **T3（从 T3f）首试（`t175_t3.py`，作废 GAME OVER）**：Pent Physic 治 Hector 7→**26（Physic 治疗量约 19，直接满血）**✓；Hector→(4,19) ✓；do_end → EP：**Hector 0/26 阵亡（E9 (3,19)→(3,20) 16 伤 + E23 (4,14)→(3,18) Thunder 14 伤 = 30 > 26）+ Kent 0/26（E7 crit/或 13+13）→ GAME OVER**（T4a 作废；E7 (3,21) 未动、E9 (3,20)、E19 (13,19)、E14 (10,15)、E23 (3,18)、E25→(3,8)、E26→(3,10)；新出现 (27,1,0,31,92)、(28,2,0,31,92)）。
  - **T2 v6（`t176_t2v6.py`，`002_t2`→`003_t3j.sav`）**：Eli→(6,23) ✓；Nils 原地 (8,23) 用 Pure water ✓（flag 0x2、2→1）；**Kent 留在 (3,21) 13 不治不动**；Pent 待命；do_end → EP：**Kent 0/26 阵亡（1 阵亡，规则允许）**（E7/E9 击杀）；**Hector 26→7**（E14 (10,15)→(11,15) 19 伤）；**Nils 14/14 存活 ✓（Pure water 生效）**；Eli 21 ✓；其余满 → **T3j（27 敌：E19 22@(11,19)（移近！）、E14 27@(11,15)、E7 28@(2,20)、E9 28@(3,19)、E23 21@(4,14)、E24 22@(2,14)、E25 28@(0,8)、E26 29@(0,10)、E5 (7,9)、E6 (8,10)、E8 (6,10)、E21 (16,22)、E22 (18,22)…）**。
  - **T3j = 目前最佳备选（1 阵亡 Kent、Nils 活、Hector 7、Eli 21@(6,23)）**。T3 问题：雪仍在下 → Hector 从 (6,19) 2 步内所有格都在 E19 (11,19) 射程 10 与 E14 (11,15) 射程 10 内（(4,19) 距 (11,19)=7、(5,18) 7、(6,17) 7、(8,19) 4 等）→ E19 22 + E14 19 连击必杀 26HP Hector（除非 E19/E14 改打别人，如打 Nils（PW 后 11 伤）或未命中）。T3 需在雪停前想办法：让 E19/E14 的靶子变成别人、或拖到雪停。
  - 已验证：Physic 单次治疗约 +19（7→26 满）；Hector 5 步内 2 步可达 (4,19)；(4,20)/(4,22)/(4,17) 在雪中不可达。


## R1373 第25章（Round 101/256）：**T3 成功撑过（T3j→T4b）：Hector 26 无伤、Nils 活、Eli 迁 (4,23) 脱射程；仅 Lyn 被 E9 打 14/30**；T4 首试 GAME OVER（Hector 被 E14 19 + E19 22 杀）；**雪仍在第4回合下（实测）→ 预计 T5 起停雪**
- **T3（`t179_t3j.py`，`003_t3j`→`004_t4b.sav`）**：Pent Physic 治 Hector 7→**26 满** ✓；Eli (6,23)→**(4,23)**（2 步雪地 ✓，Forest；距 E19 (11,19) 11 格 → 脱射程）；Hector 留 (6,19) 待命；others do_end → EP：
  - **仅 Lyn 掉血 30→14（E9 (3,19)→(4,19) 打 16）**；**Hector 26 ✓ 无伤**（E14 (11,15)→(10,15) 与 E19 (11,19)→(14,19) 的远程射击未命中/未打他）；Nils 14 ✓、Eli 21 ✓、其余满血；Kent 阵亡（1，T2）。
  - 敌推进：E7 (2,20)→**(3,20)**；E9→**(4,19)**；E14→**(10,15)**；E19→**(14,19)**；E23 (4,14) 不动；E24 (2,14) 不动；E21 (16,22)→**(12,22)**；E22 (18,22)→**(14,22)**；E5→(7,12)、E6→(8,13)、E8→(7,11)；E25→(3,8)、E26→(3,10)；新 **E27 28@(0,8)、E28 29@(0,10)**。
  - → **T4b（`ch25_r2_004_t4b.sav`，28 敌，1 阵亡 Kent）**：Eli 21@(4,23)、Hector 26@(6,19)、**Lyn 14/30@(5,20)⚠**、Oswin 39@(7,20)、Wil 29@(4,21)、Nils 14@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)。
- **天气实测（`t180_weather4.py`，T4b）**：雪仍在第 4 回合下（Lyn→(4,17) ✗、Eli→(4,20)/(5,21)/(4,21) ✗）→ 与 fireemblemwod「下雪回合 1-4、10-14、20-24、30+」一致 → **预计第 5 回合起雪停（T5-T9 晴，可正常移动）**。
- **T4 首试（`t181_t4.py` 作废/中止）**：Physic 目标 OCR 为 'Ln'（我的条件 'yn' 未匹配）→ 未治成、回退；Lyn→(4,22) 不可达（停在 (5,20)）→ 中止。
- **T4 v2（`t182_t4b.py`，→`005_t5b.sav`，作废 GAME OVER）**：Physic 治 Lyn 14→**30 满** ✓（target0 '14/30'）；Lyn→(6,22) 不可达；Wil→(6,20) 不可达；do_end → EP：**E14 (10,15) 打 Hector 19（26→7）+ E19 (14,19)→(10,19) 22 → Hector 0/26 阵亡 → GAME OVER**；Eli 21→6（E7 (3,20)→(3,22) 打）；E21→(9,22)、E22→(11,22)；E5→(7,15)、E6→(8,16)、E8→(7,14)；新 E29/E30 31@(2,0)/(1,0)（30 敌）。
- **T4 可达实测（T4b，雪中）**：Lyn (5,20)：(4,17)/(3,18)/(6,22)/(4,22) 全部 ✗ → 只有近格可走；**Lyn→(5,21)（1 步）** 预期安全：距 E9 (4,19)=4、E7 (3,20)=3、E14 (10,15)=11、E19 (14,19)=11 → **脱全部四个威胁** ✓。Wil (4,21)→(6,20) ✗（停在 (4,21)）。Hector (6,19)→(4,19) ✓（但 E9 占着）、(5,18)/(6,18) ✗。Eli (4,23)→(4,20)/(5,21)/(4,21) ✗。
- **T4 分析（下轮方案）**：E9 (4,19) Elfire 16 与 E7 (3,20) Short spear 16 都能打 Lyn (5,20) 与 Wil (4,21)；E14 (10,15) 19；E19 (14,19) 22（会前进到 (10,19) 等）。Hector (6,19) 26 会被 E9 16 + E14 19 (+E19 22) 连击 → 需让 E14/E19 的靶子不是 Hector 或未命中。**T4 v3 方案**：① Pent Physic 治 Lyn 14→30；② **Lyn→(5,21)**（唯一安全格）；③ **Wil→(3,22) 或 (2,21)**（脱 E9，仅 E7 可打 16 → 29→13 可活）；④ Hector 留 (6,19) 或 →(5,19)（距 E19 (14,19)=11 脱 Bolting，但 E14 10 + E9 邻 16 仍在）；⑤ 其余待命 → do_end → 若撑过 T4 → **T5 雪停** → 正常移动快速推进。
- **存档**：`003_t3j`（T3 起点，1 阵亡 Kent）；**`004_t4b`（T4 起点，最佳备选，1 阵亡 Kent、Hector 26 满、Lyn 14/30、Nils 活）**；作废 `005_t5b`（GAME OVER Hector）；作废/中止 `004_t4a`（GAME OVER）。


## R1374 第25章 攻略考证 + 重打（Round 102/256，用户指示「查攻略后这章重打」）：**超远射程法师 = 右下门前的 Bolting 魔道士（E19，射程 3-10、4 发）+ Boss 侧 Bishop 的 Purge（E14，3-10、4 发）**；攻略要点；**重开 restart-02（从 T1）**
- **用户问题「攻击范围超大的法师」**：就是 **Bolting（长弓/雷击类远程魔法书，射程 3-10）的魔道士 E19**（初始 (15,20)，即右下门前；中文攻略：「多注意一下右下门前的魔道士，他的攻击范围可不小」）以及 **Bishop 的 Purge（同为 3-10 射程，E14，初始 (13,13)）**。两者各只有 **4 发**，用完 E19 无武器（不能攻击）、E14 改用 Shine（1-2 格）。
- **攻略要点（来源：chinesearmormen 艾篇25A、rpgclassics ch25、fireemblemwiki）**：
  1. 本章下雪移动力大减；**建议「雪停后开始总进攻」**（雪：wod 1-4、10-14、20-24、30+；实测 T4 仍下雪 → 预计 T5-9 晴）。
  2. **分两队**：一队走建筑内（快速拿宝箱：Guiding Ring/Blue Gem/Talisman，**第 8-9 回合盗贼会来偷**），一队守下方/Merlinus。
  3. **Kenneth 魔防高 → 用物理单位打**（Aura，不移动，站王座 (21,4)；41HP；Bishop Lv13）。
  4. **Karel/Harken（第 9 回合结束判定）**：击倒 **≥2 个魔法系高位职业**（Sage E9 Elfire / Bishop E14 Purge / Druid）→ **Karel**（NPC，Eliwood/Lyn 说得）；否则 **Harken**（敌方 Hero，Eliwood/Hector/Marcus/Lowen/Oswin/Isadora 说得）。（rpgclassics 说「击倒 ≥3 个高位职业→Karel」，中文/wiki 说 ≥2 个魔法系高位 → 取 ≥2。）
  5. 增援（艾篇 Normal）：T2/T3 结束：左上飞龙×2（E25/E26、E27/E28）；T4 结束：右下阶梯 魔道士+修道士；T6 结束：右下萨满+魔道士、左下飞龙×2、上方阶梯萨满；T8 结束：上方阶梯魔道士、左边盗贼；T9 结束：Harken/Karel 出现。
  6. Boss 策略：物理单位（Hawkeye/Isadora/Oswin/Kent/Lyn/Wil 等）攻坚；Kenneth 魔防高，别用 Pent/Louise 魔法。
- **重打 restart-02（用户指示）**：ch25-restart-01 标 abandoned（保留 004_t4b 为 fallback）；新建 **`ch25-restart-02`**（save_prefix `ch25_r3_`），从 **T1（`ch25_r3_001_t1.sav` = 原 001_t1 拷贝）** 重打：
  - **r3 T1（`t184_r3t1.py`）**：Eli (6,21)→**(6,23)** ✓；Nils (8,21)→**(8,23)** ✓；**Kent 移动失败**（`L.select(4)` 因 HP 26/26 与 Hector 同 → 选中了 Hector，Kent 留 (3,21) 13）→ EP：E7 (3,16)→(3,19) 打 Kent 26→13；E19→(14,19)；E14→(10,15)：其余满 → **r3 T2（`ch25_r3_002_t2.sav`）**：Eli 21@(6,23)（Forest）、Hector 26@(6,19)、Lyn 30@(5,20)、Oswin 39@(7,20)、**Kent 13/26@(3,21)⚠**、Wil 29@(4,21)、Nils 14@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)（Elfire 22、Physic 10）、Merlinus 26@(1,19)；敌 25：E7 28@(3,19)、E9 28@(3,14)、E14 27@(10,15)、E19 22@(14,19)、E23 21@(4,14)、E24 22@(2,14)、E5 29@(7,6)、E6 28@(8,7)、E8 29@(6,7)、E10 23@(10,8)、E13 23@(13,9)、E18 23@(12,13)、E11 22@(19,16)、E12 22@(20,16)、E20 23@(16,20)、E21 28@(20,22)、E22 30@(21,22)、E1 22@(21,6)、E2 22@(20,10)、E3 23@(22,10)、E4 22@(21,10)、E15 25@(2,2)、E16 21@(1,2)、E17 21@(2,2)? hmm (3,2)、E0 41@(21,4)。
  - **r3 T2 起手**：Eli 已在 (6,23)（比 r2 T2 省一步）、Kent 13 在 (3,21)。可选路线：
    - **路线 A（0 阵亡尝试）**：Pent Physic 治 Kent 13→26；Kent→(5,21)；Nils 用 Pure water（+7 res）；其余待命 → EP 看 E14/E19 目标（风险：E14 19 + E19 22 = 41 > 26 → Hector 死，v4 已验证 T3g GAME OVER）。可试变体：Hector 留 (6,19) / 移 (6,20)/(5,19)（均仍在 E14/E19 射程 10 内）。
    - **路线 B（1 阵亡）**：Kent 留 13 不治 → E7/E9 杀 Kent（1 阵亡），Nils 纯水存活 → 与 r2 T3j 相同走势（T3 治 Hector 26、Eli→(4,23)、Hector 留 (6,19) → T4b）；T4 问题：E14 19 + E19 22 连击杀 Hector（除非 E14 miss / 改靶）。
  - **关键认知**：E14 的 Purge 每次对 Hector 19 伤、对低魔防者最痛（选 Hector）；E19 的 Bolting 22 伤，优先击杀（Hector 7 → 必杀）→ **只要 E14 打中 Hector，E19 就会补刀**。要保 Hector：E14 必须未命中/改靶（约 40-50%），或让 E19 打别人（如带纯水 Nils 11 伤、或更低 HP 的靶子）；或者**尽快推进到第 5 回合雪停**，用正常移动避开/击杀双狙击手（他们各只剩 3 发）。


## R1375 第25章 restart-02（Round 103/256）：**r3 T2 → r3 T3（0 阵亡！Hector 7、Kent 26 活、Nils 14 活（纯水）、Eli 21@(6,23)）**；r3 T3 两版（治 Hector 26 + Eli→(4,23)）均 **GAME OVER（Hector 被 E14 19 + E19 22 补刀、Kent 被打死）**
- **r3 T2（`t185_r3t2.py`，`ch25_r3_002_t2`→`ch25_r3_003_t3.sav`）**：Pent (5,23) Staff→Physic→**Kent 13→26** ✓（target0 '13/26'）；**Kent 移动失败**（`sel_pos(4,3,21)` 用 anchor=1/Hector：`L.select(1)` 因 HP 26/26 与 Merlinus/Kent 相同 → 误配 Merlinus → FAIL；Kent 留 (3,21) 26）；**Nils 原地 Item→Pure water→Use ✓**（flag 0x2、2→1、+7 res）。do_end → EP：
  - **Hector 26→7**（E14 (10,15)→(11,15) 19 伤）；**Nils 14/14 存活 ✓（纯水）**；**Kent 26 ✓ 未死**（E7→(2,20) 打他未果/未命中）；Eli 21 ✓；Lyn 30 ✓；其余满 → **r3 T3（27 敌、0 阵亡）**：E7 28@**(2,20)**、E9 28@**(3,19)**、E14 27@**(11,15)**、E19 22@**(15,20)**、E23 21@(4,14)、E24 22@(2,14)、E25 29@(0,8)、E26 28@(0,10)、E5 29@(7,9)、E6 28@(8,10)、E8 29@(6,10)、E21 28@(16,22)、E22 30@(18,22)、E10 23@(10,8)、E13 23@(13,9)、E18 23@(12,13)、E11 22@(19,16)、E12 22@(20,16)、E20 23@(16,20)、E1 22@(21,6)、E2 22@(20,10)、E3 23@(22,10)、E4 22@(21,10)、E15 25@(2,2)、E16 21@(1,2)、E17 21@(3,2)、E0 41@(21,4)。
- **r3 T3 首试（`t186_r3t3.py`，→`r3_004_t4.sav`，作废 GAME OVER）**：Physic 治 Hector 7→**26 满** ✓；Eli (6,23)→**(4,23)** ✓（脱 E19）；do_end → EP：**E14 (11,15)→(10,13) 打 Hector 19 → 7；E19 (15,20)→(11,19) 22 → 杀 Hector（0/26）；且 Kent 0/26（被打死/可能 E7 crit）→ GAME OVER**。敌推进：E7 (2,20)→(1,21)；E9 (3,19)→(4,19)；E21→(12,22)、E22→(14,22)；E25→(3,8)、E26→(3,10)；新 E27/E28 31@(1,0)/(2,0)（cls92）；30 敌。
- **r3 T3 v3（`t187_r3t3v3.py`，→`r3_004_t4v3.sav`，作废 GAME OVER）**：Physic 治 Hector→26 ✓；**Lyn→(5,21) 失败**（OCR 把菜单写成 'Wait.'，`'Wait' in parts` 为 False → choose_wait_verify 回退 → Lyn 仍 (5,20)）；Hector→(5,20) 因 Lyn 占着而不可达 → Hector 仍 (6,19)；do_end → 同样 **Hector 0 + Kent 0 → GAME OVER**（同样 E14→(10,13)、E19→(11,19)）。
- **工具教训**：
  1. **`'Wait' in parts` 不可靠**：OCR 会把菜单项写成 `'Wait.'`/`'Wait,'`/`'Waie'` → 漏判导致回退（Lyn 没移成）。应改用「token 以 'wait' 开头」或直接 Up+A（Wait 是菜单最后一项）+ 验 flag 0x40。
  2. **`L.select(idx)`/anchor 会因同 HP 误配**：r3 T2 中 `L.select(1)`（Hector 26/26）匹配到 Merlinus（也 26/26）→ FAIL；Kent 26/26 与 Hector 同 HP → `L.select(4)` 误选 Hector。**attacked/acted 单位不能被 L.select 找到**（t171 教训）。→ 用**唯一 HP 的 anchor**（Lyn 30/30、Oswin 39/39、Wil 29/29）或 sel_pos 带位置 + 检查 pos。
  3. `L.select(2)`（Lyn，30/30 唯一）可作稳定 anchor（实测 ✓ "found:seize throne,plain,lyn"）。
- **下轮 r3 T3 方案（重载 `ch25_r3_003_t3.sav`，0 阵亡）**：
  - **v4**：① Pent Physic 治 Hector 7→26；② **Lyn (5,20)→(5,21)**（用修好的 Wait 判定；安全：距 E9 (3,19)=4、E7 (2,20)=4、E14=12、E19=11）；③ **Hector (6,19)→(5,20)**（2 步雪地 ✓ 4≤5；在 (5,20) 仅 E19 (15,20) 能打（dist 10，22 伤：26→4 ✓ 活），E14 距 11 打不到 ✓，E9/E7 距 3 打不到 ✓）；④ 其余待命 → do_end：期望 Hector 4 存活、E19 浪费 1 发；Kent 则需避开 E7/E9（Kent 26@(3,21) 被 E7 13+E9? 威胁；可 d 或移 (5,21)?? Lyn 占了；让 Kent 留 (3,21) 或移 (2,21)/(1,21)：E7 (2,20) 仍可打…）→ 若撑过 T3 → T4 → **T5 雪停**。
  - 备选：Hector→(4,19)（脱 E14/E19，但 E9 16 + E7/E23 风险，T4a 曾死）+ 用 Lyn/Wil 攻击 E9 压制（但 E9 反击会打残，且 E9 会补刀残血者）。


## R1376 第25章 restart-02（Round 104/256）：**r3 T3 v4 失败（GAME OVER：Hector 移 (5,20) 被 E14 (10,15) 10 格 19 + E19 (11,19) 22 连杀；Kent 被 E7 (1,21) 13 + E9 (3,20) 16 双打 29>26 杀）**；→ r3 T3 无安全格：E14/E19 在 T3 会合围整片可达区
- **r3 T3 v4（`t188_r3t3v4.py`，`ch25_r3_003_t3`→`ch25_r3_004_t4b.sav`，作废 GAME OVER）**：修好 Wait 判定（Up+A，token 前缀）→ Lyn (5,20)→**(5,21)** ✓；Pent Physic 治 Hector 7→**26 满** ✓；Hector (6,19)→**(5,20)** ✓（锚 anchor=5 Wil 29/29 唯一 HP ✓ 成功）；do_end → EP：
  - **E14 (11,15)→(10,15)**；对 (5,20) 距离 5+5=**10** → 打 **19**（★之前误算成 11 格以为打不到；E14 移到 (10,15) 后正好 10 格在射程内！）；Hector 26→7?? 或先 E19：**E19 (15,20)→(11,19)**，对 (5,20) 距离 6+1=7 ✓ → **22** → 26-22=4 → E14 -19 → **Hector 0/26 阵亡 → GAME OVER**
  - **Kent 0/26**：E7 (2,20)→**(1,21)**（13）+ E9 (3,19)→**(3,20)**（16）= 29 > 26 → 双打致死（Kent 26 也不够）。
  - 敌推进：E7→(1,21)；E9→(3,20)；E14→(10,15)；E19→(11,19)；E21→(12,22)；E22→(14,22)；E25→(3,8)；E26→(3,10)；E5→(7,12)；E6→(8,13)；E8→(7,11)；新 E27/E28 31@(1,0)/(2,0)（30 敌）。
- **T3 安全格分析**：T3 起：E14 会到 **(10,15)**（或 (10,13)）、E19 会到 **(11,19)**（(15,20) 起始亦覆盖 10 格）。Hector 从 (6,19) 雪中 2 步可达格：(4,19)、(5,19)、(5,20)、(5,21)?? (5,21) 不可达来自 (6,19)（3 步）、(6,20)、(6,21)、(7,18)、(7,19)、(8,19)…：逐一核对：
  - (5,20)：距 (10,15)=10 ✓ in（19）+ 距 (11,19)=7 ✓ in（22）→ 死。
  - (4,19)：距 (10,15)=10 ✓ in（19）+ 距 (11,19)=8 ✓ in（22）→ 死（且 E9 邻 16）。
  - (6,20)/(6,21)/(5,19)/(7,19)/(8,19)：距 (10,15)/(11,19) 均 ≤10 → 死。
  - **真正安全区**：距 (10,15) ≥11 且距 (11,19) ≥11：仅 **左下角 (3,21)/(3,22)/(2,21)/(2,22)/(1,21)/(1,22)/(3,23)…**（(3,22)：距 (10,15)=8+7=15 ✓、距 (11,19)=8+3=11 ✓；且 E7/E9 雪中够不到）；**Hector 雪中 2 步到不了**。
  - ⇒ **r3 T3（0 阵亡、Hector 7）从 T3 起无解（除非 T3 EP 中 E14/E19 至少一个 miss 或改靶）**；类似 r2 T3f（Hector 7）的情况。
- **r3 T3 尝试记录（从 `ch25_r3_003_t3.sav` 起，0 阵亡）**：
  - 首试（t186）：Physic 治 Hector 26；Eli→(4,23) → EP：E14→(10,13) 19 + E19→(11,19) 22 杀 Hector；Kent 死 → GAME OVER。
  - v3（t187）：只治 Hector；Lyn→(5,21) 失败（OCR 'Wait.'）→ GAME OVER（同上）。
  - v4（t188）：Lyn→(5,21) ✓；Hector→(5,20) → EP：E14 (10,15) 19 + E19 (11,19) 22 杀 Hector；Kent 死 → GAME OVER。
- **下轮思路**：
  1. 回 **r3 T2（`ch25_r3_002_t2.sav`，0 阵亡）** 改路线：① 修好 sel_pos（anchor=2 Lyn 30/30 唯一 HP）把 **Kent→(5,21)** 与 Physic→Kent 26 都做成（r3 T2 时 Kent 移失败过；移开后 Kent 不挨 E7/E9 双打）；Nils 纯水；Eli 已在 (6,23)；Hector 留 (6,19) → EP 看 E19/E14 目标（期望 E19 打 Nils 11 伤→3、E14 打 Hector 19→7）→ 若如此 T3 又是 Hector 7、Kent 26（但 Kent 在 (5,21) 更安全：距 E7 (2,20)=3、距 E9 (3,19)=4 都打不到！）→ T3：Hector 治 26 后仍需躲 E14/E19…（同 r3 T3 困局）。
  2. 关键仍是：**T3 起 E14+E19 的 19+22 对 26HP Hector 必杀**。要么 T3 EP 让其一 miss/改靶（RNG 变体：改变行动顺序/多走位可换 RNG 序列），要么**在 T2 就把 E19 或 E14 的弹药/目标耗在别人身上**（E19 只剩 3 发、E14 剩 3 发：T2/T3/T4/T5 各 1 发）。
  3. 一个可能：**T3：Hector 留 (6,19) 不做「治满」而是保证 E19 的 killable 目标是最低 HP 的别人**：hmm 例如让 Nils（纯水，11 伤→3）或某个残血单位成为最低 HP 靶子（E19 的「可击杀→最低 HP」逻辑）：若 Hector 26（不可击杀），E19 会打最低 remaining 的（Nils 3 / Louise 6 / Hector 4…）。
  4. 或试 **T3：Hector→(4,19)**（距 E14 (10,15)=10 in、距 E19 (11,19)=8 in）hmm 仍 in — 不动点。


## R1377 第25章 restart-02（Round 105/256）：**r3 T3 v5 GAME OVER（Hector 被 E14 (11,15)→(10,13) 19 + E19 (15,20)→(14,19) 22 杀；Kent 移到 (2,21) 仍被 E7 (1,20) 13 + E9 (3,20) 16 双打 29>26 杀）**；**E14 对 Hector 5/5 命中（命中率很高，~85%+）** → 靠「E14 miss」过 T3 不现实
- **r3 T3 v5（`t189_r3t3v5.py`，`003_t3`→`r3_004_t4c.sav`，作废 GAME OVER）**：Physic 治 Hector 7→**26 满** ✓；Eli (6,23)→**(4,23)** ✓；**Kent (3,21)→(2,21)** ✓（anchor=2 Lyn 30/30 唯一 HP，sel_pos 成功；1 步）→ do_end → EP：
  - **E14 (11,15)→(10,13)** 打 Hector 19 → 7；**E19 (15,20)→(14,19)** 打 Hector 22 → **Hector 0/26 阵亡**
  - **Kent (2,21) 0/26**：E7 (2,20)→**(1,20)** 13 + E9 (3,19)→**(3,20)** 16 = 29 > 26 → 双打致死（Kent 移到 (2,21) 仍被 E7/E9 追到）
  - 敌推进：E7→(1,20)、E9→(3,20)、E14→(10,13)、E19→(14,19)、E5→(7,12)、E6→(8,13)、E8→(7,11)、E21→(12,22)、E22→(14,22)、E25→(3,8)、E26→(3,10)、新 E27/E28 31@(1,0)/(2,30)（30 敌）。
- **r3 T3 四版全灭总结（从 003_t3，0 阵亡起）**：
  - t186：Physic→Hector 26；Eli→(4,23) → E14 (11,15)→(10,13) 19 + E19 (15,20)→(11,19) 22 杀 Hector；Kent (3,21) 死。
  - t187：只治 Hector（Lyn→(5,21) 失败，OCR 'Wait.'）→ 同上。
  - t188：Lyn→(5,21) ✓；Hector→(5,20) → E14→(10,15) 19（(5,20) 距 10）+ E19→(11,19) 22 杀 Hector；Kent 26 死（E7 (1,21) 13 + E9 (3,20) 16）。
  - t189：Eli→(4,23)；Kent→(2,21) → E14→(10,13) 19 + E19→(14,19) 22 杀 Hector；Kent 死（E7 (1,20) 13 + E9 (3,20) 16）。
  - **观察 E14 对 Hector 的命中：T2 1/1 + T3 4/4 = 5/5（连续命中！）** → E14（Purge hit 65?）对 Hector（avoid 低）命中率约 85-95%，靠 miss 过 T3 不可行。
- **★核心困局**：T3-T4：Hector 26 被 E14 19 + E19 22 = 41 连击必死（无论站哪、治不治满）；且 Kent 26 被 E7 13 + E9 16 = 29 连击必死（(3,21)/(2,21)/(5,21) 等都被追）。→ 需另找解法：
  1. **让 E19 的靶子变成更低 HP 的别人**（E19 逻辑：可击杀→最低 HP）：若某单位（如 Nils）在 E19 出手前 HP ≤ 6 且可被 1 发击杀（如 Nils 3），E19 会优先杀他（Nils 死=1 阵亡，规则允许）→ Hector 7 可活。Nils 有纯水（14→3~4）但那是「受伤后」；如何让 Nils 在 E19 前人为掉到 ≤6？hmm 难。
  2. **让 E14 改靶**：E14 是最痛伤害+最低 remaining 目标（Hector res 最低 19 伤 / 或纯水 Nils 3 剩余）；若把 Hector 挡住/拉走不可行；给 Hector 纯水（+7 res → 19→12）但 Nils 只剩 1 瓶且需相邻才能 Trade（Nils (8,23) ↔ Hector (6,19) 不相邻）。
  3. **T3 前把 E14/E19 弹药耗掉或击杀**：T3-T4 雪中打不到（8-10 格）；T5 雪停后才能（各剩 3 发：T2/T3/T4 各 1）。
  4. **硬拖**：T4（雪? 预计 T5 停）撑到 T5 雪停：正常移动 5-7 格：可冲上去先杀 E19（22HP）/E14（27HP）。→ 需要 T3/T4 各「让 E14 miss」或「让 E19 打别人」——命中率很高，得靠 RNG 变体或换路线。
  5. **回 r2 路线**：`ch25_r2_004_t4b.sav`（1 阵亡 Kent、Hector 26、Lyn 14/30、Nils 14 活、Eli (4,23)）→ T4 已到（雪最后回合）：T4 需 E14 miss 或改靶；T5 雪停后正常移动总攻。
- **下轮**：在 r3 T3（或 r2 T4b）试「RNG 变体」：每次改行动顺序/多走位（甚至让不同人待命）重打，检验 E14 是否 miss / E19 是否改打 Nils；每次约 4 分钟。或直接试 r2 T4b 的 T4（E14 若 miss → Hector 26-22=4 活 → T5 雪停总攻）。


## R1378 第25章 restart-03（Round 106/256）：**新思路「把 Hector 藏到 (6,23)（Forest）脱双狙击手」→ r4 T1 零伤害、r4 T2→r4 T3（1 阵亡 Kent；Hector 26 满安全、Nils 纯水 6、Eli (4,23)）**；r4 T3：Physic 治 Nils 14 后全员待命 → EP：**E19 (13,19)→(10,19) 打 Eli (4,23) 10 格 22 ≥ 21 → Eliwood 阵亡 → GAME OVER**（r4_004_t4 作废）
- **restart-03（`ch25-restart-03`，save_prefix `ch25_r4_`）从 T1 重开**：copy `ch25_r3_001_t1.sav`→`ch25_r4_001_t1.sav`。
- **r4 T1（`t190_r4t1.py`）**：Eli (6,21)→**(6,23)** ✓；**Hector (6,19)→(6,21)** ✓（2 步雪地）；**Kent (3,21)→(5,21)** ✓；Nils (8,21)→(8,23) ✓；do_end → **EP 零伤害！！**（全员满血：Eli 21@(6,23)、Hector 26@(6,21)、Lyn 30@(5,20)、Oswin 39@(7,20)、Kent 26@(5,21)、Wil 29@(4,21)、Nils 14@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)）；敌 25：E7 28@(3,19)、E9 28@(3,14)、E14 27@(10,15)、E19 22@(14,19)、E23 (4,14)、E24 (2,14) 等 → **r4 T2（ch25_r4_002_t2.sav）**。
- **r4 T2（`t191_r4t2.py`）**：Eli (6,23)→**(4,23)** ✓；**Hector (6,21)→(6,23)** ✓（Forest；距 E14 (10,15)=12、距 E19 (14,19)=12 → 脱双狙击手）；Nils 原地 Item→Pure water ✓（flag 0x2、2→1）。do_end → EP：
  - **Kent (5,21) 0/26 阵亡（1 阵亡，规则允许）**：E19 (14,19)→(13,19) 打 22 → 4；E7 (3,19)→(3,21) 打 13 → 死。
  - **Nils 14→6（-8）**：E14 (10,15) 打 Nils（PW 后 19-4-7=8 ✓）；Nils 存活 ✓（PW）。
  - **Hector 26 ✓ 无伤（(6,23) 安全）**；Eli 21 ✓；其余满 → **r4 T3（ch25_r4_003_t3.sav，27 敌）**：E7 28@(3,21)、E9 28@(3,19)、E14 27@(10,15)、**E19 22@(13,19)**、E23 21@(4,14)、E24 22@(2,14)、E25 29@(0,8)、E26 28@(0,10)、E5 (7,9)、E6 (8,10)、E8 (6,10)、E21 (16,22)、E22 (18,22)、E10 (10,8)、E13 (13,9)、E18 (12,13)、E11 (19,16)、E12 (20,16)、E20 (16,20)、E1-4、E15-17、E0。
- **r4 T3（`t192_r4t3.py`）**：Pent Physic 治 Nils 6→**14 满** ✓；其余待命（Hector 留 (6,23)）；do_end → EP：**E19 (13,19)→(10,19)（前进 3 格）打 Eli (4,23)（dist 6+4=10 ✓）22 伤 ≥ 21 → Eliwood 0/21 阵亡 → GAME OVER**（r4_004_t4 作废）。其它：E7→(3,22)、E9 (3,19) 不动、E14 (10,15) 不动；E21→(12,22)、E22→(14,22)；E25→(3,8)、E26→(3,10)、E5→(7,12)、E6→(8,13)、E8→(7,11)；新 E27/E28 31@(1,0)/(2,0)（30 敌）。
- **★关键认知（r4 线）**：
  1. **Hector 的绝对安全位 = (6,23)（Forest）**：距 E14 (10,15)/(11,15)/(10,13) = 12/13/14、距 E19 (14,19)/(15,20)/(13,19) = 12/12/11 → 全脱！即使 E19 前进到 (10,19)：dist=10 → 22 伤 → 26→4 ✓ 活（不可击杀）。**Hector 26 可在 (6,23) 站稳**。
  2. **Eli 的危机**：Eli 21 HP 会被 E19 的 22 一击杀（killable）；E19 射程 10 + 移动 5 = **有效半径 15**：T3 E19 在 (13,19) 时 Eli 在 (4,23)（dist 13）仍会被 E19 移到 (10,19) 追到（dist 10）。→ **T3 时 Eli 必须让 E19 打别人（更低 HP 的可击杀目标）**，或 Eli 在 T3 前离开 E19 的 15 半径（做不到：(1,23) dist 16 但 3 步雪地不可达）。
  3. **让 Nils 当靶**：Nils 带纯水 6 HP（killable：11 ≥ 6，且 6 < Eli 21）→ 若 T3 不给 Nils 治疗（留 6），E19 的可击杀目标：Nils(6)、Eli(21) → **最低 HP 的 Nils(6) 优先** → E19 杀 Nils（1 阵亡，允许）→ Eli 存活！但 r4 里 Kent 已死（1 阵亡）→ 再死 Nils = 2 阵亡违规。→ **需要 T2 保住 Kent**（r4 T2 中 Kent 死于 E19 22 + E7 13）。
  4. r4 T2：Kent 26@(5,21) 被 E19 (13,19) 22 + E7 (3,21) 13 杀；若 Kent 能站得更远（E19 的 15 半径外：如 (1,21)？E19 (14,19)→15: (1,21) dist 15 hmm=in hmm: (2,21): 12+2=14 in hmm: 不行）或 E19 打别人… hmm: T2 中 E19 的 15 半径（(14,19) 起）覆盖 (5,21) 及左下一带 → Kent 难保；或把 Kent 移 (1,21) 并希望 E19 不打他（E19 killable? Kurt 26: 22 no；若 E19 选「最大伤害」=22 → 可能打 Kent；选「最低剩余」→ Nils(3)…）。
  5. 下轮：**r4 T3 v2**：不治 Nils（留 6）→ E19 杀 Nils（若 Kent 已死则 2 阵亡→违规 hmm:）…；或 **回 r4 T2 改**：让 Kent 免死（换 T1 时 Kent 位置/或用 Pent 治+移）、或让 Nils 在 T2 直接被杀（1 阵亡）→ T3：E19 的 killable 只剩 Eli… hmm: 
  6. **另一种思路：T2 让 Eli 留在 (6,23)、Hector→(4,23)**：Eli (6,23) 距 E19 (14,19)=12 → T2 安全；T3：E19 (13,19)→(10,19)：Eli (6,23) dist 8 ✓ in → 22 ≥ 21 杀 hmm: 同样。
  7. **Eli 只能靠「E19 被更低 HP 的靶子吸引」或「E19 被击杀/耗弹」**：E19 剩 3 发（T2 1 发）；T4/T5 各 1 发 → T5 雪停后（正常移动）能冲上去杀 E19（22HP，物理/A 高伤）→ 所以 T3 撑过是关键（T4 也要撑过，E19 打 Eli 仍 22≥21 → T4 Eli 仍需「正被 E19 打」之外…）hmm: T4: E19 若还在：Eli 会再被追；→ 理想：E19 的 T3/T4 两发都打在 Nils（若 Nils 活：第一次 6→死?）或打别人（miss）…。
  8. **总结**：r4 线最有希望（T1 零伤害、Hector 安全位 (6,23) 已成立），瓶颈在 **Eli 被 E19 的 22 伤追杀** → 下一步要解决「保住 Eli」：让 E19 优先打 Nils（需 Kent 不死 & Nils 留 6 HP）或 E19 miss。


## R1379 第25章 restart-03（Round 107/256）：**T2 复打（Kent 仍死、状态同 r4 T3）；T3 困局分析：E19 在 (13,19) 对可击杀目标 {Eli 21, Nils 6/14} 必选最低 HP → 保 Eli 只能靠 E19 未命中（~20%）或让 Nils 先死（需 Kent 活）**
- **r4 T2 复打（`t194_r4t2b.py`，`ch25_r4_002_t2`→`r4_003_t3b.sav`）**：r4 T2 时 Kent 其实已是 26/26@(5,21)（r4 T1 已移到 (5,21) 且无伤）；Pent 的 Physic 选择失败（sel_pos(10,5,23) 的 anchor=2 选到的单位菜单为 Rescue/Item/Trade/Wait——非 Pent；e.g. 选中了 Kent/Louise；未治疗、无影响）；Kent→(2,21) 的 sel_pos 失败（anchor 问题）→ Kent 留 (5,21)；Eli→(4,23) ✓；Hector→(6,23) ✓；Nils 纯水 ✓ → EP：**Kent (5,21) 0/26 又死**（E19 (14,19)→(13,19) 22→4 + E7 (3,19)→(3,21) 13）；Nils 14→6（E14 (10,15) 8）；Hector 26 无伤；Eli 21 → **r4 T3b = 与 r4 T3 同态**（27 敌：E7 (3,21)、E9 (3,19)、E14 (10,15)、E19 (13,19)、E21 (16,22)、E22 (18,22)、E25 (0,8)、E26 (0,10)…；1 阵亡 Kent）。
- **T3 困局分析（r4 T3 状态：Hector 26@(6,23)、Eli 21@(4,23)、Nils 6@(8,23)、E19 22@(13,19)、E14 27@(10,15)）**：
  - E19 选择逻辑：可击杀（dmg ≥ HP）→ 最低 HP；否则最大伤害。T3 时在 E19 有效半径（移 5 + 射程 10 = 15；Eli (4,23) 距 (13,19)=13）内：
    - 若 Nils 6（不治）：可击杀 = {Nils 6 (11伤), Eli 21 (22伤)} → 最低 HP = **Nils → E19 杀 Nils**（若 Kent 已死 → 第 2 阵亡 → 违规 ✗）。
    - 若 Nils 治到 14：可击杀 = {Eli 21} → **E19 → Eli（22 ≥ 21）** → 未命中才有救（~20%）。
  - ⇒ **保 Eli 的两条路**：① **E19 的 T3 射击未命中 Eli**（~20%）：T3 撑过；T4：E19 (10,19) 仍会追 Eli（(4,23) 距 10 内；(2,23) 距 12 但 E19 可移 2 → (8,19) 10 格）→ T4 也需 miss (~20%) → T5 雪停总攻（合计 ~4%/次）；② **T2 让 Kent 活（0 阵亡）**：T3 **不治 Nils（留 6）** → E19 杀 Nils（1 阵亡，允许）→ Eli 活 ✓；T4：E19 → Eli（需 miss ~20%）→ T5 雪停！→ 所以 T4 的 1 次 miss 即可（~20%）。
  - **r4 T2 保 Kent 的尝试**：Kent 26 在 (5,21)/邻近都会被 E19（(14,19)→(13,19) 22）+ E7 (3,19)→(3,21) 13 双打（29>26）。→ 要么 Kent 站到 E19 半径外（E19 (14,19)：15：hmm (2,21) dist 14、(1,21) 15 都 in；hmm 全左下一带都在 15 内），要么 E19 的 T2 目标不是 Kent（E19 T2：无 killable 时按「最大伤害 22」；候选 tie: Kent/Lyn/Oswin/Wil/Louise/Hawkeye…）。→ 需要换 RNG/走位让 E19 T2 打别人（e.g. hmm: 把 Kent 移开 + 其他人可选）。
  - **另一条**：T2 让 Nils **直接死**（不用纯水：E19 17 伤 kill Nils = 1 阵亡；Kent 须活）→ T3：E19 的 killable 只剩 Eli → 需 miss…
- **其他观测**：T3 时若 Nils 留 6 且 E19 杀 Nils：E14 仍会打 Lyn/Oswin/Louise 等（-19）；E7 (3,21) 会打 Wil (4,21) 16 → 13 或 其他。


## R1380 第25章 restart-03（Round 108/256）：**r4 T3 第二版（RNG 变体：Wil→(3,22)）仍 GAME OVER：E19 (13,19)→(10,19) 22 杀 Eli (4,23)；E19 对 Eli 命中 2/2（t192/t195）**
- **r4 T3 v2（`t195_r4t3v2.py`，`ch25_r4_003_t3`→`r4_004_t4d.sav`，作废 GAME OVER）**：Pent Physic 治 Nils 6→14 ✓；Wil (4,21)→**(3,22)** ✓（换 RNG 的走位）→ do_end → EP：**E19 (13,19)→(10,19) 打 Eli (4,23) 22 ≥ 21 → Eliwood 0/21 阵亡 → GAME OVER**（与 t192 相同）。其它：E7 (3,21)→(4,21)（未造成伤害）、E9 (3,19) 不动、E14 (10,15) 不动；E21→(12,22)、E22→(14,22)；E5→(7,12)、E6→(8,13)、E8→(7,11)；E25→(3,8)、E26→(3,10)；新 E27/E28 31@(1,0)/(2,0)（30 敌）。
- **观察汇总**：E19 对 Eli 的 T3 射击：t192 hit、t195 hit → **2/2 命中**（对 21HP Eli 的 Killing blow 概率很高）→ 「靠 E19 miss 过 T3」不现实。
- **⇒ 唯一可行：让 Nils（纯水 6）当 E19 的靶**（killable：11 ≥ 6 且 6 < Eli 21 → 最低 HP 优先）：E19 杀 Nils = **1 阵亡（规则允许）**，Eli 活 ✓。**前提：T2 结束时 Kent 不能死（0 阵亡）**。r4 T2 中 Kent 26@(5,21) 被 E19 (14,19)→(13,19) 22（→4）+ E7 (3,19)→(3,21) 13 杀（29 > 26）；E19 的「移 5 + 射程 10 = 15」覆盖左下一带（(5,21) 11、(2,21) 14、(1,21) 15 都 in）→ 换位置躲不掉，只能靠 E19 在 T2 的目标不是 Kent（或 miss）。
- **下轮**：
  1. **r4 T2 变体（换 RNG/走位）** 争取 Kent 活：① 行动顺序/走位变化（如 Kent→(6,21)/(4,22)/(4,20) 等）；② 让 E19 的 T2 目标变成别人（无 killable 时它按最大伤害 22：tie 含 Kent/Lyn/Oswin/Louise/Hawkeye/Nils）——hmm: 试不同走位看 E19 打谁（如让 Nils 站得更靠前/或让 Louise/Lyn 更 "诱人"）。
  2. 若 T2 0 阵亡 → T3：**不治 Nils（留 6）** → E19 杀 Nils（1 阵亡）→ Eli 活；T4：E19 剩 2 发：唯一 killable 剩 Eli 21 → 需 miss（或 hmm: T4 让 Eli 到 (2,23)/(3,23)… 仍在 E19 半径）。
  3. 也可试：T2 让 Nils **死**（不用纯水；E19 17 杀 Nils = 1 阵亡；Kent 须活）→ T3：E19 的 killable 只剩 Eli（需 miss）→ 不优。
  4. 或回 r2 线 `ch25_r2_004_t4b.sav`（1 阵亡 Kent、Hector 26@(6,19)、Lyn 14/30、Nils 14、Eli (4,23)、E19 (14,19)、E14 (10,15)、E7 (3,20)、E9 (4,19)）打 T4：Physic 治 Lyn 30；Lyn→(5,21)；Wil→(3,22)；Hector 留 (6,19) → 看 EP（E14 19 + E19 22 对 26HP Hector… 需 miss/改靶）→ 撑过 T4 → T5 雪停。


## R1381 第25章 restart-03（Round 109/256）：**重大突破——r4 线连过 T3/T4/T5 三回合（0 阵亡到 T5 末）：T3 Eli→(2,23) 脱 E19 射程；T4 0 阵亡；T5 0 阵亡**；但 T5 EP：**Kent 与 Nils 双亡（2 阵亡 → 违规）**，T6 两版（`006_t6`/`006_t6b`）作废
- **r4 T2c（`t196_r4t2c.py`，`ch25_r4_002_t2`→`r4_003_t3c.sav`）**：Eli (6,23)→**(4,23)** ✓；Hector (6,21)→**(6,23)** ✓；**Kent (5,21)→(6,22)** ✓（新安全位：E7 (3,19) 距 6、E9 距 6、E14 (10,15) 距 11、E19 (14,19) 距 11 → 脱全部）；Nils 原地 Pure water ✓ → EP：**零伤害！！全员满血**（Kent 26 活、Nils 14、Hector 26、Eli 21）→ **r4 T3c（`ch25_r4_003_t3c.sav`，0 阵亡、全员满、27 敌：E7 28@(3,20)、E9 28@(3,19)、E14 27@(10,15)、E19 22@(15,20)、E23 (4,14)、E24 (2,14)、E25/E26 (0,8)/(0,10)、E5 (7,9)、E6 (8,10)、E8 (6,10)、E21 (16,22)、E22 (18,22)…）**。
- **r4 T3c（`t197_r4t3c.py`）**：**Eli (4,23)→(2,23)** ✓（脱 E19 (15,20) 射程：dist 13+3=16 ≥16 ✓；E19 移 5 + 射程 10 = 15 → (2,23) 在半径外 ✓✓）；其余待命 → EP：**Nils 14→5（E14 或 E19 的 9 伤）**；**Eli 21 ✓、Hector 26 ✓、Kent 26 ✓ 无伤** → **r4 T4e（`ch25_r4_004_t4e.sav`，0 阵亡）**：E7 28@(1,20)、E9 28@(2,21)、E14 (10,15)、E19 (14,19)、E21 (12,22)、E22 (14,22)、E5 (7,12)、E6 (8,13)、E8 (7,11)、E25→(3,8)、E26→(3,10)、新 E27/E28 29/28@(0,8)/(0,10)（29 敌）。
- **r4 T4e（`t198_r4t4e.py`）**：Physic 治 Nils 5→**14 满** ✓；其余待命 → EP：**Eli 21→1（E9 16 + 4 或 E9 两击??；Eli 1/21 活）**；**Nils 14→4**（E14/E19 打）；Hector 26 ✓、Kent 26 ✓、其余满；**0 阵亡** → **r4 T5（`ch25_r4_005_t5.sav`）**：Eli 1/21@(2,23)⚠、Nils 4/14@(8,23)、Hector 26@(6,23)、Kent 26@(6,22)；31 敌：E7 28@(1,22)、E9 28@(2,21)、E14 (10,15)、E19 22@(15,20)、E5 29@(7,15)、E6 28@(8,16)、E8 29@(7,14)、E21 28@(9,22)、E22 30@(11,22)、E23 (4,14)、E24 (2,14)、E25 (6,8)、E26 (6,10)、E27 (3,8)、E28 (3,10)、E29 21@(22,17)、E30 23@(22,19)（新：东阶梯）…。
- **r4 T5（`t200_r4t5.py` 第一版 / `t201_r4t5b.py` 第二版）**：Physic 治 **Eli 1→21 满** ✓（+20）；Eli (2,23)→**(1,23)** ✓（脱 E7/E9/E14/E19 射程）；第二版 Nils→(7,23)（仍被 E19 追到）→ EP：**Eli 21 ✓ 存活**；**Kent 0/27 阵亡（E5 wyvern (7,15)→(6,21) 打 + E7 (1,22)→(4,22) 打；Kent 已升 Lv11 27HP）**；**Nils 0/14 阵亡（E19 (15,20)→(12,19) 打 11；或 E14）** → **2 阵亡 → 违规**（r4_006_t6 / r4_006_t6b 作废）；敌推进：E5→(6,21)、E6→(8,21)、E7→(4,22)、E8→(4,21)、E9→(2,24)、E19→(12,19)、E21→(8,23)、E22→(9,22)、E25→(7,14)、E26→(7,16)、E27→(7,11)、E28→(7,13)、E29→(17,17)、E30→(17,19)。
- **★重大认知**：
  1. **Eli 的安全位：距 E19 ≥16**：T3c 时 E19 (15,20)：**Eli→(2,23)（dist 16）✓ 脱 E19**；T4e 时 E19 (14,19)：**Eli (2,23)（dist 13+3=16）✓ 仍脱**（T4 EP 只有 E9 打到 Eli 16 + 4）。→ 前几轮「Eli 无处可逃」被推翻：**Eli 可在 (2,23) 站住**（E9/E7 会打他但 E19 追不到）。
  2. **E19 的推进规律**：T2/T3 追 Eli 时到 (10,19)；T4e 时 E19 在 (14,19)（退）；T5 时 (15,20)；T5 EP 它 (15,20)→(12,19)。→ E19 的 15 半径在 (15,20) 时只够到 (2,23)?? hmm: (15,20)→(2,23): 13+3=16: 出 ✓。
  3. **雪暴：T5 仍在下雪（实测 t199：Lyn→(4,17) ✗、Oswin→(5,18) ✗、Wil→(4,18) ✗、Eli→(2,20) ✗）** → 与 wod「1-4」不同；可能「1-5 下雪，6-9 停」（wiki：every fifth turn）→ **T6 待测（可能雪停！）**。
  4. **T5 的威胁**：E5（wyvern，Steel lance，从 (7,15) 飞 7 格到 (6,21)）、E6（wyvern →(8,21)）、E8（→(4,21)）、E21/E22（→(8,23)/(9,22)）——**飞龙不受雪影响、mov 7**，T5 起大量涌入；Kent (6,22) 被 E5（(6,21) 邻）+ E7（(4,22) 距 2）双打；Nils 4 被 E19/E14 追。
- **下轮（T5 重打 v3，回载 `ch25_r4_005_t5.sav`）**：① Physic→Eli 21；② Eli→(1,23)；③ **Kent→(7,21)**（从 (6,22) 1+1=2 步 ✓，cost 6 ≤ 7；避开 E5 的 (6,21) 邻位?? hmm: E5→(6,21) 仍邻 (7,21) 可打 1 下；E7 (1,22) 打不到 (7,21)（距 7）→ Kent 26-18>0 活）；④ **Nils 留 (8,23) 放生（=1 阵亡，规则允许）** → T6：1 阵亡（Nils）、Kent 活 ✓；⑤ T6：**测天气**（可能雪停）→ 若晴：正常移动 5-7 格总攻（先杀 E19/E14/E9/E23/E24/E5-E8/E21/E22；物理打 Kenneth；T9 前定 Karel/Harken）。


## R1382 第25章 restart-03（Round 110/256）：**r4 T5 v3 GAME OVER：Eli→(1,23) 后仍被 E7 (2,24) 16 + E9 (0,24) 16 = 32 > 21 杀；Kent→(7,21) 被 E5 (8,21) 24 + E6 (6,21) 23 双飞龙杀**（r4_006_t6c 作废）
- **r4 T5 v3（`t202_r4t5c.py`，`ch25_r4_005_t5`→`r4_006_t6c.sav`，作废 GAME OVER）**：Pent Physic 治 Eli 1→**21 满** ✓（+20）；Eli (2,23)→**(1,23)** ✓；**Kent (6,22)→(7,21)** ✓；Nils 留 (8,23)；do_end → EP：**Eli 0/21（E7 (1,22)→(2,24) 打 16 + E9 (2,21)→(0,24) 打 16：32 > 21）；Kent 0/27（E5→(8,21) 24 + E6→(6,21) 23 两飞龙夹击；Kent 已 Lv11 27HP）** → GAME OVER（也超 1 阵亡）。
- 敌推进（T6c，31 敌）：E5 24/29@(8,21)、E6 23/28@(6,21)、E7 28@(2,24)、E8 17/29@(5,19)、E9 28@(0,24)、E19 22@(15,19)、E21 28@(9,23)、E22 30@(8,24)、E25 (7,14)、E26 (7,16)、E27 (7,11)、E28 (7,13)、E29 (17,17)、E30 (17,19)；新 (33,0,0,31,136)。
- **T5 困局分析**：T5 时 E7 在 (1,22)、E9 在 (2,21)——**紧贴左下角**！Eli 从 (2,23) 只能走 2 步雪地：(1,23)/(3,23)/(2,22)/(3,22)/(4,23) 等：
  - (1,23)：E7 邻 (16) + E9 (→(0,24) 或 (1,21)) 16 → 32 > 21 死（实测）。
  - (2,23)：E7 距 2 (16) + E9 距 2 (16) → 32 > 21 死。
  - (3,23)/(3,22)：E19 (15,20) 15 半径内（(3,23): 12+3=15 in），E19 可移 5 到 (11,21) 打 22 → 死。
  - (4,23)：E19 半径内（dist 14）→ 死。
  - → **T5 时 Eli 21HP 在 E7/E9/E19 三个威胁下无安全格**（E7+E9 32 > 21、E19 22 > 21）。
  - **Kent**：T5 时 E5 (7,15)、E6 (8,16)（飞龙 mov 7 不受雪影响）→ 可到 (6,21)/(8,21) 夹击 (7,21)；E5/E6 单发约 24-18 伤（Kent 反击 -5）：两发 26+ → 死（T5c 实测 E5 24、E6 23、Kent 0/27）。
  - → **T5 要过，需在 T4 之前处理 E7/E9 或不让它们贴到 (1,22)/(2,21)**；或 T4 时 Eli 不停 (2,23) hmm。
- **T4e 的启示**：T4e EP 后 Eli 1/21 是 E9 (2,21) 16 + 4 伤；E7 (1,20)→(1,22) 与 E9 (2,21)→(2,21) 在 T5 贴住左下角。→ **T4 时若让 Eli 留在 (2,23)，T5 时 E7/E9 必定贴身**。→ 需要 **T4 时引开 E7/E9 或在 T4 杀掉 E7/E9**（E9 28HP@(2,21)、E7 28HP@(1,20)）：hmm: T4 可达：Wil (4,21): hmm: E9 (2,21): 距 2 ✓: Steel bow: 14 伤；Lyn (5,20): 距 3; hmm: hmm: T4/T5: 我方：hmm: 需要实测。
- **下轮方向**：
  1. **T4 变体**：Eli 仍 (2,23) 或改 (1,23)?? hmm: T4：Eli→(1,23): E7 (1,20) 移 (1,22)?? 邻 (1,23) 16; E9 (2,21)→(1,21) 距 2: 16 → 32 死（同上）。→ T4：需要「引开」：hmm: 让 Wil/Lyn 站到 (4,20)/(4,19)?? hmm: E7/E9 会优先打低 HP 的…（"lowest remaining/killable"）。
  2. **T4 杀 E9/E7**：E9 28HP、E7 28HP：hmm: T4: 我方：Wil (4,21): 距 E9 (2,21)=2：Steel bow 14；Lyn (5,20)→? Snow 3 tiles: (4,19)? 距 E9=2+2=4 ✗; hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm.
  3. **换思路：T4 往右/上走**：Eli 不躲左下角而 hmm: hmm: 不行（E19 半径）。
  4. **回 T3c 试别的**：T3c（0 阵亡全员满）：Eli→(2,23) 导致 T4 后 1 HP；hmm: 试 T3：Eli→(3,23)?? hmm: 或 hmm: hmm: hmm: hmm: hmm: hmm.


## R1383 第25章 restart-03（Round 111/256）：**★T6 到达——r4 线首次撑过 T5！（1 阵亡 Kent，规则允许）→ T6 实测雪已停（CLEAR）！！** 反攻窗口开启（预计 T6-10 晴 5 回合）
- **r4 T4e 变体 v2（`t203_r4t4e2.py`，→`r4_005_t5d.sav`）**：Physic 治 Nils 5→14 ✓；**Wil 攻击 E9 未成**（选中 Wil 后 T.go(2,21)+A → `menu map []` → 无 Attack → 回退；Wil 仍 (4,21)）→ EP 同 T4e（Eli 21→1、Nils→4）→ r4 T5d（=T5 起点同态）。
- **r4 T5 v4（`t204_r4t5d.py`，`ch25_r4_005_t5`→`r4_006_t6d.sav`）**：Physic 治 Eli 1→**21 满** ✓；Eli (2,23)→**(1,23)** ✓；**Kent (6,22)→(7,21)** ✓；**Wil (4,21)→(3,22)** ✓（换 RNG 的走位）→ do_end → EP：
  - **Eli 21→1（存活 ✓）**：E9 (2,21)→(2,24) 打 16 + 4 伤（或 E7）；**Eli 1/21 活** ✓
  - **Kent 0/27 阵亡（1 阵亡，规则允许）**：E5 (8,21) 24 + E6 (6,21) 23 + E7 (5,21) 13 等围殴
  - **Nils 4 ✓ 存活；Hector 26 ✓；Wil 29 ✓；Lyn 30/Oswin 39/Isadora 33/Hawkeye 51/Louise 28/Pent 33 ✓**
  - 敌推进（T6d，31 敌）：**E7 28@(5,21)**、E9 28@(2,24)、E5 24/29@(8,21)、E6 23/28@(6,21)、E8 17/29@(5,19)、E19 22@(14,19)、E21 28@(9,23)、E22 30@(8,24)、E25 28@(7,14)、E26 28@(7,16)、E27 29@(7,11)、E28 28@(7,13)、E29 21@(17,17)、E30 23@(17,19)、E14 27@(10,15)、E23 21@(4,14)、E24 22@(2,14)、E10 (10,8)、E13 (13,9)、E18 (12,13)、E11 (19,16)、E12 (20,16)、E20 (16,20)、E1-4、E15-17、E0 41@(21,4)。
- **★天气 T6 实测（`t205_t6_weather.py` + t204 结尾）**：**雪已停（CLEAR）**：Wil (3,22)→(4,19) ✓（dist 4：晴 4 ≤ 6；雪 8 > 6）、Isadora (5,22)→(4,19) ✓（骑兵晴 4 ≤ 7；雪 12 > 7）、Eli (1,23)→(2,20) ✓；Lyn→(4,17) ✗、Oswin→(5,19) ✗（可能地形/占位）。→ **T6-10 预计晴（5 回合反攻窗口）**，T11 起再下雪（wod/wiki 每 5 回合交替）。
- **T6 起点（`r4_006_t6d.sav`，1 阵亡 Kent，雪停）**：Eli 1/21@(1,23)⚠、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 39@(7,20)、Wil 29@(3,22)、Nils 4@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)（Elfire 22、Physic 7）、Merlinus 26@(1,19)。**敌方已涌到面前**：E7 (5,21)、E6 (6,21)、E5 (8,21)、E8 (5,19) 就在 (5-8,19-21)！E21 (9,23)、E22 (8,24) 在右下；E9 (2,24) 在左下。
- **T6 计划（雪停、正常移动 5-7 格）**：
  1. **Pent Physic 治 Eli 1→21**（必须）；Eli 移到安全格（避开 E7 (5,21)/E9 (2,24)/E19 (14,19) 等）：hmm: 候选：Eli 5 步：hmm: (1,18)?/(1,19)?(Merlinus 在 (1,19))/(2,18)/…；或退到后方（但 E19 半径 15：hmm: (1,18): 距 (14,19)=13+1=14: in!! hmm: 需 ≥16: 左下方 (1,23) 距 17 ✓；hmm: 或 (2,24)?? hmm）。
  2. **清近敌**：E7 28@(5,21)、E6 23@(6,21)、E5 24@(8,21)、E8 17@(5,19)、E9 28@(2,24)、E21 28@(9,23)、E22 30@(8,24)…：Hawkeye Killer axe、Isadora Silver sword、Lyn、Oswin、Wil Steel bow、Louise Silver bow、Pent Elfire、Hector axe——现在可以正常移动 + 攻击了！
  3. E19 22@(14,19)（Bolting 剩 2 发 hmm）/E14 27@(10,15)（Purge 剩 ?）：也可主动击杀（E14 距我方：Lyn (5,20)→(9,18)/(8,17)?? 雪停后 6 步：Lyn→(9,18) 距 E14=1+3=4: hmm: 需近战位）。
  4. 之后：向王座 (21,4) Kenneth（41HP Aura 不移动）推进：物理单位打（Hawkeye/Isadora/Oswin/Kent(死)/Lyn/Wil/Louise）；T9 结束前决定 Karel（杀 ≥2 魔法高位：Sage E9/Bishop E14/Druid）/Harken（否则，T10 说得）；分一队进建筑拿宝箱（T8-9 盗贼）。每场 ≤1 阵亡（已用 1：Kent → 后面不能再死人！）。


## R1384 第25章 restart-03（Round 112/256）：**r4 T6 首试（雪停·正常移动）：Isadora 15×2 杀 E9 ✓、Hawkeye 18/crit52 杀 E7 ✓；但 EP：Nils 0/14 死 → 与 Kent 合计 2 阵亡（违规）；Lyn 30→12、Wil 29→13、Isadora 33→4** → r4 T7（`007_t7.sav`）作废，回载 T6（`006_t6d`）重打
- **r4 T6 首试（`t206_r4t6.py`，`ch25_r4_006_t6d`→`r4_007_t7.sav`，作废：2 阵亡）**：
  - Pent Physic 治 Eli 1→**21 满** ✓（Pent 菜单含 'Attack'（Staff 前）→ Staff→Physic→target Eli ✓）。
  - **Isadora (5,22)→(2,23)** ✓（4 步，晴）：Silver sword 打 E9 (2,24)：FC「lsadora | 28 | 33 | 15 | 2×2 | 31 | 85」→ **15×2 双击杀 E9（28HP）✓**；E9 反击 31 → Isadora 33→**4/33**（活）。
  - **Wil (3,22)→(4,24)**：想射 E9 但 **E9 已死 → menu ['Item','Wait'] 无 Attack → 回退**（Wil 回 (3,22) 未动）。
  - **Hawkeye (7,22)→(4,21)** ✓（3 步）：Killer axe 打 E7 (5,21)：FC「Hawkeye | 28 | HP | 51 | 1×2 | 4 | 18 | 100 | Crit 52 | Short spear」→ **18 伤、100%、暴击 52%** → **杀 E7 ✓**（反击 4：Hawkeye 51 ✓）。
  - Lyn：`L.select(2)` 命中异常（found:seize throne,湘,plain）→ menu [] 失败 → Lyn 留 (5,20) 未动。
  - do_end → EP：**Nils 0/14 阵亡**（E21 28@(9,23)/E22 30@(8,24) 贴身杀；(8,23) 4HP 无路）；**Lyn 30→12**、**Wil 29→13**、**Isadora 33→4**；Eli 21 ✓、Hector 26 ✓、Hawkeye 51 ✓、Oswin 39 ✓、Louise 28 ✓、Pent 33 ✓。
  - → **r4 T7（32 敌）**：E9/E7 已死；E5 24/29@(7,23)、E6 6/28@(2,24)、E8 17/29@(2,22)、E25 18/28@(5,19)、E26 16/28@(4,20)、E27 29@(7,18)、E28 28@(7,19)、E21 28@(4,22)、E22 30@(3,23)、E31 28@(0,23)（新）、E32 21@(22,17)、E33 21@(22,19)、E29 21@(12,17)、E30 23@(12,19)、E14 27@(10,15)、E19 22@(14,19)…
  - **因 Kent（T5）+ Nils（T6）= 2 阵亡 → 违规 → 作废；回载 T6（`ch25_r4_006_t6d.sav`，1 阵亡 Kent）重打**。
- **T6 v2 方案（回载 `006_t6d`，雪停，1 阵亡 Kent → 之后 0 阵亡）**：
  1. Pent Physic → Eli 21 ✓（同）。
  2. **Nils (8,23) 4HP 必须移动**（E21 (9,23) & E22 (8,24) 贴身 → 不动必死）：晴 5 步：候选 (7,21)?? / (8,20)?? / (7,20) Oswin / (6,22)?? / (7,23)…（避开 E21/E22/E5/E6 的 8 格（wyvern mov7+1）与 E19/E14 的 15 半径）：如 **Nils→(5,24)?/(6,24)?** hmm: E21 (9,23)→(5,23) 距 4: hmm: wyvern mov 7: 可到 (5,24)?? dist (9,23)→(5,24)=4+1=5 ✓ → 打 (5,24)?? hmm: 需 dist ≥9 from (9,23)/(8,24): e.g. (1,24)?: hmm: hmm: 或 (6,20)?? hmm: E6 (6,21) adj hmm: hmm: hmm: → 实测可达 & 安全。
  3. Isadora→(2,23) 杀 E9（15×2）✓（同）；Hawkeye→(4,21) 杀 E7 ✓（同）；**Lyn 改用 sel_pos（anchor=8 Hawkeye?）/ 或直接移动再打** — 这次让 Lyn 动起来（e.g. Lyn→(6,21)?? E6 所在 hmm: 先让 E6 被打残/或 Lyn→(5,21) 打 E6 不行（E6 (6,21) 与 (5,21) 邻 ✓）: hmm: Lyn→(5,21)?? 从 (5,20): 1 步 ✓: adj E6 (6,21) ✓: 但 E6 已 6/28?? no: T6 start E6 23/28. hmm: hmm: 或 Lyn→(6,22)?? hmm: 邻 E6 (6,21) ✓: hmm: 从 (5,20)→(6,22): 1+2=3 ✓: hmm: Lyn→(6,22): adj E6 ✓ & E5 (8,21)?? dist 2 ✗: hmm: 打 E6: 铁剑: hmm: dmg ~12: E6 23→11: counter: E6 Steel lance: hmm: ~13: Lyn 30→17 ✓.
  4. 也可让 Hawkeye 杀 E7 后 hmm: hmm: 或先让 Lyn 打 E6（把 E6 打残: E6 23→11: E6 6/28 T7 hmm: hmm: E6 got hit by someone hmm: hmm).
  5. **目标 T6 EP：0 阵亡**（Nils 移开 + 残血者（Isadora/Lyn/Wil）避开或治疗）。
- **学到**：① 雪停后我方正常移动：Isadora 4 步到 (2,23) 杀 E9（远距离把 E9 引出）；Hawkeye 3 步到 (4,21) 杀 E7（Killer axe 暴击 52%）；② **E9 反击 31** 极痛（Isadora 33→4）：不要用低 HP 单位打 E9；③ 恶心的：`L.select(2)`（Lyn）OCR 失败（"湘" 乱码）→ 用 sel_pos 带 anchor（e.g. anchor=8 Hawkeye 51/51 唯一 HP? hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm: hmm）或直接 L.select(9) Louise 28/28 等；④ 贴身的 Nils（4HP）在 T6 必移。


## R1385 第25章 restart-03（Round 113/256）：**T6 局面分析：Nils（4HP@(8,23)）无法走出飞龙包围圈**（5 步可达格全部在 E5/E6/E21/E22 等 wyvern 的 8 格内）→ T6 必死；Kent 已死（T5）→ r4 线 T6 起 **2 阵亡违规**；⇒ **必须回 T5：让 Nils 死（1 阵亡）而保住 Kent，或 T5 两人都活**
- **T6 局面评估（`ch25_r4_006_t6d.sav`，1 阵亡 Kent，雪停 CLEAR）**：
  - Nils 4/14@(8,23)，mov 5（晴）。可达格（dist ≤5）：(8,18),(7,19),(8,19),(9,19),(6,20),(7,20)Oswin,(8,20),(9,20),(10,20),(5,21),(6,21)E6,(7,21),(8,21)E5,(9,21),(10,21),(11,21),(4,22),(5,22)Isadora,(6,22),(7,22)Hawkeye,(8,22)Louise,(9,22)E21,(10,22),(11,22),(4,23),(5,23)Pent,(6,23)Hector,(7,23),(9,23)E21,(10,23),(11,23),(4,24),(5,24),(6,24),(7,24),(8,24)E22,(9,24),(10,24),(11,24)…。
  - 飞龙（wyvern, mov 7 + 近战 1 = 8 格）：E5 24/29@(8,21)、E6 23/28@(6,21)、E21 28@(9,23)、E22 30@(8,24)、E25 28@(7,14)、E26 28@(7,16)、E27 29@(7,11)、E28 28@(7,13)。→ 上列 Nils 可达格**全部距至少一只 wyvern ≤8**（如 (11,21) 距 E5=3、E21=4；(4,24) 距 E6=5；(1,23) 需 7 步）；且 E21 就在 Nils 邻格、E22 邻格 → **Nils 任何走位都在 wyvern 击杀范围（4HP：任一 15-18 伤即死）**。
  - → **T6：Nils 必死**（T6 首试 t206 已证：Nils 被 E21/E22 贴身杀）→ 加 Kent（T5）= 2 阵亡 → 违规。
  - ⇒ **r4 线要么 T5 让 Nils 死（1 阵亡）而 Kent 活；要么 T5 两人都活**（Kent 26@(6,22)：T5 被 E5 (7,15)→(6,21)? + E6 (8,16) + E7 (1,22)→(4,22) 等夹击；T5 v4 里 Kent→(7,21) 被 E5 (8,21) + E6 (6,21) + E7 (5,21) 围殴死 27HP）。
- **r4 线 T5 候选方案（回载 `ch25_r4_005_t5.sav`，0 阵亡；Eli 1/21@(2,23)、Nils 4@(8,23)、Hector 26@(6,23)、Kent 26@(6,22)、E7 28@(1,22)、E9 28@(2,21)、E5 29@(7,15)、E6 28@(8,16)、E8 29@(7,14)、E21 28@(9,22)、E22 30@(11,22)、E14 27@(10,15)、E19 22@(15,20)…）**：
  1. **T5：Kent 远离 (6,22)/(7,21)**：Kent→?（2 步雪地：候选 (5,21)/(4,22)/(7,22)?? Hawkeye/(7,23)?? hmm）… hmm: 实测哪些格只被 ≤1 个敌人够到。
  2. **T5：先杀 E7/E9/E5/E6 之一**？T5（雪）打不到远敌；近处 E7 (1,22)、E9 (2,21) 在 Eli 旁；E5 (7,15)/E6 (8,16)/E8 (7,14) 距 Kent 5-6 格（雪中够不到）。
  3. **T5：用「挡路」/「诱饵」**：让 hmm: Suspend hmm: hmm: hmm: hmm: hmm: hmm: 或在 (6,21) 放一个高 HP 单位（Hector 26→? hmm: (6,21) 是 E5/E6 的落点；若我方占 (6,21) 则 E5/E6 不能站那？hmm: 他们改站 (5,22)?? Isadora / (7,22) Hawkeye / (6,23) Hector → 空位只有 (6,21): 若我方有人占 (6,21)（如 Hector 移 (6,21)）：E5/E6 只能打该单位（Hector 26: E5 24? hmm: hmm: 2 打 42 → 死 hmm: hmm: hmm）。
  4. **放弃「Kent 活」**：若 T5 无法保 Kent 又保 Nils：那 T5 让 Nils 死（1 阵亡）& Kent 活：T6：Kent 26@(7,21)?? hmm: hmm: hmm: T5 v4 中 Kent 死 → 试 Kent 位置变体（(5,21)/(4,22)/(8,22)?? Louise/(7,23)…）或 T5 让 E7/E9 miss Kent。
  5. **另一条大路：回 T4e（004_t4e.sav，0 阵亡）**：T4 改：**Eli→(1,23)**（T4 时 Eli 21@(2,23)）hmm: 这样 T5 时 Eli 已在 (1,23) 旁?? hmm: hmm: hmm: hmm: hmm: hmm: 或 T4: 让 **Nils→(4,23)/(2,22)** 等远离 E21/E22 的位置（T4 时 E21 (12,22)、E22 (14,22) 尚远）：如 T4: Nils 5→(5,24)/(6,24)/(7,23)?? hmm: 这样 T5 时 Nils 不在 (8,23) 邻 E21/E22 hmm: hmm: hmm: 但 T5: E21 (9,22)/E22 (11,22) 飞到后仍 8 格覆盖… hmm: 计算 T5 Nils 在 (4,23)?? hmm: E21 (9,22): 5+1=6 ✓ in; (3,23)?: 6+1=7 ✓ in; (2,23)?: 7+1=8 ✓ in; (1,23)?: 8+1=9 ✓ out!! → T4 把 Nils 移到 (1,23)?? hmm: T4: Nils 5→(2,23)?? Eli 在 (2,23) hmm; hmm: T4: Eli 在 (2,23): Nils→(3,23) hmm: hmm: T5: E21 (9,22): (3,23): 6+1=7 in ✗ hmm: hmm: hmm: (2,23): 7+1=8 in ✗; (1,23): 9 ✓ out: hmm: T4: Nils→(1,23)?? hmm: Nils mov 5: (8,23)→(1,23): 7 ✗; hmm: hmm: hmm.


## R1386 第25章 restart-03（Round 114/256）：**★T5 v6：Kent→(6,24) 换来 0 阵亡撑过 T5 → r4 T6f（0 阵亡起点、雪停 CLEAR）**；T6f 首试：Hawkeye 暴击杀 E7、Isadora 15×2 杀 E9、Louise 14×2 杀 E21、Lyn 两击杀 E6、Nils Dance 成功再动；但 EP **Wil 与 Nils 双亡（2 阵亡违规）→ r4_007_t7f 作废**
- **★T5 v6（`t209_r4t5v6.py`，`ch25_r4_005_t5.sav`→`ch25_r4_006_t6f.sav`）**：Physic→Eli 1→21；Eli (2,23)→(1,23)；**Kent (6,22)→(6,24)**（骑马雪中可走 3 格；该格只被 E21 (9,22)/E22 (11,22) 两只 wyvern 够到，E5/E6/E8/E7/E9 都够不到）；Wil (4,21)→(3,22)；Nils 留 (8,23) → do_end → EP：**0 阵亡！！** Eli 21→**7**（仅 14 伤，E7/E9 各一下）；Kent 26 ✓ 活；Wil 29 ✓；Nils 4 ✓；Hector 26 ✓；其余满 ✓。
  - **r4 T6f（`ch25_r4_006_t6f.sav`，0 阵亡，31 敌，雪停 CLEAR）**：我方 Eli 7/21@(1,23)、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 39@(7,20)、Kent 26@(6,24)、Wil 29@(3,22)、Nils 4@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)（Elfire 22、Physic 7）、Merlinus 26@(1,19)。
  - 敌 31：**E5 29@(8,21)、E6 18@(5,19)、E7 28@(2,24)、E8 19@(6,20)、E9 28@(0,24)**、E19 22@(14,19)、E14 27@(10,15)、**E21 28@(9,23)、E22 30@(8,24)**、E25 28@(7,14)、E26 28@(7,16)、E27 29@(7,11)、E28 28@(7,13)、E29 21@(17,17)、E30 23@(17,19)、E23 (4,14)、E24 (2,14)、E10 (10,8)、E13 (13,9)、E18 (12,13)、E11 (19,16)、E12 (20,16)、E20 (16,20)、E1-4、E15-17、E0 41@(21,4)。
  - 天气实测：T5 玩家阶段仍雪（Eli 2 格、Isadora 3 格）；T6 晴（正常移动）✓。
- **★Hector / Oswin 无可用武器（不能攻击）**（`t213_diag_menu.py`、`t214_items.py` 实测）：Hector 物品仅 **Longsword 18**（剑；Hector 是斧系，用不了）→ 移到 (6,21) 贴 E8 时菜单只有 Item/Wait（无 Attack）。Oswin 物品仅 **Thunder 35 + Elixir 1**（枪已耗尽；Thunder 无魔道 rank 用不了）→ 移到 (7,21) 贴 E5 菜单只有 Item/Trade/Wait。→ 之后 T6 计划不能指望 Hector/Oswin 输出（只能待命/肉盾）。
- **T6f 首试 v1（`t212_r4t6f.py`，`006_t6f`→`r4_007_t7f.sav`，作废：2 阵亡）**：
  - ① Pent Physic→Eli 7→21 ✓ ② **Hawkeye (7,22)→(3,24)：Killer axe→E7 (2,24)**：FC 18 伤 / 87 命中 / 暴击 52，E7 反击 4 → **暴击（54）杀 E7** ✓（Hawkeye 51/51 无伤）③ **Isadora (5,22)→(0,23)：Silver sword→E9 (0,24)**：FC 15×2 / 85 → 两击 **杀 E9** ✓（E9 反击 15 → Isadora 33→**18/33**）④ **Louise (8,22)→(7,23)：Silver bow→E21 (9,23)**：FC 14×2 / 100 → **杀 E21** ✓（无反击）⑤ **Lyn (5,20) 原地 Iron sword→E6 (5,19)**：两击 **杀 E6** ✓（Lyn 30/30 无伤）⑥ **Nils (8,23)→(5,21)：Dance Lyn ✓** —— **Dance 目标选择要先 Down 再 A**（单按 A 只停在选择画面：Nils flag 0x1、Lyn 0x2）；Down+A 后 Nils 0x2、Lyn 0x0（刷新成功）⑦ Eli (1,23)→(1,24) ✓ ⑧ Hector→(6,21)、Oswin→(7,21) 无 Attack（见上）→ 退回 ⑨ Kent (6,24)→(7,24)：Steel sword→E22 (8,24)：10 伤（30→20），E22 反击 16 → Kent 26→**10/27**。
  - do_end → EP：**Wil 0/29@(3,22) 阵亡**（E8 (6,20)→(3,21) 打 + E22 (8,24)→(4,22) 打：两只 wyvern 集火；Wil 是弓手不能反击）；**Nils 0/14@(5,21) 阵亡**（E5 (8,21)→(4,21) 杀）→ **2 阵亡 → 违规** → `r4_007_t7f.sav` 作废。
  - 存活：**Eli 21/21@(1,24) ✓ 未被攻击**、Hector 26、Lyn 30、Oswin 33/39（-6）、**Kent 10/27 ✓ 未被攻击**、**Isadora 18/33 ✓ 安全（未被攻击）**、Hawkeye 51、Louise 28、Pent 33。
  - 敌推进：E5 29@(4,21)、E8 19@(3,21)、E22 20@(4,22)、E25 28@(5,19)、E26 28@(4,20)、E27 29@(7,18)、E28 28@(7,19)、E6 槽→(11,22) 23 cls220、E7 槽→(0,21) wyvern 28、E9 槽→(0,22) wyvern 30、E21 槽→(22,17) 21、E31 21@(22,19)（阵亡槽位被增援复用）。
- **★AI 目标选择实测（重要）**：飞龙优先打**不能反击**的目标（弓手 Wil/Louise、舞者 Nils）：E8 与 E22 都去打 29HP 的 Wil，放着 10HP 的 Kent、21HP 的 Eli（持剑能反击）不打；E5 选 4HP 的 Nils。→ **Wil 必须脱离 wyvern 射程**（→(0,22)：需先杀 E6、E8；E5 距 9、E22 距 10，均 >8）。Eli 在 (1,24)、Isadora 在 (0,23) 均未被攻击 ✓。**Louise 骑 7 步到不了 (0,22)（距 8），不能进安全格** → 她会被 E21/E22/E26 等优先集火（弓手）；需先杀 E21/E22 或别让她暴露。
- **T6f v2 候选**：① Pent Physic→Eli 21；② Hawkeye→(3,24) 杀 E7；③ Isadora→(0,23) 杀 E9（→18）；④ Louise 从 (8,22) 原地银弓 14×2 杀 E8（或 Lyn 再动去杀 E8，Louise 射 E22/E21）；⑤ Lyn 原地杀 E6；⑥ **Nils→(5,21) Dance Lyn**；⑦ Lyn（再动）→(6,21) 杀 E8（或 (7,22)/(7,23) 射 E22/E21）；⑧ **Wil→(0,22)**（杀 E6/E8 后安全）；⑨ Eli→(1,24)；⑩ Kent 留 (6,24) 26HP（不要打到 10）；⑪ 目标 EP 仅 Nils 死（1 阵亡）→ T7 起 0 阵亡继续清场（E5/E21/E22/E25-28 → 王座 Kenneth）。


## R1387 第25章 restart-03（Round 115/256）：**★★T6 攻破！T6f v4（`t221`）仅 Kent 阵亡（1/1 规则内）→ r4 T7i（`ch25_r4_007_t7i.sav`，30 敌、雪停 CLEAR、1 阵亡 Kent）**
- **T6f v4（`t221_r4t6fv4.py`，`006_t6f`→`007_t7i.sav`，★成功）**：严格沿用 v1 行动顺序（保 RNG）：
  - ① Pent Physic→Eli 7→21 ✓ ② Hawkeye (7,22)→(3,24) Killer axe 暴击杀 E7 ✓（Hawkeye 51/51）③ Isadora (5,22)→(0,23) Silver sword 15×2 杀 E9 ✓（反 15→18/33）④ **Louise (8,22)→(7,23) Silver bow 14×2 杀 E21** ✓ ⑤ **Lyn (5,20) 原地 Iron sword 两击杀 E6** ✓（Lyn 30/30 无伤）⑥ **Nils (8,23)→(5,22) Dance Pent**（Down+A：Pent 0x2→0x0）⑦ **Pent (5,23)→(8,22) Elfire→E5 (8,21)**：FC「目标 29HP、2×2、100、17 伤」→ **17×2 杀 E5** ✓（Pent 33/34 无伤）⑧ **Wil (3,22)→(5,21) Steel bow→E8 (6,20)**：17 伤（83 命中）→ **E8 19→2** ✓ ⑨ **Kent (6,24)→(6,21) Steel sword→E8（2HP）：5 伤击杀（无反击）** ✓（Kent 26/27）⑩ Eli (1,23)→(1,24) ✓
  - do_end → EP：**Kent 0/27 阵亡（唯一阵亡，1/1 规则内）**；其余全活：Eli 21/21@(1,24)✓、Hector 26、Lyn 30、Oswin 39、Wil 29、**Nils 4/14 活**✓、Isadora 18、Hawkeye 51、Louise 28、Pent 33。
  - **r4 T7i（`ch25_r4_007_t7i.sav`，30 敌，T7 晴）**：我方 Eli 21@(1,24)、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 39@(7,20)、Wil 29@(5,21)、Nils 4@(5,22)、Isadora 18@(0,23)、Hawkeye 51@(3,24)、Louise 28@(7,23)、Pent 33/34@(8,22)、Merlinus 26@(1,19)；Kent 阵亡。
  - 敌 30：**E0 41@(21,4)**、E1 22@(21,6)、E2 (20,10)、E3 (22,10)、E4 (21,10)、**新 E5 22@(11,3)**、**新 E6 28@(0,21) wyvern**、**新 E7 29@(0,22) wyvern**、**新 E8 22@(22,17)**、**新 E9 21@(22,19)**、E10 (10,8)、E11 (19,16)、E12 (20,16)、E13 (13,9)、E14 27@(10,15)、E15 (2,2)、E16 (1,2)、E17 (3,2)、E18 (12,13)、E19 22@(14,19)、E20 (16,20)、**E22 30@(4,22)**、E23 (4,14)、E24 (2,14)、**E25 23@(6,20)、E26 28@(7,21)、E27 29@(7,18)、E28 28@(7,19)**、E29 21@(12,17)、E30 23@(12,19)。（被杀的 E5-E9/E21 槽位被 T6 末增援复用：左下飞龙×2 落 (0,21)/(0,22)！）
- **T6f v2（`t215`，中止）**：Physic→Hawkeye→Isadora→Lyn 原地 E6（Louise 未先手）→ RNG 不同：**E6 仅 8/18、Lyn 11/30**（E6 反击命中 19）→ 弃。
- **T6f v3（`t220`，作废：Lyn 阵亡 GAME OVER）**：顺序 Physic→Hawkeye→Isadora→Louise 原地杀 E21→Lyn 原地 E6（RNG 同 v2：E6 8、Lyn 11）→ Nils→(5,22) Dance Pent→Pent→(7,23) Elfire 17×2=34 杀 E22 ✓→Wil→(5,21)（自动选中 8HP 的 E6）17 伤杀 E6 ✓→Kent→(6,21) Steel sword 打 E8：**仅 5 伤**（E8 19→14）、**反 15 → Kent 11/27** → Eli→(1,24) → EP：**Lyn 0/30 阵亡 → GAME OVER**（E8 14/E25/E23 补刀）；Nils 4 活、E5 未被杀（移至 (6,22)）→ `r4_007_t7h` 作废。
- **探针数据（本轮）**：
  - `t216`/`t217`：**Wil 可达 (5,21)、(4,20)、(6,22)、(0,22)；不可达 (7,23)**。Wil Steel bow→wyvern：**17 伤**（E6 18→1；83-85 命中）。
  - `t217`：**Eli→(0,25) 可达**（7HP 安全角）、Eli→(1,25) 可达；Eli→(0,24) 不可达。
  - `t218`/`t219`：**Pent Elfire→wyvern：17 伤 ×2 击 = 34**（杀 E6 18、E21 28、E22 30、E5 29 均一击必杀）；Pent 满 33/34；在 (7,23) 目标优先 E21（index 小），在 (8,22) 优先 E5（index 5）而非 E22。
  - `t220`：**Kent Steel sword→E8 仅 5 伤；E8 反击 15**（Kent 26→11）；Kent→E22 为 10 伤、反 16。
  - ★**RNG 与行动顺序/移动相关**：Louise 先「移动到 (7,23)」再射 E21 → Lyn 原地打 E6 = 两击杀、Lyn 30 无伤（v1/v4 ✓）；Louise 原地射 E21（v2/v3）→ Lyn 打 E6 = E6 8、Lyn 11。→ **T6f 必须沿用 v4 顺序**。
- **下一步（T7i，1 阵亡已用 → 之后必须 0 阵亡）**：T7-10 晴。贴脸敌：**新 E6 28@(0,21)、新 E7 29@(0,22)**（左下角 wyvern；E6 距 Eli (1,24) 4 格可达！）、**E22 30@(4,22)**、**E25 23@(6,20)、E26 28@(7,21)、E27 29@(7,18)、E28 28@(7,19)**；E23/E24 法师。T7 优先：杀 E6/E7（护 Eli；Eli 也可再移安全角如 (0,25)? 但 (0,25) 可能被 (0,21)/(0,22) 飞龙覆盖：E6 (0,21)→(0,25) dist 4 ✓ in！）、E22、E25-E28；Hawkeye/Pent/Lyn/Louise/Wil 火力 + Nils Dance；之后推进王座 Kenneth (21,4)（物理打）、Eliwood Seize；T9 前定 Karel（已杀 E9 ✓ + E14/Druid 或 ≥2 魔法高位）/Harken；分一队拿宝箱（T8-9 盗贼）。


## R1388 第25章 restart-03（Round 116/256）：**T7 尝试 A 通过——0 新阵亡（仍 1 阵亡 Kent）→ r4 T8j（`ch25_r4_008_t8j.sav`，29 敌、T8 晴）**；E22 被杀、E25 23→6；Isadora 3/33 险存
- **T7i→T7（`t222_r4t7.py`，`007_t7i`→`008_t8j.sav`）**：
  - ① Isadora (0,23) 原地 Silver sword→E7 (0,22)：**18 伤（不双击）** → E7 29→**11**（未死）；E7 反击 15 → **Isadora 18→3/33**。
  - ② Louise (7,23)→(1,22) 失败（不可达；菜单空）→ 留 (7,23)。
  - ③ Pent (8,22)→(6,22) 想 Rescue Nils：菜单 OCR 混入垃圾 token『鞋宿』『50』→ `choose('Rescue')` 误选到 Item（开 Elfire/Physic 菜单）→ 未救成（Nils 0x0、Pent 0x1）→ clean 回退（Pent 回 (8,22)）。
  - ④ **Hawkeye (3,24)→(4,21) Killer axe→E22 (4,22)（目标 30HP、暴击 52）→ E22 30→0 击杀 ✓ 无伤**（升 Lv7 51/51）。
  - ⑤ **Wil (5,21) 原地 Steel bow→E25 (6,20)**（自动目标：E22 已死 → 最低 index=E25）：17 伤 → **E25 23→6** ✓。
  - ⑥ Lyn (5,20) 原地打 E25：菜单 ['Item','Trade','Wait'] **无 Attack** → 未动（**Lyn Iron sword 已耗尽；Horseslayer/Longbow 用不了 → 无可用武器，不能攻击**）。
  - → EP：**0 新阵亡**！Isadora 3/33 存活（E7 11HP 未补刀她）、Nils 4/14 存活、Eli 21、Lyn 30、Wil 29、Louise 28、Hawkeye 51、Hector 26、Oswin 39、Pent 33（8,22）。
  - 敌：E6 28→**27@(1,23)**（被反击 1？占 (1,23)）、E7 11@(0,22) 不动、E25 6→(6,22)、E26 28→(6,21)、E27 29→(6,20)、E28 28→(5,19)、E29→(10,19)、E30→(10,18)、E5→(10,7)、E8→(17,17)、E9→(17,19)。
  - **r4 T8j（`ch25_r4_008_t8j.sav`，29 敌，1 阵亡 Kent，T8 晴）**：Eli 21@(1,24)、Hector 26@(6,23)、Lyn 30@(5,20)（无可用武器）、Oswin 39@(7,20)、Wil 29@(5,21)、Nils 4@(5,22)、**Isadora 3/33@(0,23)⚠**、Hawkeye Lv7 51@(4,21)、Louise 28@(7,23)、Pent 33/34@(8,22)、Merlinus 26@(1,19)。
  - 敌 29：E0 41@(21,4)、E1 22@(21,6)、E2 (20,10)、E3 (22,10)、E4 (21,10)、E5 22@(10,7)、**E6 27@(1,23)**、**E7 11@(0,22)**、E8 22@(17,17)、E9 21@(17,19)、E10 (10,8)、E11 (19,16)、E12 (20,16)、E13 (13,9)、E14 27@(10,15)、E15 (2,2)、E16 (1,2)、E17 (3,2)、E18 (12,13)、E19 22@(14,19)、E20 (16,20)、E23 21@(4,14)、E24 22@(2,14)、**E25 6@(6,22)、E26 28@(6,21)、E27 29@(6,20)、E28 28@(5,19)**、E29 21@(10,19)、E30 23@(10,18)。
- **`t223_t8check.py`**：T8j 确认 Pent 33/34@(8,22) flag 0x0、Nils 4/14@(5,22)；**Lyn 物品：Red gem、Horseslayer 16、Longbow 20、Orion's bolt → 无 Iron sword（耗尽）；菜单无 Attack → 不能攻击**（Lyn 未转职 Lord 仅剑；Hector 有 Longsword 18=剑，或可经 Trade 给 Lyn，需相邻）。
- **T8 分析**：贴脸：**E6 27@(1,23)**（贴 Eli (1,24)/Isadora (0,23)）、**E7 11@(0,22)**（贴 Isadora）、**E25 6@(6,22)、E26 28@(6,21)、E27 29@(6,20)、E28 28@(5,19)**；E29 (10,19)/E30 (10,18)/E23/E24 似被动（多回合未攻击）。为保 Isadora 3HP 与 Eli 21：需杀 E6、E7、E25、E26（E27/E28 距 Eli/Isadora ≥9 够不到）；Nils 4HP 还需 E27/E28 死或被 Carry。
- **T8 候选**：① Isadora 原地→E7（18≥11 首击即死、无反击）；② Pent→(3,23) Elfire→E6（dist 2、34 伤、无反击）；③ Wil 原地→E25（自动目标 17≥6 杀）；④ Nils 原地 Dance Wil → Wil 再射 E26（17→11）；⑤ Hawkeye→(6,22) 杀 E26（18≥11）；⑥ Louise→(4,20) 射 E28（28 杀）；E27 (29) 缺 29 伤（**Lyn 无 20 伤**）→ 需另配（Hawkeye 18 + Wil 17 对 E27，或先给 Lyn 剑）。备选：修 Rescue 菜单（choose 校验真实项/过滤垃圾 token）让 Pent 背 Nils（则只需杀 E6/E7/E25/E26）；或 Hector→Lyn 的 Longsword Trade（需相邻，Trade UI 待试）。


## R1389 第25章 restart-03（Round 117/256）：**T8 通过（0 新阵亡，仍 1 阵亡 Kent）→ r4 T9l（`ch25_r4_009_t9l.sav`，30 敌、T9 晴）**；Nils 由 Pent Rescue 背起（flag 0x21 / Pent 0x12）；E6 死；Wil 13/29⚠；Isadora/Lyn 均无可用武器
- **T8 尝试（`t224_r4t8.py` + `t227_endt8.py`）**：
  - ① Isadora (0,23) 原地想打 E7 (0,22)：菜单 `['Item','Wait']` **无 Attack** → 未动（**Silver sword 耗尽，Isadora 无可用武器**）→ E7 11 仍存活。
  - ② **Pent (8,22)→(5,23)：用 `st().menu_options`（['Attack','Staff','Rescue','Item','Trade','Wait']）选 Rescue**（不再用 OCR parts）→ 目标列表 OCR「Pent Aid Ninian Con 4」→ A → **Rescue 成功：Nils flag 0x21（被背，pos=(5,23)）、Pent flag 0x12** ✓（被背者不被选为目标）。★教训：菜单选择用 `s.get('menu_options')`，可避开 OCR 垃圾 token（上次 t222 用 parts 误选 Item）。
  - ③ Wil (5,21) 原地 Steel bow：**自动目标 = E28**（FC 目标 HP 28、18 伤、85 命中；未打 6HP 的 E25）→ **E28 28→10**。
  - ④ **Louise (7,23)→(3,23)：Silver bow→E6 (1,23)：击杀 E6（27→0）✓**（Louise 28/28）。
  - ⑤ Hawkeye (4,21)→(7,21) **移动失败**（(6,21) E26 挡路；绕行需 7 步>6）→ 未动。
  - **End 方法**：`do_end` 失败（OCR 未把 'End' 识别进 menu_options，写成 'PU3' 等；`t225`/`t226` 发现地图菜单实为 ['Unit','Status','Options','Suspend','End']，光标在 (3,21) 时 opts 含 'End'）→ `t227`：读 cursor→`T.go(3,21)`→A→`Up`→A → **成功 End**。
  - → EP：**0 新阵亡**！Wil 29→**13**（被 wyvern 16 伤）；Isadora 3 存活（E7 再次未攻击她）；Nils 被背安全；其余不变。
  - 敌移动：**E25→6@(1,23)、E26→25@(2,24)、E27→29@(6,21)、E28→10@(5,22)**、E7 11@(0,22)；**新敌 E6 27@(0,9) cls188（盗贼，T8 末增援）、E21 22@(11,3)（新 mage）**；E5→22@(8,10)、E8→22@(12,17)、E9→21@(12,19)、E29 (10,19)、E30 (10,18)。
  - **r4 T9l（`ch25_r4_009_t9l.sav`，30 敌、T9 晴、1 阵亡 Kent）**：Eli 21@(1,24)、Hector 26@(6,23)、Lyn 30@(5,20)（无武器）、Oswin 39@(7,20)（无武器）、**Wil 13/29@(5,21)⚠**、Nils 4（**被 Pent 背**，flag 0x21）、**Isadora 3/33@(0,23)（无武器）**、Hawkeye 51@(4,21)、Louise 28@(3,23)、**Pent 33/34@(5,23) 背 Nils（flag 0x12）**、Merlinus 26@(1,19)；Kent 阵亡。
  - 敌 30：E0 41@(21,4)、E1 22@(21,6)、E2 (20,10)、E3 (22,10)、E4 (21,10)、E5 22@(8,10)、**E6 27@(0,9) 盗贼**、E7 11@(0,22)、E8 22@(12,17)、E9 21@(12,19)、E10 (10,8)、E11 (19,16)、E12 (20,16)、E13 (13,9)、E14 27@(10,15)、E15 (2,2)、E16 (1,2)、E17 (3,2)、E18 (12,13)、E19 22@(14,19)、E20 (16,20)、**E21 22@(11,3)**、E23 (4,14)、E24 (2,14)、**E25 6@(1,23)、E26 25@(2,24)、E27 29@(6,21)、E28 10@(5,22)**、E29 21@(10,19)、E30 23@(10,18)。
- **本轮关键机制/教训**：
  - ★**Isadora 无可用武器**：Silver sword 在 T7 用掉最后 1 次后耗尽；菜单 ['Item','Wait'] 无 Attack（Short spear 也已不可用）。→ 能攻击的只剩 Hawkeye/Pent/Louise/Wil/Eli。
  - ★**Lyn 无可用武器**（Iron sword 耗尽）；Hector/Oswin 无可用武器。
  - ★**Rescue 可用**：Pent 用 `menu_options` 选 Rescue → 目标列表选 Ninian → A；成功（Nils 0x21、Pent 0x12）。被背者不被选为目标、可随 Pent 移动。
  - ★**do_end 坑**：menu_options 未含 'End'（OCR 写成 'PU3'）时失败；把光标移到 (3,21) 后 'End' 出现，`Up`+`A` 可结束回合。
  - ★Wil 在 (5,21) 原地射箭的**自动目标不固定**：T7 打 E25（23→6）；本轮打 E28（28→10），跳过 6HP E25 与 28HP E26。
- **下一步（T9l，T9 晴，1 阵亡已用→之后 0 阵亡）**：贴脸：**E25 6@(1,23)（贴 Eli/Isadora）、E26 25@(2,24)（贴 Eli (1,24)）、E27 29@(6,21)、E28 10@(5,22)、E7 11@(0,22)**；Wil 13 与 Isadora 3 极易死；Eli 21 被 E25/E26/E7/E27/E28 够到 → 需清这 5 只 wyvern（共 81 HP）：Hawkeye 18/暴击 52、Pent 34（Elfire，背 Nils 时能否攻击待测）、Louise 28、Wil 17、Eli 3。
  - 候选：Hawkeye→(1,22) 杀 E7（18≥11 首击）；Louise 原地 (3,23) 射 E25/E26 之一（自动目标影响）；Wil→(2,22) 射 E7/E25 等；Pent→(8,21) Elfire 杀 E27（仅 E27 在射程内）；Eli 补刀。E28 10 HP 可用 Wil 17 或 Hawkeye 18 杀（需无相邻困扰：Wil 到 (4,21)/(4,24) 之类；Hawkeye 到 (4,22) 相邻 E28）。
  - T9 结束 Harken/Karel 出现（T9 结束前击破 ≥2 魔法高位：已杀 E9 Sage ✓；还需 E14 Bishop 27@(10,15) 或 Druid → 目前未杀；若杀了 E14 → Karel，否则 Harken（T10 Eli/Hector/Oswin/Isadora 说得））。


## R1390 第25章 restart-03（Round 118/256）：**T9→T10 连过（0 新阵亡，仍 1 阵亡 Kent）→ r4 T11n（`ch25_r4_011_t11n.sav`，27 敌，T11 起）**；E25/E26/E27/E28 全灭；Harken（E22 38@(3,8) 敌方 Hero）于 T9 末出现
- **T9（`t228_r4t9.py`）**：
  - ① Hawkeye (4,21)→(4,22) Killer axe→E28 (5,22)：18 伤击杀（10→0）✓ 无伤。
  - ② **Pent (5,23)→(8,21) Elfire→E27 (6,21)**：FC「目标 29HP、伤害 26、100 命中」→ **E27 29→3**（只掉 26，未两击）；**背 Nils 时仍可攻击** ✓（菜单含 Drop：['Attack','Staff','Drop','Item','Trade','Wait']）。
  - ③ **Louise (3,23) 原地 Silver bow：自动目标 = E26（25HP）→ 14×2=28 → E26 0 击杀 ✓**（不是 6HP 的 E25）。
  - ④ Wil (5,21)→(4,24)：E26 已死 → 菜单无 Attack → 回退 (5,21)。
  - ⑤ **Eli (1,24) 原地 Rapier→E25 (1,23)：仅 2 伤（E25 6→4）；E25 反击 18 → Eli 21→3/21**（E25 未死）。
  - ⑥ Isadora (0,23)→(0,24) ✓（避开 E7 (0,22) 邻接）。
  - ⑦ End：光标 (0,8)→T.go(3,21)→A（菜单 ['Unit','Status','Options','Suspend','End']）→Up+A ✓。
  - **EP：0 新阵亡**。E25 (4HP) 攻击 Eli（18→Eli 3 幸存）后被 Eli 反击/或阵亡 → E25 死；E27 3→(4,21) 移动未攻击；**E7→(0,23) 仍完全被动（从未攻击；连续 4 个 EP 未打 3HP Isadora）**；其余不变。
  - → **r4 T10m（`ch25_r4_010_t10m.sav`）**：Eli 3/21@(1,24)、Hector 26、Lyn 30、Oswin 39、Wil 13@(5,21)、Nils 4（被 Pent 背@(8,21)）、Isadora 3@(0,24)、Hawkeye 51@(4,22)、Louise 28@(3,23)、Pent 33@(8,21)。敌 28（E25/E26/E28 死）：**新 E22 38@(3,8) cls252（Harken 敌方 Hero，T9 末出现；因仅杀 E9 Sage 1 个魔法高位 → Harken 非 Karel）**；E7 11@(0,23)、E27 3@(4,21)、E21 22@(10,7)、E6 22@(5,9)、E5 22@(7,14)、E8 22@(11,19)、E9 21@(10,17)、E29 (10,19)、E30 (10,18)…
- **T10（`t229_r4t10.py`）**：
  - ① **Hawkeye (4,22) 原地 Killer axe→E27 (4,21)：击杀（3→0）✓**。
  - ② Louise (3,23)→(2,22) 想射 E7：**菜单无 Attack**（E7 在 (0,23)，(2,22) 距 3 > 射程 2；我算错）→ 回退 (3,23)。
  - ③ Lyn (5,20)→(3,22) **不可达**（原地）；④ Wil (5,21)→(4,21) ✓（躲开）；⑤ Pent (8,21)→(6,24) **不可达**（仍在 (8,21) 背 Nils）。
  - ⑥ End（光标 (8,5)→(3,21)→A，菜单含 End）✓ → **EP：0 新阵亡**（无人受伤）→ **r4 T11n（`ch25_r4_011_t11n.sav`，27 敌，T11 起）**。
  - 敌 T11n：**E7 11@(0,23)（仍被动）**、E23 21@(4,14)、E24 22@(2,14)、E5 22@(7,16)、E6 22@(7,9) 盗贼、E9 21@(10,17)、E8 22@(11,19)、E29 21@(10,19)、E30 23@(10,18)、E18 23@(12,13)、E14 27@(10,15)、E19 22@(14,19)、E21 22@(8,9)、**E22 Harken 38@(6,8)**、E11/E12/E20、E0 41@(21,4)、E1-4、E10 23@(10,8)、E13 23@(13,9)、E15-17。
  - 我方 T11n：Eli 3/21@(1,24)⚠、Hector 26@(6,23)、Lyn 30@(5,20)（无武器）、Oswin 39@(7,20)（无武器）、Wil 13/29@(4,21)⚠、Nils 4（被 Pent 背@(8,21)）、Isadora 3/33@(0,24)⚠（无武器）、Hawkeye 51@(4,22)（Killer axe 约 2 次）、Louise 28@(3,23)（Silver bow 约 12 次）、Pent 33/34@(8,21)（背 Nils；Elfire 约 20、Physic 约 6、Rescue）、Merlinus 26@(1,19)；Kent 阵亡（1/1）。
- **教训**：★E7（11HP wyvern @(0,23)）连续 4 个 EP 完全被动（既不动也不攻击；3HP Isadora 邻接也安全）→ 可视作废棋，但别依赖（可最后清掉）。★背人（Rescue carry）者仍可攻击/移动（Pent 菜单含 Drop）。★Louise 原地射箭自动目标选中 E26（25HP）而非 6HP E25 → 自动目标不可预测（非简单按 HP/索引）。★雪/晴：T11 起可能有雪（T11-15；下轮实测）。★Harken 已出现（敌方 Hero 38HP，cls252，@(6,8)）；可说得的：Eli/Hector/Oswin/Isadora；或杀之。★T11 目标：清残余法师（E5/E9/E8/E29/E30/E23/E24/E14/E19...）与盗贼 E6（开箱→逃），推进王座 Kenneth (21,4)；保 Eli 3 与 Isadora 3 与 Wil 13。


## R1391 第25章 restart-03（Round 119/256）：**T11、T12 连过（0 新阵亡，仍 1 阵亡 Kent）→ r4 T13p（`ch25_r4_013_t13p.sav`，26 敌，T13 起，雪）**；E7 已杀；★霜降：Physic 治愈范围有限（Eli/Isadora 不在范围 → 未能治疗）
- **T11 实测：雪**（`t230`：Wil→(4,18) 3 格 ✗、Eli→(2,21) ✗、Isadora→(1,22) ✗、Hawkeye→(4,18) ✗ → T11 起雪；T11-15 雪）。
- **T11（`t231_r4t11.py`，`011_t11n`→`012_t12o.sav`）**：
  - ① **Louise (3,23)→(2,23)：Silver bow→E7 (0,23) 距离 2 → 28 伤 → E7 11→0 击杀 ✓**（Louise 28/28；Silver bow 13→11 次）。
  - ② **Pent Physic 治疗失败**：Pent（8,21，背 Nils）菜单 ['Staff','Trade','Wait'] → Staff→Physic → 目标列表只有 **Wil 13/29、Oswin 31/39 两项**（用 Down/Up 来回循环 24 次都只有这两项）→ **Eli (3/21)、Isadora (3/33)、Nils 不在 Physic 范围**（距离：Eli 10、Isadora 11；Wil 4、Oswin 1）→ 退出、未治疗。
  - ③ Hawkeye (4,22)→(4,20) ✓；其余待命；End（光标 (4,4)→(3,21) 菜单 ['Status','Options','Suspend']→Up+A）→ EP：**0 新阵亡**（Oswin 39→31，8 伤；其余无伤；E5→7,18；E21→8,11；Harken→7,10；盗贼 E6→12,9）。
  - → **T12o（`012_t12o.sav`，26 敌）**：Eli 3@(1,24)、Hector 26、Lyn 30、Oswin 31/39@(7,20)、Wil 13@(4,21)、Nils 4（被 Pent 背@(8,21)）、Isadora 3@(0,24)、Hawkeye 51@(4,20)、Louise 28@(2,23)、Pent 33@(8,21)。
- **T12（`t232_r4t12.py`，`012_t12o`→`013_t13p.sav`）**：
  - Pent Physic 再次尝试：目标列表仅 Wil 13/29 与 Oswin 31/39（Down 12 次/Up 12 次）→ 仍无 Eli/Isadora → 退出；未治疗。
  - End → EP：**0 新阵亡**（无人受伤！E5 (7,18)→(7,19)、E21→(7,12)、Harken→(7,13)、盗贼→(13,10)；E29/E30/E8/E9 等不动不攻）。
  - → **T13p（`ch25_r4_013_t13p.sav`，26 敌）**：我方同上（Eli 3、Oswin 31、Wil 13、Isadora 3、Hawkeye 51@(4,20)、Louise 28@(2,23)、Pent 33@(8,21) 背 Nils、Hector 26@(6,23)、Lyn 30@(5,20)、Hector/Lyn/Oswin 无武器；Kent 阵亡）。
  - 敌 26：E0 41@(21,4)、E1 22@(21,6)、E2 (20,10)、E3 (22,10)、E4 (21,10)、E5 22@(7,19)、E6 22@(13,10) 盗贼、E8 22@(11,19)、E9 21@(10,17)、E10 23@(10,8)、E11 (19,16)、E12 (20,16)、E13 23@(13,9)、E14 27@(10,15)、E15 (2,2)、E16 (1,2)、E17 (3,2)、E18 23@(12,13)、E19 22@(14,19)、E20 (16,20)、E21 22@(7,12)、E22 38@(7,13)（Harken）、E23 21@(4,14)、E24 22@(2,14)、E29 21@(10,19)、E30 23@(10,18)。
- **关键新认知**：
  - ★**Physic 治愈范围有限**：Pent 在 (8,21) 时只有 Wil（距 4）与 Oswin（距 1）可选；Eli（距 10）与 Isadora（距 11）不在范围 → 范围约 ≤9 格（或 ≤7；待测）。→ 要给 Eli（1,24）/Isadora（0,24）用 Physic，Pent 必须走近：如 Pent→(6,22)（距 Eli 7、Isadora 8）或 (5,23)（距 Eli 5、Isadora 6）。
  - ★**雪天（T11-15）移动极小**：Eli/Wil 2 格；Isadora 3 格不行（(0,24)→(1,22) 3 格 ✗）；Hawkeye 4 格不行（(4,22)→(4,18) ✗）；Pent 2 格（(8,21)→(4,20) 不行；→(6,21)/(7,22) 待测）。
  - ★**Harken 逼近**：E22 38（Hero）(3,8)→(6,8)→(7,10)→(7,13)，每回合 1-3 格（雪）；E21→(7,12)；E5→(7,19)。
  - ★**法师被动**：E29/E30/E8/E9/E23/E24/E14/E19 多回合不动不攻；E5 仅偶尔打 Oswin（8 伤）；E6 盗贼往右/上走（(7,9)→(12,9)→(13,10)）。
- **下一步（T13p，T13 雪，1 阵亡已用→之后 0 阵亡）**：① 试 Pent→(6,22) 或 (5,23)（雪 2 格；若可达）→ Staff→Physic 看 Eli (3/21) 是否进列表 → **治 Eli 3→21**（最重要；Eli 必须最终走到 (21,4) Seize）；② 也可先治 Isadora/Wil/Oswin；③ 杀 E5 22@(7,19)（距 Oswin 1、Lyn 3、Pent 3、Hawkeye 4；Pent→(7,21) 可 Elfire 距 2 杀之）或让 Oswin/Lyn 扛（8 伤）；④ 应对 Harken：让 **Hector**（26HP 无武器）或 Oswin 靠近 → 邻接 Talk 说得（或 Eli/Isadora，但两人 3HP 危险）；⑤ 之后 T16-20 晴 → 推进王座 Kenneth (21,4)（物理打）→ Eliwood 占 (21,4) Seize；清残余法师/盗贼；T9 已过故 Harken 线已定（已出现）。


## R1392 第25章 restart-03（Round 120/256）：**★T13 突破：Pent→(6,22) 后用 Physic 成功治疗 Eli 3→21 → r4 T14q（`ch25_r4_014_t14q.sav`）**；T14 两版均失败（A：Oswin 阵亡；B：Isadora 阵亡）→ 回载 T14q，仍 1 阵亡 Kent
- **T13（`t233_r4t13.py`，`013_t13p`→`014_t14q.sav`）**：
  - **Pent (8,21)→(6,22) 可达（3 格；Pent 为骑马/法师将军 → 雪中 3 格）**（雪中：步兵 2 格、骑马 3 格；Pent 成功 3 格 ✓）。
  - **Physic：目标列表 target0 = 「Eliwood HP 3/21」✓（从 (6,22) 距 Eli 7 在范围内）→ 治疗 → Eli 3→21/21 ✓✓**（Pent 33/34、背 Nils 同移 (6,22)）。
  - End（光标 (6,6)→(3,21) 菜单含 End → Up+A）→ EP：**0 新阵亡**（无人受伤）：E5→(6,19)；E21→(7,14)；Harken→(7,16)；E8 (11,19)；盗贼→(15,7)。
  - → **r4 T14q（`014_t14q.sav`，26 敌，T14 雪，1 阵亡 Kent）**：**Eli 21/21@(1,24) ✓**、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 31/39@(7,20)、Wil 13/29@(4,21)、Nils 4（被 Pent 背@(6,22)）、Isadora 3/33@(0,24)⚠、Hawkeye 51@(4,20)（Killer axe 2 次）、Louise 28@(2,23)（Silver bow 11 次）、Pent 33@(6,22)（背 Nils；Elfire 20、Physic 5、Rescue）。
  - 敌 26：E5 22@(6,19)（**Flux 暗魔，Elfire 只打 20 伤 → 22→2 未死**）、E21 22@(7,14)、**E22 Harken 38@(7,16)**、E23 21@(4,14)、E24 22@(2,14)、E8 22@(11,19)、E9 21@(10,17)、E29 (10,19)、E30 (10,18)、E18 (12,13)、E14 27@(10,15)、E19 (14,19)、E20 (16,20)、E10 (10,8)、E13 (13,9)、E6 22@(15,7) 盗贼、E15/E16/E17 (2,2)/(1,2)/(3,2)、E11/E12、E1-4、E0 41@(21,4)。
- **T14 尝试 A（`t234_r4t14.py`，作废 `015_t15r.sav`：Oswin 阵亡 → 2 阵亡违规）**：Pent (6,22)→(6,21) Elfire E5（20 伤 → E5 2 HP 未死；Pent 33 无反击；Flux 暗魔魔防高）；其余待命 → EP：**Oswin 0/39 阵亡**（31 HP；E24 的 Bolting 22？ + Harken (7,16)→(7,19) Brave sword 等）；Isadora 3 存活；E5 死（EP 中）→ 10 阵亡违规作废。
- **T14 尝试 B（`t235_r4t14b.py`，作废 `015_t15s.sav`：Isadora 阵亡 → 2 阵亡违规）**：Pent (6,22)→(6,21) Elfire E5（20→2）；**Hawkeye (4,20)→(5,19) Killer axe 杀 E5 ✓（2→0）**；**Oswin (7,20)→(7,22)（避开 Harken）✓** → EP：Harken (7,16)→(7,19)（未攻击）；E21→(7,16)；E8→(11,18)；盗贼→(16,5)；**Isadora 0/33@(0,24) 阵亡**（3 HP；疑 E24 (2,14) 的 Bolting/长射程 22 伤：距 12）→ 2 阵亡违规作废。
- **关键认知**：
  - ★**Physic 范围**：Pent 在 (6,22) 可治 Eli（距 7）；在 (8,21)（距 10）不可 → 范围约 7-9 格。
  - ★**E5 = 暗魔（Flux）**：Elfire 仅 20 伤（非 34）；22 HP 需两击（或 20+18 两击）；E5 的 Flux 打 Oswin 8 伤。
  - ★**E24 (2,14) 22HP 疑似 Bolting 长射程**：T14 尝试 B 的 EP 中 3HP 的 Isadora@(0,24)（距 12）阵亡；尝试 A 中 E24 似打 Oswin（距 11）。→ **Isadora 3HP 在 (0,24) 会被 E24 打**；且 Wil 13HP@(4,21)（距 9）也在 E24 射程内。→ T14 需：或移动 Isadora 出射程（如 (0,25) 距 13，待测），或用 Oswin 等吸引，或尽快杀 E24（雪天难达）。
  - ★**Harken 危险**：雪中 3 格/回合，(7,16)→(7,19) 后 Brave sword 可杀低血 Oswin（9-31HP）；**T15 可由 Oswin 走近邻接 Talk 说得**（Oswin 在 (7,22) 时 → (7,20) 与 Harken (7,19) 邻接 → Talk）。
  - ★T14 雪（T11-15）；T16-20 晴。
- **下一步（T14q，1 阵亡已用→之后 0 阵亡）**：防 E24 Bolting（Isadora 3 / Wil 13 在射程）与 Harken：① 先杀 E5（Pent→(6,21) Elfire 20→2 + Hawkeye→(5,19) 杀，或 Pent Elfire 两次）；② Oswin→(7,22) 避 Harken（T15 →(7,20) 邻 Harken (7,19) Talk 说得）；③ **Isadora→(0,25)? 测试是否出 E24 射程（距 13）**；或让 Oswin 留在 E24 射程内当靶（但会被 Harken 杀）→ 需错开：如 Oswin→(7,22)（E24 距 13 出）→ E24 目标或为 Isadora(12)/Wil(9)… hmm。备选：Isadora→(0,25)+Wil 留 (4,21)… E24 可能打 Wil（13，22 伤死）→ 需同时让 Wil 出射程（雪中到不了）或让 Isadora 当诱饵（会死）→ 或 **先给 Wil/Isadora 加血**（Physic 治 Isadora 3→23? 需 Pent 在 (6,22) → Isadora 距 8? 待测；治了之后 23 可挨 Bolting 22 一下不死 ✓！）→ T14 可先 Physic 治 Isadora（若在列表）→ 再慢慢；或治 Wil 13→29（挨 22 后 7 存活）。


## R1393 第25章 restart-03（Round 121/256）：**★★T15 说得 Harken 成功（Harken 加入，slot 24，Lv8 Hero 38HP，Brave sword 30）→ r4 T16v；T16 通过（0 新阵亡，仍 1 阵亡 Kent）→ r4 T17w（`ch25_r4_017_t17w.sav`，24 敌）**；★发现 E25（4HP wyvern）一直藏在 (0,25)（此前报告 y<25 过滤漏掉，T10 起敌数少算 1）
- **T15（`t239_r4t15.py`，`014_t14q`→`016_t16v.sav`）**：
  - **★Oswin (7,22)→(7,20)：菜单 ['Talk','Item','Wait'] → Talk → 目标列表「Harken HP 38/38」→ A → 对话 → Harken 加入！**（slot 24：Lv8 Hero 38/38@(7,19)，flag 0x0，item 0x0b×30 = Brave sword；敌方 E22 消失）。Oswin flag 0x2（已行动）。
  - Louise (2,23)→(2,24)：菜单无 Attack（E25 在 (0,25) 距 3 > 弓射程 2）→ 回退。
  - Pent (6,22) Physic → Wil 13→**29/29** ✓（Physic 6→5；目标列表：Isadora 3/33 → Oswin 31/39 → Wil 13/29）。
  - End：光标 (6,6)→T.go(3,21) → 菜单 ['Status','Options','Suspend','End'] → Up+A ✓。
  - EP：**0 新阵亡**：Oswin 31→22（9 伤）；Isadora 3 存活（E25 又未杀成）；E21→(8,19)；E8→(11,19)；E6 盗贼→(15,4)。
  - → **T16v（`ch25_r4_016_t16v.sav`）**：Eli 21@(1,24)、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 22/39@(7,20)、Wil 29@(4,21)、Nils 4（被 Pent 背@(6,22)）、Isadora 3@(0,24)、Hawkeye 51@(5,19)、Louise 28@(2,23)、Pent 33@(6,22)（Physic 5、Elfire 20）、Harken 38@(7,19)。
  - **★E25 发现**：T15u 时扫全部 40 敌槽发现 **E25 4/28@(0,25) wyvern（Steel lance 28 发）仍存活**——因报告过滤 `y<25` 被漏掉；自 T10 起它就在 (0,25)（贴 Isadora (0,24)），T14-B/C 中 Isadora 阵亡即其（或 Harken）所为。→ 此前档案 T10–T14q 敌数均少 1；T16v 实际 **25 敌**（24 列表 + E25）。
  - 敌槽字节对比：offset 68 值：E21/E25=0x00（主动：会移动+攻击）；E8/E9/E29/E30=0x1c（守备：不移动，仅射程内攻击——T15 EP 未攻）；E6=0x05（盗贼）；其余=0x03（多被动）。
- **T16（`t245_r4t16c.py` 部分成功但被 t246 重载覆盖 → `t247_r4t16d.py` 在 T16v 上重做）**：
  - t245 曾做：Harken (7,19) 原地 Brave sword→E21：FC「26×2/100%/暴击10」→ **E21 22→0 杀 ✓**；Louise (2,23)→(0,23) Silver bow→E25 (0,25)：**14×2 → E25 4→0 杀 ✓**（Louise 升 Lv6 28/29）；Pent Physic→Oswin 22→**39** ✓。但随后 t246（探测移动）重载了 T16v，以上作废。
  - **t247（T16v→T17w）**：Hawkeye (5,19)→**(8,20)** ✓；Wil (4,21)→**(8,21)** ✓；Oswin (7,20)→**(7,22)** ✓；Eli (1,24)→**(4,24)** ✓（均 Wait，flag 0x42）；Harken/Louise/Pent 未行动；End（菜单 Up+A）→ EP：
    - **E21 (8,19) 攻击 Wil (8,21)（Thunder 13 伤 → Wil 29→16）→ Wil 以 Steel bow 反击（射程 2）杀 E21 ✓**（E21 消失；Hawkeye 51 未受伤）。
    - **E25 (0,25)→(0,23) 4 HP**（仍未杀 Isadora；Isadora 3 存活）。
    - E6 盗贼→(14,3)；其余法师不动不攻（E8/E9/E29/E30 等保持原位）。
    - **0 新阵亡**（仍仅 Kent）。
  - → **T17w（`ch25_r4_017_t17w.sav`，24 敌）**：Eli 21@(4,24)、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 22/39@(7,22)、**Wil 16/29@(8,21)⚠**、Nils 4（被 Pent 背@(6,22)）、Isadora 3@(0,24)、Hawkeye 51@(8,20)、Louise 28@(2,23)、Pent 33@(6,22)（Physic 5、Elfire 20）、**Harken 38@(7,19)（Brave sword 30）**。
  - 敌 24：E0 41@(21,4)、E1 22@(21,6)、E2 (20,10)、E3 (22,10)、E4 (21,10)、E6 22@(14,3) 盗贼、E8 22@(11,19)、E9 21@(10,17)、E10 23@(10,8)、E11 (19,16)、E12 (20,16)、E13 23@(13,9)、E14 27@(10,15)、E15 (2,2)、E16 (1,2)、E17 (3,2)、E18 23@(12,13)、E19 22@(14,19)、E20 (16,20)、E23 21@(4,14)、E24 22@(2,14)、**E25 4@(0,23)**、E29 21@(10,19)、E30 23@(10,18)。
- **★地图（校正）**：`T.curpos()`（0x02029C90）返回的是**屏幕坐标**（y = 地图 y − 镜头顶 16），不是地图坐标；T.go/T.CX 用地图坐标（由 L.select(anchor) 设置）。→ 用 anchor（Oswin=3、Lyn=2 等；**不要用 anchor=0**：HUD 常显 "Eliwood" 会立刻误配）设置 CX，再用 T.go 地图坐标；不要用 curpos 做 go_verified。
  - 城堡：x=9 列是墙（y0-5）；大厅 rows 1-3、x10-24 为 Floor（(22,3)/(24,3)/(22,1)/(24,1) 是 Stairs）；row 4-5：x10-13 墙、x14/17 为 Brace（柱）、x15-16 为 Floor（row4）/ **Door（(15,5)/(16,5)）**、x18-24 墙；**row 6 的 (15,6)/(16,6) 是 Stairs**（城堡入口）；row 0 的 x19-20 是 Floor。王座 Kenneth 在 (21,4)（该格 OCR 读作 Floor/Wall 不定；从 (21,3) 可进入）。
  - 室外为 Plain/Forest（Forest 步兵 cost 2 → 移动格数减少）；**T16-20 晴**（T16 实测：Eli 3 格、Wil 3 格 ✓）。
- **下一步（T17w，1 阵亡已用→之后 0 阵亡）**：① **Louise (2,23) 原地 Silver bow → E25 (0,23)（距 2）→ 杀**（14×2=28 ≥ 4）；② Harken (7,19)→(9,18)/(10,20) 用 Brave sword 杀 E30 (10,18) 或 E29 (10,19) 或 E8 (11,19)；③ Hawkeye (8,20) Killer axe（最后 1 发）杀 E29/E30；④ Wil (8,21) → (9,20) 射 E29/E30（17 伤）；⑤ Pent (6,22) Physic 治 Wil 16→29 或 Elfire；⑥ 逐步清掉 (10,17)-(11,19) 法师群（E8/E9/E29/E30，守备型，靠近射程 2 内才反击）→ 北上穿过 (15,6)/(16,6) 阶梯 → 大厅 → 王座 (21,4) 杀 Kenneth（41HP，Brave sword 约 15×2/回合）→ Eliwood 占 (21,4) Seize。每场 ≤1 阵亡（Kent 已用）。

- **补记 T14-D（`t237_r4t14d.py`，`014_t14q`→`015_t15u.sav`，有效）**：**Hawkeye (4,20)→(5,19) Killer axe→E5 (6,19)：26 伤 → E5 22→0 杀 ✓（无伤）**（E5 已死 → Pent 步骤跳过）；**Oswin (7,20)→(7,22)** ✓；End（光标 (7,6)→(3,21) 菜单含 End → Up+A）→ EP：**0 新阵亡**（Isadora 3 存活、Oswin 31、全员无伤）；E21→(7,16)、Harken→(7,19)、E8→(11,18)、盗贼→(16,5) → T15u（`ch25_r4_015_t15u.sav`）。→ 随后 T15（t239）由此说得 Harken。


## R1394 第25章 restart-03（Round 122/256）：**T17 通过（0 新阵亡，仍 1 阵亡 Kent）→ r4 T18x（`ch25_r4_018_t18x.sav`，23 敌、T18 晴）**；★E25 已杀；★发现 (9,18)/(9,19)/(9,20) 等格不可达（疑墙/地形阻隔）→ 需重新找去城堡/法师群的路
- **T17（`t248_r4t17.py`，`017_t17w`→`018_t18x.sav`）**：
  - ① **Louise (2,23) 原地 Silver bow→E25 (0,23)（距 2）：14×2 → E25 4→0 杀 ✓**（Louise 28/29；Silver bow 12→11）。
  - ② Harken (7,19)→(9,18)：**不可达**（菜单空）→ 未动。
  - ③ Hawkeye (8,20)→(9,19)：**不可达** → 未动。
  - ④ Wil (8,21)→(9,20)/(8,20)：**不可达** → 未动。
  - ⑤ **Pent (6,22) Physic→Wil 16→29/29 ✓**（Physic 5→4）。
  - ⑥ **Eli (4,24)→(5,22) ✓**（3 格；Wait）。
  - End（菜单 Up+A）→ EP：**0 新阵亡**，**无人受伤**（E29/E30/E8/E9 未攻；E23/E24 未动）；E6 盗贼→(14,7)。
  - → **T18x（`ch25_r4_018_t18x.sav`，23 敌）**：Eli 21@(5,22)、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 22/39@(7,22)、Wil 29@(8,21)、Nils 4（被 Pent 背@(6,22)）、Isadora 3@(0,24)、Hawkeye 51@(8,20)、Louise 28/29@(2,23)、Pent 33@(6,22)（Physic 4、Elfire 20）、Harken 38@(7,19)。
  - 敌 23：E0 41@(21,4)、E1 22@(21,6)、E2 (20,10)、E3 (22,10)、E4 (21,10)、E6 22@(14,7) 盗贼、E8 22@(11,19)、E9 21@(10,17)、E10 23@(10,8)、E11 (19,16)、E12 (20,16)、E13 23@(13,9)、E14 27@(10,15)、E15 (2,2)、E16 (1,2)、E17 (3,2)、E18 23@(12,13)、E19 22@(14,19)、E20 (16,20)、E23 21@(4,14)、E24 22@(2,14)、E29 21@(10,19)、E30 23@(10,18)。
- **★移动探测（`t246`/`t248`/`t249`）**：
  - T16 晴实测：Eli (1,24)→(4,24) 3 格 ✓；Wil (4,21)→(7,21) 3 格 ✓；Hawkeye (5,19)→(8,20) ✓；Wil→(8,21) ✓；Oswin (7,20)→(7,22) ✓；Eli (4,24)→(5,22) ✓。
  - **不可达**：Hawkeye (5,19)→(9,19) ✗；(8,20)→(8,18) ✗ 但 (8,17) ✓；Harken (7,19)→(9,18) ✗；Hawkeye (8,20)→(9,19) ✗；Wil (8,21)→(9,20) ✗；Oswin (7,20)→(5,22) ✗（(6,21) 疑 Forest cost 2）；Eli (1,24)→(6,24) ✗（(5,24) 疑 Forest）。
  - → **(9,18)/(9,19)/(9,20) 一带不可达（疑墙/地形）**；但 (8,17) 可达（说明可沿 x=8 向北绕）。→ 下轮先用**地形扫描**（cursor T.go 用地图坐标，CX 由 L.select(anchor) 设置；`t250`）确定路线：可能需沿 x≤8 向北到某行再东进，或走城堡入口 (15,6)/(16,6)。
  - ★**取消移动**：选好落点按 A 后（菜单出现）按 B 可取消移动（单位回原位；`t249` 首次 B 成功，第二次未成功——时机问题，建议 B 后 sleep .8 并校验 pos）。


## R1395 第25章 攻略研究（Round 123/256，用户指示：「你上完搜一下这一章应该怎么打，然后重来吧」→ 随后「更新github和主页，暂停游戏」）：**攻略要点 + 重开计划（ch25-restart-04，从 T1）**
- **用户指令**：先联网查该章打法，然后重开本章；本轮完成研究、整理重开方案，**游戏按用户要求暂停**（未实际开新线；恢复点仍为 `saves/states/ch25_r4_018_t18x.sav`）。
- **参考来源**：
  - Fire Emblem Wiki「Pale Flower of Darkness (Kenneth)」https://fireemblemwiki.org/wiki/Pale_Flower_of_Darkness_(Kenneth) （章节数据/敌兵表/增援/说得条件/宝箱/Boss）
  - IGN「Chapter 25: Pale Flower of Darkness」https://www.ign.com/wikis/fire-emblem/Chapter_25:_Pale_Flower_of_Darkness
  - RPGClassics Ch25 https://shrines.rpgclassics.com/gba/fe7/ch25_e.shtml
  - 中国军械库「艾篇第25章 黑暗的白花 流程攻略」https://chinesearmormen.com/fire-emblem/fire-emblem-blazing-blade/fe7-fe8-gonglue-a25/
  - 游戏基因「全收集攻略 艾利乌德篇·第25章」https://gamegene.cn/wiki/1229
  - B站「困难S评价全流程解说 艾利乌德篇25章」https://www.bilibili.com/opus/988836123064139812
  - 火花天龙剑「艾利乌德篇H难度最速过关攻略」http://bbs.fireemblem.net/read.php?tid=183976
- **章节机制（攻略与本线实测互相印证）**：
  - **雪暴**：开场下雪；每 5 回合开关一次直到 T30（wiki）。本线实测：T1-5 雪、T6-10 晴、T11-15 雪、T16-20 晴（T18 晴）。雪中：步兵 2 格/回合、骑马 3 格；**飞行单位（飞龙）不受影响（mov 7）**；无雾。
  - **目标**：Seize 王座 (21,4)。**Boss Kenneth**：Bishop Lv13，41HP，Mag19/Skl16/Spd13/Lck6/Def9/**Res21**，站王座（DEF+2、AVO+20），**不移动**，武器 Aura（射程 1-2）+（本 Normal 版为 Aura 0x42×20，无 Purge；r4 实测 E14 才是 Purge 携带者——wiki 的「Kenneth 带 Purge」是 Hard 版）。**魔防极高 → 必须用物理单位打**（Harken Brave sword / Hawkeye Killer axe / Wil·Louise 银弓等）；魔法（Pent Elfire、Lyn 等）伤害低。
  - **Harken / Karel**：T9 结束前击破 **≥2 名指定魔法高位（Sage E9、Bishop E14、Druid E15）→ Karel**（NPC，Eliwood/Lyn 说得）；**≤1 名 → Harken**（敌方 Hero，Eliwood/Hector/Marcus/Lowen/Oswin/Isadora 邻接 Talk 说得）。**本线 T9 结束前只杀了 E9（Sage）1 名 → Harken** ✓（r4 T15 已由 Oswin Talk 说得，slot 24：Lv8 Hero 38HP、Str21/Skl20/Spd17/Lck12/Def15/Res10、**Brave sword 30 发**）。
  - **Harken 的 Brave sword**：每击 2 连 → 一回合 4 击；对 Kenneth：伤害约 19/击（21+9−(9+2 王座)=19），3 击即 57≥41 → **一回合可杀 Kenneth**（命中约 69%/击，4 击至少中 3 的概率约 63%）；也可先用 Hawkeye/Wil/Louise 削血再让 Harken 收。r4 线已拥有 Harken，重开时要注意**T9 前别杀 E14/E15**，确保还是 Harken。
  - **敌 25 初始配置（Eliwood Normal）**：Kenneth（Bishop 41HP Aura）；9 Mage（Thunder，其中 **E19 带 Bolting 0x3a×5，射程 3-10**）；3 Shaman（Flux）；5 Wyvern Rider（Steel lance，mov7）；1 General（Short spear，E7）；1 Sage（Elfire+**Chest key**，E9）；2 Monk（Shine）；1 Bishop Lv5（Shine+**Purge**，E14）；1 Druid Lv5（Nosferatu+Eclipse，E15）；1 Bolting Mage（E19）。
  - **超远射程威胁**：**E19 Bolting（射程 3-10，5 发，有效半径 mov5+10=15）** 与 **E14 Purge（射程 3-10，4 发，mov6+10=16）**。两者只打射程内目标，弹药有限；r4 实测 T6 后 E19 弹尽（变无武器被动），E14 Purge 也耗尽后改 Shine。攻略：「多注意一下右下门前的魔道士（E19），他的攻击范围可不小」；IGN：「先处理远程法师，或带魔防高的单位/长弓/沉默，并算另一名远程法师能否补刀」。
  - **增援（Eliwood Normal）**：T2、T3 结束各 2 Wyvern（左上，E25/E26、E27/E28）；T4 结束（本线为 T4 末/进 T5 时）右下阶梯 Mage+Monk（E21/E22 等）；T6 结束：右下阶梯 Shaman+Mage、左下 2 Wyvern、上方阶梯 Shaman（本线 T6 末起出现 E29/E30 等）；T8 结束：上方阶梯 Mage、左边盗贼；T9 结束：Harken（或 Karel）。** Kenneth 被击破后除 Harken 外全部增援停止**（wiki）。
  - **盗贼**：T8 末从左上出现，会开箱/开门，开完往北逃；身上 Lockpick 可偷。**宝箱**：左上 Guiding Ring、中 Blue Gem、右下 Talisman（r4 已见 (16,5) 是 Chest）。**若想留宝箱，必须在盗贼开完前到达/堵住**（攻略：一队快速进建筑到宝箱房，T8-9 前到）。
  - **开门**：城堡南门 —— 阶梯 **(15,22)/(16,22)** → 门 **(15,21)/(16,21)** → 地板 **(15,20)/(16,20)** → 庭院 rows 17-19（x10-24 地板）→ 北出口约 **(19,16)/(20,16)** → 东侧/上层走廊 → 王座 **(21,4)**。门需 **Door Key** 或盗贼开锁（本线 Wil 物品栏长期带 0x69×1，疑为 Door Key，恢复后先在游戏内 R 键核对；若无钥匙，可考虑让盗贼/等增援盗贼开门或改走别的入口——重开前先确认）。
  - **推荐打法（综合攻略 + r4 教训）**：
    1. **T1-T5（雪）不要硬拼左下角**：用 r4 已验证的安全位（Eli→(4,23)→(2,23)；Hector 藏 (6,23) Forest；Nils 纯水；Kent (6,22)/(6,24)；T1-T5 可 0 阵亡到 `ch25_r4_006_t6f.sav` 状态：Eli 7@(1,23)、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 39@(7,20)、Kent 26@(6,24)、Wil 29@(3,22)、Nils 4@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)、Merlinus 26@(1,19)；31 敌、T6 晴）。
    2. **T6 雪停后（T6-10 晴 5 回合）立刻转向东进**：r4 失误是在左下角和飞龙群缠斗 10 多回合。新线 T6 起应把 Hawkeye/Pent/Louise/Lyn/Wil/Isadora/Kent 主力沿 row 22-24 向东推进到 **(15,22)/(16,22)**，打开 (15,21)/(16,21) 门进庭院；留 1-2 人（Hector 肉盾 + 弓手/治疗）在后方保 Merlinus/Eli，或把 Eli 背着走。
    3. **优先杀 E19、E14**（远程书携带者）与各 Thunder 法师（低 HP、高威胁）；物理单位上前，注意雷书对低魔防（Hector Res0、Oswin 等）的伤害。
    4. **T9 结束前只杀 ≤1 名指定魔法高位**（E9/E14/E15），确保 Harken；**T10 出现后让 Oswin/Hector/Eli/Isadora 邻接 Talk 说得**（r4：Oswin (7,22)→(7,20) Talk 成功）。
    5. **Harken 入队后**：用 Brave sword 直接冲王座 (21,4) 杀 Kenneth（或 Hawkeye/Wil/Louise 先削），再由 **Eliwood 站上 (21,4) Seize** 通关。
    6. 若有余力：一队进宝箱房拿 Guiding Ring/Blue Gem/Talisman（或先杀/堵盗贼）。
- **重开方案（恢复后执行，未开始）**：
  - 新 timeline **`ch25-restart-04`**，save_prefix **`ch25_r5_`**；把 `ch25-restart-03` 标 `abandoned`（r4 的 Kent 阵亡 + 左下角停滞仅作失败参考；仍保留其全部存档/证据）。
  - 起点：拷贝 **`saves/states/ch25_r2_001_t1.sav`** → `saves/states/ch25_r5_001_t1.sav`（= r4 T1 同态，25 敌、全员满血、11 人 + Merlinus）。可选更早从 `ch24_r2_016_prep.sav` 重部署（同阵容）。
  - T1-T5 可直接复用 r4 的 **t190→t191/t196→t197→t198→t209** 成功序列（0 阵亡到 T6f）；T6 起按新路线走东面。
  - 当前游戏状态：**已暂停**（用户指示），恢复点仍为 `ch25_r4_018_t18x.sav`（restart-03 T18x）；恢复后第一步即执行上述重开。


## R1396 第25章 restart-04 建线准备（Round 124/256）：**新线 `ch25-restart-04`（save_prefix `ch25_r5_`）登记 + T1 起点存档 `ch25_r5_001_t1.sav` 已备好 + 可执行脚本 `t260_r5t1.py`；本轮未按键（用户上轮要求暂停游戏）**
- **用户指令状态**：上轮「更新github和主页，暂停游戏」→ 游戏保持暂停；本轮只做**不触碰模拟器**的准备工作，等用户明确说继续再开打（项目红线：用户叫停时不按键）。
- **已完成的准备**：
  - `saves/states/ch25_r5_001_t1.sav` = `ch25_r2_001_t1.sav` 的**逐字节拷贝**（sha 一致），即 Ch.25 T1 起点：25 敌、11 名上场单位 + Merlinus 全员满血、全部未行动。
  - `data/timelines.json` 新增 **`ch25-restart-04`**（status active、parent `ch25-restart-03`、latest `ch25_r5_001_t1.sav`、turn 1）——`ch25-restart-03`（r4）暂保留 active，等 r5 真正开打后再标 abandoned。
  - `tools/tmp/t260_r5t1.py`：restart-04 的 T1 脚本（照 `t190_r4t1.py` 的成功序列改写：Eli→(6,23)、Hector→(6,21)、Kent→(5,21)、Nils→(8,23)，然后 End → 存 `ch25_r5_002_t2.sav`）。
- **开打顺序（恢复后照做）**：
  1. 启动 mGBA + Lua 桥（`tools/mgba-bridge/fe7_bridge.lua`，端口 8765）→ `fe7ctl.py ping`。
  2. `load ch25_r5_001_t1.sav` → 运行 `t260_r5t1.py` → 得 `ch25_r5_002_t2.sav`（预期 EP 零伤害，与 r4 T1 一致）。
  3. T2-T5 依次复用 r4 脚本（`t196_r4t2c.py`→`t197_r4t3c.py`→`t198_r4t4e.py`→`t209_r4t5v6.py`），只改存档路径为 `ch25_r5_*`；到 T5 末预期 **0 阵亡**、T6 起点状态与 `ch25_r4_006_t6f.sav` 同态（Eli 7@(1,23)、Hector 26@(6,23)、Lyn 30@(5,20)、Oswin 39@(7,20)、Kent 26@(6,24)、Wil 29@(3,22)、Nils 4@(8,23)、Isadora 33@(5,22)、Hawkeye 51@(7,22)、Louise 28@(8,22)、Pent 33@(5,23)、Merlinus 26@(1,19)）。
  4. **T6 起改走东线**（r4 最大失误是 T7-T17 困在左下角）：雪停后主力东进 (15,22)/(16,22)，开门进庭院，再北上王座。


## R1397 第25章 restart-04（Round 124/256）：**r5 新线开打——T1~T5 全程 0 阵亡（比 r4 少死 Kent），T6 用「抱起 Eliwood/Nils」方案通过（仅 Kent 阵亡 1 人，规则内）→ r5 T7**；★敌人 AI 会集火「最弱单位」；★E19 Bolting 已打空、E14 Purge 已耗尽
- **用户放行**（对话确认「现在开打 restart-04」）后：启动 mGBA 0.10.5 → Ctrl+O 载 `roms/FE7.gba` → 工具→脚本→`dofile("F:/autoFE/tools/mgba-bridge/fe7_bridge.lua")` → 运行（日志 `listening on 127.0.0.1:8765`）→ `fe7ctl.py load saves/states/ch25_r5_001_t1.sav`。
- **T1（`t260_r5t1.py`）**：Eli (6,21)→(6,23)、Hector (6,19)→(6,21)、Kent (3,21)→(5,21)、Nils (8,21)→(8,23) → End → **EP 零伤害** → `ch25_r5_002_t2.sav`。
- **T2（`t261_r5t2.py`，复用 r4 t196 逻辑）**：Eli→(4,23)、Hector→(6,23)、Kent→(6,22)、Nils 用 Pure water → **EP 0 阵亡、全场满血**（★比 r4 好：r4 此处死 Kent）→ `ch25_r5_003_t3c.sav`。
- **T3（`t262_r5t3.py`）**：Eli→(2,23) → EP 仅 Nils 14→5 → `ch25_r5_004_t4e.sav`。
- **T4（`t263_r5t4.py`）**：Pent Physic 治 Nils 5→14 → EP：Eli 21→1、Nils→4，0 阵亡 → `ch25_r5_005_t5.sav`。
- **T5（`t264_r5t5.py`）**：Physic 治 Eli 1→21、Eli→(1,23)、Kent→(6,24)、Wil→(3,22) → **EP 0 阵亡** → `ch25_r5_006_t6f.sav`（31 敌、T6 雪停，等价 r4 T6f 但没有 Kent 死亡）。
- **★重要情报（T6f 内存实测 `t266_ai.py`）**：
  - **E19（原 Bolting 魔道士）物品栏为空** → 5 发 Bolting **已全部打光**，不再有 3-10 格远程威胁；**E14 Bishop 只剩 Lightning（0x3f）**，Purge 也用完了。→ r4 的核心恐惧（双远程狙杀）在 r5 已自动消失。
  - **Lyn 其实带满武器**（之前误判「无可用武器」）：Iron sword 2、Horseslayer 16、Longbow 20、Red gem、Orion's Bolt。**Wil 第 4 件 = Door key**（0x69×1）→ 开南门 (15,21) 有钥匙。
  - 敌人 AI 字节 @+68：飞龙（cls28）多为 `0x00`（主动）；王座守卫 E29/E30 为 `0x1c`（守备不动）；E1-E4/E10-E20 多为 `0x03`。
  - 我方 11 人：Eli Lv4 21/21@(6,21)、Hector Lv8 26/26@(6,19)（Longsword 0x13×18，剑，斧系用不了）、Lyn Lv20 30/30@(5,20)、Oswin Lv20 39/39@(7,20)（Thunder 不可用）、Kent Lv10 26/26@(3,21)（Steel sword 12、Armorslayer 14、Silver bow 20 不可用）、Wil Lv11 29/29@(4,21)、Nils Lv1 14/14@(8,21)、Isadora Lv7 33/33@(5,22)（Silver sword 3）、Hawkeye Lv6 51/51@(7,22)（Killer axe 6）、Louise Lv4 28/28@(8,22)（Silver bow 16）、Pent Lv7 33/33@(5,23)（Elfire 22、Physic）。
- **★T6 四个版本（全部从 `ch25_r5_006_t6f.sav` 重载）**：
  - **v2（全员东进 row22，`t269`）**：Eli 被 3 只飞龙围杀 → **GAME OVER**（Lord 死）。
  - **v4（Pent Rescue Eli + 东进，`t270`）**：Rescue 成功，但 Dance 未刷新、Pent 停在 (4,23)；EP **Wil、Nils 双亡**（2 人，违规）。
  - **v6（原地据守 + Louise 点杀 E21，`t271`）**：Louise Silver bow 14×2 杀 E21（升 Lv5）；但 EP **Eli 被 4 只飞龙集火死 + Nils 死** → GAME OVER。
  - **★v7（`t272`，采用）**：**把 Eliwood 和 Nils 都用「Rescue」抱起来**（Hawkeye 背 Eli@(4,23)、Oswin 背 Nils@(6,22)），其余按兵；Louise 点杀 E21；Kent 移到 (7,24) → **EP 仅 Kent 阵亡（1 人，规则内）** → `ch25_r5_007_t7.sav`。
- **★★结论：本章敌人 AI 会「集火场上最弱单位」**。低 HP 的 Eliwood（7/21）和 Nils（4/14）是全场的仇恨中心：只要他们站在地图上，飞龙群会无视高 HP 单位、集体扑向他们（v6 里我方 8 人满血未受一击，Eli/Nils 却被杀）。**解法：用 Rescue 把 Eli/Nils 抱起来（被背的单位不会被攻击），直到需要 Seize 时再放下。**
- **T7 起点（`ch25_r5_007_t7.sav`，28 敌，T7 晴）**：Eli 21 被 Hawkeye 背@(4,23)、Nils 4 被 Oswin 背@(6,22)、Hector 17/26@(7,23)、Lyn 13/30@(5,20)、Wil 29@(2,22)、Isadora 33@(5,21)、Hawkeye 51@(4,23)、Louise 28@(8,22)、Pent 33@(5,23)；**Kent 阵亡（1/1 已用尽，之后必须 0 阵亡）**。近身敌人：E5 19@(4,20)、E6 18@(5,19)、E7 28@(4,21)、E8 19@(6,20)、E9 28@(5,24)、E25 28@(6,19)、E26 28@(7,22)、E27 29@(7,18)、E28 28@(7,20)；T6 末增援 E31@(11,3)/E32@(0,21)/E33@(0,23)/E34@(22,17)/E35@(22,19)。
- **下一步**：Pent 治 Lyn；用 Louise/Wil 弓 + Pent Elfire 在飞龙靠近时逐个点杀（弓对飞行有效），Hawkeye/Oswin 抱着 Lord/Dancer 往东走 row 22 → (15,22)/(16,22) 阶梯 → Wil 用 Door key 开 (15,21)/(16,21) 门 → 庭院 rows17-19 → 北出口 (19,16)/(20,16) → 王座 (21,4)。
