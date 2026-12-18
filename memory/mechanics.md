# 已掌握的游戏机制

最后更新：2026-12-17 07:10（Asia/Hong_Kong）

> 只记录亲眼从画面/界面确认的机制；游戏说明书或攻略里看到但未实测的内容不混入。

## 回合与行动

- 战斗按**我方回合（Player Phase）→ 敌方回合（Enemy Phase）**交替进行。
- 我方回合中，把光标放在己方单位上按 A 选中；蓝色格子表示移动范围；橙色格子表示从可移动格可攻击到的范围（序章中观察到）。
- 选中后，把光标移到蓝色范围内的目标格，按 A 移动；到达后出现行动菜单（如 Attack / Item / Wait / Seize）。
- 一个单位行动后，通常选择 **Wait** 结束其行动；使用伤药也会结束该单位行动，并在本回合没有其他可行动单位时触发敌方回合（序章实测：用完伤药直接进入 ENEMY PHASE）。
- 第 1 章教程明确说明：**所有蓝色单位行动完毕后，会自动进入敌方回合**；无需另找“End Turn”按钮。若仍有蓝方可行动，回合不会自动结束。
- 第 1 章教程规则：Lyn 被击败则 Game Over；其他蓝方单位被击败，本教程剩余章节不能再出战（不是永久死亡）。
- 骑兵使用 **Vulnerary 等非攻击指令后可以“move again”**（再移动）：第 1 章 Sain 用伤药后还能再移动；教程要求选择 Sain 并让其再动；实际我们选择原地 Wait 结束。攻击等指令会取消再移动。
- 移动后的行动菜单默认光标通常在**第一项**（如 `Item`、`Rescue`），要选 `Wait` 需按方向键移动高亮。不可凭“按 A 就是 Wait”的假设操作。
- 按 A 可在地图上查看光标所在格/单位的说明；地图下方会显示地形名与 DEF/AVO 补正。
- 压制（Seize）：把单位移动到任务指定的门格后，行动菜单出现 **Seize**；选择后通关。
- 画面不会在普通地图界面常驻显示回合数；本项目的回合数以自己的操作日志为准，并会标注“操作跟踪值”。

## 战斗预测与战斗画面

- 战斗预测面板：左侧红色列是敌方数值，右侧蓝色列是我方数值。行包括 HP、Mt（攻击力）、Hit（命中）、Crit（会心）；右侧的 **×2** 表示该方一回合攻击两次（需确认速度差）。
- 战斗画面底部：左红右蓝，分别显示双方的 **HIT / DMG / CRT**；下方是当前 HP 条。这里的 **DMG** 才是每次命中实际造成的伤害（首战：Lyn DMG 7，山贼 DMG 10）。
- 反击：一方攻击后若未死亡，会用武器反击；若攻击方速度足够，可再追打一次（首战出现 ×2）。实测首战顺序为：Lyn 先打 → 山贼反击命中 → Lyn 第二剑（会心）结束战斗。
- 会心：本次推断会心伤害为 **3 倍普通伤害**（7 → 21）；实例来自首战数值反推，非亲眼动画确认。会心率是百分比（首战 Lyn 3%，对 Batta 1%）。
- 命中率不是保证：39% 的反击也会命中；不要用“应该打不中”做安全假设。
- 等级与经验：战斗后获得经验；经验足够会升级并提升能力。序章确认 Lyn 升级后最大 HP 16→17；具体成长值未采集。

## 地形

- **Plain（平原）**：DEF 0，AVO 0（序章画面）。
- **Forest（森林）**：DEF 1，AVO 20（序章 HUD 显示；提供回避加成）。
- **Gate（门格）**：DEF 2，AVO 20（序章压制目标；Batta 初始所在）。
- 教程说明：从森林中战斗，敌人的攻击更容易 miss，而自己的攻击不受阻碍（“Battle an enemy from the woods, and the enemy will likely miss you. However, your attacks will be unimpeded.”）；反过来，敌人站在森林里也更难命中。第 1 章 Sain 两次攻击未中，其中一次被解释为敌人躲在森林里所致。**地形回避是双向的。**
- 地形信息可通过光标查看：画面底部地形窗口显示名称、DEF、AVO（以及可能其他修正）。第 1 章可用 START 显示/隐藏小地图（5 红点、3 蓝点）。
- 其他地形后续遇到再记录。

## 武器相克（第 1 章教程）

- 教程明示：**Swords best axes（剑克斧）／Axes best lances（斧克枪）／Lances best swords（枪克剑）**，即“武器三角（weapon triangle）”。
- 实测表现：同一名山贼（Iron axe）对 Sain：
  - Sain 用 Iron lance 时，山贼预测 Mt 6、Hit 76；
  - Sain 换 Iron sword 后，山贼预测 Mt 4、Hit 46；Sain 的命中/伤害面板也发生相应变化（Atk 15→13+、Hit 90→100+，界面带“+”显示）。
  - Kent 用 Iron sword 时，山贼预测 Mt 5、Hit 46，Kent 显示 Hit 100、Crit 3。
- 具体修正数值未从教程逐项核对；这里只记录实际显示的变化与教程结论，不推导完整公式。

## 选择与敌方威胁范围（第 1 章实测）

- 选中我方单位后，**蓝色格=可停留移动范围；橙色格=攻击范围，不能停留**。把光标停在橙色格按 A，移动会被拒绝（教程提示“Move me up next to the enemy”）。
- 教程所说的“高亮森林格”：选择 Lyn 后，教程会自动把光标移到一个森林格；正确做法是**确认那个被高亮/光标所在森林格**并按其确认，不要自行移到别的蓝格。第 1 章实际通过格为 **(87.5, 70)**（当时镜头下）。若自行移开再按 A，会被弹回。
- **对敌人按 A**：显示该敌人的**蓝色移动区 + 橙色攻击区**（敌方威胁范围）；按 B 返回普通地图。原版 FE7 没有常驻威胁范围 UI，需主动点选敌人。第 1 章用此确认东部山贼能否摸到 Lyn、Zugu 不移动。
- 敌方范围显示中的蓝色/橙色含义与“我方移动范围”类似：蓝色是敌人可站的位置，橙色是敌人从蓝格可攻击到的位置；**橙色格上的我方单位仍可能被攻击**，只是敌人不能站在那里。
- 对敌人按 A 进入范围显示时，ESC/B 返回；我方选择界面的 B 键在强制教学期间可能被禁用（攻略资料也提到教程会禁用 B），不能把“B 没反应”当成卡死。

## 物品与武器

- **Vulnerary（伤药）**：使用后恢复 HP（本次 6→16，推测恢复 10 点，但只实测了这一例）；每瓶 3 次使用次数；使用消耗一次本回合行动。
- **Iron sword（铁剑）**：序章装备；物品栏显示的 46 是耐久上限，首次查看时剩余 43（具体消耗了多少次、战前初始耐久未核实）。每次攻击消耗 1 点耐久。
- 物品栏界面显示当前武器、耐久、物品数量；右侧展示当前单位与该武器的战斗属性（如 Atk / Hit / Crit / Avoid）。

## 地图与界面

- 地图可卷动：光标移向边缘时，画面会滚动显示更多地图；本项目的光标操作会补偿屏幕坐标变化。
- 顶部右侧显示目标（如 Seize gate）；底部左侧显示光标所在格地形；底部右侧在对应状态显示单位 HP/名称。
- 续关／存档：章节过渡时会弹出存档界面（Save / Quit；三个存档位）；本次在第一个槽位完成游戏内存档。存档会记录章节标题与游戏时间。

## 第 2 章新增机制（Sword of Spirits 实测）

### 民家（Homes / Visit）

- 让单位移动到民家的格子上，会出现只含 **Visit** 的行动菜单；按 A 进入，听居民给信息。第 2 章三户民家必须由 **Lyn、Sain、Kent 各访问一户**（教程顺序）：Lyn (7.5,118)、Sain (23.5,118)、Kent (7.5,150)。
- 第 1 户提示西侧裂墙；第 2 户讲山/骑兵不能翻山与 **move again**；第 3 户讲 Mani Katti 的传说。民家与顶部的“两座小建筑”不是一回事（那两座是**要塞**）。
- 访问民家后，若是骑兵，会保留 remaining move 进入 move again（第 2 章 Sain 访问后可再移动）；然后还需选择 Wait（或再移动后 Wait）结束该单位行动。
- 第 2 章教程要求三家都拜访后才开放自由行动；不可跳过。

### 骑兵再动（move again）

- 骑兵（以及 Pegasus/Wyvern 等骑乘单位）**移动后若未进行攻击或杖类行动**，还能用剩余移动力再动一次；再次移动后选择 Wait，或用道具/访问等结束。攻击（或使用杖）会取消再动。第 1 章 Sain 用伤药后也有再动；第 2 章 Sain 访问民家后演示了这一点。

### 要塞、Pillar、Throne 地形

- **Fortress（要塞）**：比森林提供更多 DEF/AVO；站进去的单位在每回合开始回复少量 HP（教程原文：HP recover one turn is fairly small；具体数值未逐项实测）。城门、王座、Boss 所在地点也有回复效果。**敌我通用**。
- **Forest（森林）**：第 1 章实测 DEF+1、AVO+20；第 2 章继续为 Lyn 提供 +20 AVO。
- **Pillar（柱）**：第 2 章实测 DEF+1、AVO+20；守卫可以站上去（我们从画面确认守卫在 (167.5,54) 的 Pillar 上、HP12/20）。不要以为柱子不可站立，具体可通行性以移动范围/预览为准。
- **Throne（王座）**：第 2 章实测 Glass 在 (183.5,22) 时 DEF+2、AVO+20；也是 Seize 的目标格。
- **Plain**：DEF 0、AVO 0；**Floor**（神殿内部地板）：DEF 0、AVO 0。

### 可破坏的墙（Cracked wall）

- 第 2 章祭坛**西墙**有一面裂墙，位置在 **(135.5, 54)**（画面格坐标；墙上看得见裂纹）。只有从外侧相邻格 **(119.5, 54)** 才能攻击；在 (119.5,86) 贴着普通 Wall 没有 Attack 选项。
- 走到可攻击位置后，行动菜单会出现 **Attack**；目标是 Wall。第 2 章 Wall HP **30**，Mt/Hit/Crit 都显示 `--`，不会反击。Sain 的 Iron lance 显示 Mt **15**、Hit **100**；两次命中把墙从 30→15→0，之后该格变成 **Floor**（可通行），形成新入口。
- 厚墙/普通墙和裂墙都显示 terrain “Wall”；区别需靠地图上的裂纹视觉/是否出现 Attack 判断，不能只看地形名。

### Seize（压制）与菜单

- 目标为 **Seize throne** 时，须先击破王座上的 Boss；让 Lyn（Lord）走到王座格 **(183.5,22)**，行动菜单会多出 **Seize**（顺序：Seize / Item / Trade / Wait，默认指着 Seize）。
- **重要工具陷阱**：OCR 的 `menu_options` 曾漏掉菜单最上面的 Seize，只报 `Item / Trade / Wait`。实测截图里 Seize 清楚可见；按截图选 Seize 后立即进入章节结尾。以后在关键菜单前必须截图确认。
- Seize 后直接进入章节结尾剧情；**不要求全灭**：第 2 章 Seize 时仍有 2 名山贼未被击破。

### 敌人掉落与 Personal data（R 键）

- 第 2 章击败 Glass 后弹出教学：击败敌人后可能获得道具；单位最多携带 5 件，满时需要丢弃旧物；把光标放在敌人/盟友上按 **R** 看 Personal data，发黄光的物品是该敌人会掉落的；按左右方向键可换页。**Glass 是否实际掉落 Vulnerary 未在物品栏核对。**
- R 打开的 **Personal data** 第一页（1/3）显示 Str / Skill / Spd / Luck / Def / Res、Move、Con、Aid、Affin、Cond 与 Lv / EXP / HP。第 2 章用它对 Kent 记录了：Lv 2、EXP 20、Str 6、Skill 7、Spd 7、Luck 2、Def 5、Res 1、Move 7、Con 9、Aid 16、HP 20/20。
- 在存档界面之后/地图上 R 也可用；打开状态页后按 B 返回。

### 攻击菜单与取消

- 只有在**相邻**敌人或可破坏物时，移动到目的格后的行动菜单才会出现 **Attack**；隔着 2 格（Kent 在 (71.5,102) 与山贼 (103.5,102)）时菜单是 Rescue / Item / Trade / Wait，没有 Attack。别默认第一项是 Attack——当时误按 A 进入了 “Select a unit to rescue” 界面，连按 B 才退回。
- 移动后进入行动菜单，按 **B** 可以取消这次移动并回到移动范围（前提是尚未确认行动）。第 2 章 Sain 利用它从错误的 (119.5,86) 改走到 (119.5,54)，没有白白消耗回合。
- 菜单选项多时，默认高亮通常是第一项（如 Item / Rescue）；选 Wait 需要先按方向键移到最后。第 2 章曾用 Down×2/×3 选定 Wait。

## 第 3 章新增机制（Band of Mercenaries，已通关）

- **弓（Bow）**：射程 2；不能攻击相邻格；可越过墙/障碍射击（教程：“Obstacles won't affect your line of fire”）；若敌人无远程武器则无反击（间接战斗）。若敌我都能在射程内（如 Wil 对敌方弓兵），仍会有反击。对**飞行单位（天马/飞龙）**有特效；教程说 arrows will deal critical damage（不是会心，而是克制/特效伤害的表述）；对 Florina 必须避免敌弓。第 3 章 Wil 初用 Iron bow（45 次，Mt/Atk 12? 预测 Mt9/Hit92/Crit2 等依目标而变）。
- **天马骑士（Pegasus Knight）**：可飞越地形/墙（教程）；对斧枪剑通用（Slim lance 对斧不利？未逐项核对）；**极怕弓**；HP17/17，初始 Slim lance 30 次。本局 Florina 飞行可达跨墙位置。
- **村庄（Village）与保护**：红顶建筑是村庄；敌人先到会毁村（教程）；我方访问得到线索/金钱/同伴。第 3 章下村 (55.5,102) 使 Wil 加入；北村 (39.5,38) 给 2000G 并提示东南 Armory。村庄访问单位会站在村格上；访问后不能移动（Florina 访问后只出现 Wait）。
- **武器耐久**：每次攻击消耗 1；归零即损坏/从物品栏消失（教程）；R / 物品栏可查看剩余次数。第 3 章武器数字：Mani Katti 45、Slim lance 30、Iron bow 45（开局）；第 2 章 Iron sword 约 26 等。
- **Armory**：本局尚未进入/购物；攻略称东南有商店（Iron Sword 460G、Iron Lance 360G 等——未在游戏内核对，不写为已确认）。北村提示“There is an armory to the southeast of us.”
- **Ruins（废墟）**：第 3 章右上 Boss 区有多个 `Ruins` 地形格。Wil 可以站在 (215.5,38) 的 Ruins 上并射击 2 格外的 Migal；Lyn 尝试走到 (215.5,22) 的 Ruins 时移动被拒（没有落格菜单），(215.5,22) 也显示为 Ruins。**结论（局部观察）**：不是所有单位都能在这些废墟格落脚；Boss 上方的 (215.5,6) 是 Plain，Steel axe 只有 1 格射程，2 格外无反击。具体按职业/格子的通行规则尚未完全拆清，不要泛化到所有 Ruins。
- **Boss 行为**：Migal HP25、Steel axe；Turn 9–12 我方等待/逼近时，敌方回合仅剩他而未移动/未主动攻击；第 10–13 回合四箭均在原地射击。与攻略“Boss 不移动”一致，但本局只直接观察到这 4 个回合。
- **伤害与耐久**：Wil 对 Migal 每箭实际伤害 **7**（Mt 7、Hit 92 预测）；Iron bow 初始 45，本章共 6 次攻击（Turn1 一次、Turn2 一次、Migal 四次）；最后一箭前画面显示 40，射完未再读（应为 39）。Lyn 的 Mani Katti 对斧兵/剑士显示 Mt 12×2 / 11×2（对弓兵 11×2）；对 20 HP 斧兵实际 12×2 击杀，对 16 HP 剑士实际 11×2 击杀。**Prediction 的 Hit 不是 100 保证**：Sain 对森林弓兵 Iron sword Hit74 命中 9；第一击 Iron lance 64 未试，改剑后命中。
- **Vulnerary**：Lyn 物品栏有两摞各 3 次的 Vulnerary；使用一次仅该摞 3→2，另一个仍 3；实际回复 10 HP（6→16，上限 19）。**用药结束本回合**（Lyn 用药后本回合不能再行动）。
- **升级**：第 3 章 Lyn 升到 **Lv.5、EXP 7**（具体升级画面/逐项加点未完整采集）；Personal data 属性见 `characters.md`。
- **攻击范围/移动范围**：第 3 章镜头多次卷动；`cursor` 的 `cx/cy` 是**屏幕坐标**，会随镜头移动而与世界格坐标不一致。进行跨回合定位时，先看截图/重新 `status`，不要直接把旧屏幕坐标当同一世界坐标。第 3 章曾因此两次走到错误目标（如用 Sain 试图到 (119.5,70) 却非可停留格）；用截图重新确认后解决。

## 第 4 章新增机制（In Occupation's Shadow，已通关）

- **Protect NPC（保护目标）**：本关 HUD 显示 `Protect` 与 `Turn 1/7`…`Last Turn`；胜利条件不是击破 Boss/清光敌人，而是**撑过 7 回合**。第 7 回合敌方阶段结束后山贼撤退，出现“Curses! They're not human!”等对白。绿色 NPC（Natalie）不能移动/下命令，但可被攻击；她死亡即 Game Over（两次实测）。
- **正门是两格宽**：`(87.5,102)` 与 `(103.5,102)` 都是可站的门格。只占一格时敌人会从另一格进入；**Kent 站 (87.5,102)、Sain 站 (103.5,102)** 两格同时占住，门口才形成单格接触面。屏幕坐标会随镜头卷动，务必按当时画面/截图确认。
- **Natalie 房间入口**：最后回合让 Florina 站到 `(119.5,38)`（Natalie 下方唯一入口）；山贼无法越过，Natalie 存活。该格是最后回合的关键一格。
- **Handaxe（手斧）**：可近战也可投掷 2 格（间接战斗）。对 2 格外 Iron axe 山贼的预测：Dorcas HP30 / Mt11 / Hit63 / Crit3，对方无反击；对 2 格外 Iron sword 剑士（HP9）：Mt18 / Hit44 / Crit3，对方无反击。**44% 连续两次落空**，说明手斧命中不稳，不能当可靠收尾。
- **地图菜单 End**：在空格按 A 打开地图菜单，选项 `Unit / Status / Options / Suspend / End`（OCR 常漏 End）。第 2 回合教程后学会；用 Down×4 可把高亮移到 End。End 会结束我方回合，即使还有单位未行动。空格必须是可停留地形（墙格/某些界面可能没有 End 或行为不同）。
- **单位列表（Unit）**：地图菜单 → Unit（第一项）可看全员 `Name / Class / Lv / Exp / HP / Max`。最终列表 OCR 容易把 Lv 与 Exp 连写（如 `615 20/20` = Lv6 EXP15 HP20/20）；以 `ch4_13_final_party_list.png` 的 4x 放大画面为准。
- **伤药（Vulnerary）**：每次回复 10 HP（不超过上限）；使用后本回合该单位仍需选择 Wait（与第 3 章一致）。第 4 章最终路线用了 4 次：Sain 11→20、Kent 9→19、Dorcas 20→30、Lyn 14→20。Sain 初始 3 次；Kent 3 次；Dorcas 3 次；Lyn 有两瓶（各 3 次）。
- **升级**：Lyn 从 Turn 6 的 Lv5 EXP81 HP19/19 升到最终 Lv6 EXP15 HP20/20；Kent 从 Turn 6 的 Lv3 EXP75 HP9/20 升到 Lv4 EXP11 HP7/21。升级画面/逐项加点未采集；只记录当前面板。
- **NPC/敌我识别**：绿色单位（Natalie）不能操作；蓝色为我方；红色为敌方。游戏预测对 Iron axe/Iron sword/Iron bow 敌人有时统一显示 `Bandit`，要按武器区分。
- **敌方攻击阶段与最后回合**：第 7 回合 HUD 写 `Last Turn`；敌方阶段结束后立即进入撤退剧情，不出现 `Left 0`。战斗结果以对白“The enemy's fled…”与存档画面 `Ch. 4: In Occupation's Shadow` 确认。
- **卡顿/重启**：mGBA 被最小化到屏幕外后掉到约 14 fps 并占满 1 核；保存状态、关闭 mGBA、重新启动/载入 ROM/Lua 桥/状态后回到约 59 fps。用户开启快进后约 178 fps；帧数只是模拟器速度，游戏内回合仍按帧/按钮计算。

## 第 5 章新增机制（Beyond the Borders，已通关）

- **Cleric / Heal 杖**：Serra 无武器装备、不能战斗；A → Staff → Heal，选择受伤的我方（目标画面显示 HP10/17），Heal 后 HP 回满 17/17；使用后本回合仍要 Wait。Heal 的具体回复量未从公式读取，本局 10→17（+7）。
- **Mage / Fire**：Erk 的 Fire 射程 1–2；对 2 格外 Iron bow 弓兵（无远战武器）时无反击。法师 HP 少、防御低；对近战站 1 格外，对弓手可贴近（弓不能近战反击）。
- **绿色 NPC**：本章 Serra / Erk 初始是绿色 NPC；Lyn 相邻选 **Talk** 后两人一起变蓝加入。Turn 1 教学强制先与 Serra 对话。
- **斧/剑/枪相克（补充）**：Iron sword 对 Iron axe 有优势（Sain 对山贼/ Bug 时 Mt 提高、敌命中下降）；Steel axe 对 Slim lance（枪）有明显优势（Boss 对 Florina Mt16）。
- **2 格 Handaxe 打 Boss**：Dorcas 站在 Boss 斜角 (215.5,134) 与 Boss (231.5,150) 的曼哈顿距离为 2；Handaxe 可攻击且 Steel axe（射程1）不能反击。预测 Boss 的 Mt--/Hit-- 即无反击。
- **低命中不是计划**：Handaxe 44–64%、Fire 67%、Slim lance 74% 都可能失手；100% 命中（Sain Mt9/Hit100）才是可靠收尾。
- **单位列表在 Turn 5 的读数**：Lyn Lv6 EXP37；Dorcas Lv3 EXP93；Wil Lv3 EXP95；Serra Lv1 EXP11；Erk Lv1 EXP31；Kent Lv4 EXP61；Sain Lv4 EXP24；Florina Lv1 EXP93。Sain 从 Lv3 EXP55 → Lv4 EXP24（升级画面未采集）。
- **地图边缘/镜头**：`status.cursor.cx/cy` 在地图边缘可能异常（如 -5、240），以 OCR 名称、HP 和截图为准；选中单位后蓝色格才可停留，橙色为仅攻击范围。

## 尚未实测、不要当成已知

- 武器相克的具体百分比/数值公式；同伴与支援对话；商店/道具交易；舞娘/盗贼等职业；增援触发；难度选择；具体经验值公式；金币系统；斗技场等。

## 第 6 章新增机制（Blood of Pride，已通关）

- **Hit switches（踏板）**：蓝色 gem 格不是普通地形；单位必须移动到该格并选择 **Wait** 才触发，单纯经过不算。第一块 (8,1) 由 Rath 踩；第二块 (16,7) 由 Florina 踩；第三块 (12,1) 在 Bool 倒下后出现，由 Rath 踩。触发后 HUD 仍是 `Hit switches`，不显示 0/3 计数。
- **Visit（村庄）**：红顶屋的蓝门/村庄格要站上去按 A 选 **Visit**。北边红顶屋（col4,row2）→ Matthew 加入；中央 Village（col9,row4）→ Door Key；选错村庄只触发教程提示。章节 5 的村庄访问后不能再移动，本章 Kent 访问后出现了蓝色 Canto 范围（骑兵可再移动）。
- **Door Key**：一次性道具，任何人可用；站在门的相邻格按 A，行动菜单会出现 **Door**（排在最前）。Kent 在 (16,10) 对 (16,9) 的南门用掉一把；Matthew 从 (16,10) 守卫身上 Steal 到另一把（未使用）。
- **Lockpick / Door**：盗贼 Matthew 的 Lockpick 可开普通门（不需要 Door Key）；对门相邻按 A 菜单出现 **Door**。右上 Armorslayer 房的门在 (16,3)，Matthew 从 (16,8) 打开。
- **Steal**：盗贼站在相邻敌人旁，行动菜单出现 **Steal**；可偷取敌人身上非武器/非专属道具。本章 Matthew 从 (16,10) 的 Soldier 处偷到 Door Key（物品列表 Iron lance 45 / Door key 1，选择 Door key）。
- **Chest**：盗贼站到宝箱格，行动菜单出现 **Chest**（排在 Item 之前）；本章 Angelic Robe（(12,6)）与 Armorslayer（(16,1)）两个宝箱。开箱后道具进入盗贼物品栏；开箱结束行动。
- **Boss 揭示**：第二块踏板触发后，Bool（Knight Lv5，HP26、Steel lance、DEF10、RES0）与弓手出现在 (12,1)/(12,2)；Bool 不会移动，Steel lance 只有 1 格射程；两格外用 Short bow（Hit100）可无反击输出。Bool 倒下后第三块踏板出现在他原本的 (12,1)。
- **飞行绕墙**：Florina 的 Pegasus Knight 可直接从 (15,11) 飞到墙内的 (16,7) 踏板，不必等 Kent 开门后挤过门；飞行单位可以落在墙后的可通行格。
- **World vs screen 坐标 / 镜头偏移**：光标和截图坐标是屏幕坐标；镜头随光标滚动，最多偏移约 (48,64)。用 240×160 截图对参考地图做 16px 步长模板匹配，求 `(ox,oy)`，世界坐标 = 屏幕坐标 + 偏移。Turn 6 起点 `(16,0)`，下移后 `(48,48)`。`ch6_map_grid.png` 提供 col/row 网格。仅靠屏幕坐标会导致把橙格当可停留格（按 A 无菜单）。
- **只读内存单位槽（辅助定位）**：`fe7ctl.py read 0x0202BD50 0x10E0 --out tools/tmp/unit_slots.bin`；每槽 0x48 字节，前 10 槽为我方（Lyn/Sain/Kent/Florina/Wil/Dorcas/Erk/Serra/Rath/Matthew）；+0x10=x、+0x11=y（世界格 0-based）、+0x12=maxHP、+0x13=当前HP、+0x08=等级、+0x09=EXP。敌方在 0x0202BD50+0x11B8 起（Bool 0x11B8、弓手 0x1290、第二踏板守卫 0x12D8、南门守卫 0x1320）；只读，不写入。`tools/tmp/parse_units.py` 可直接打印我方位置。
- **Lua 桥 CLOSE_WAIT 掉帧**：每个 fe7ctl CLI 调用新建 TCP 连接；LuaSocket 未可靠检测对端 FIN，桥的 `clients` 表每帧遍历所有死连接。修复：`fe7ctl.py` 关闭前发 `bye`；`fe7_bridge.lua` 收到后关闭并移除。验证：修复前 41 条 CLOSE_WAIT/35.5 fps；修复后 0 条 CLOSE_WAIT/60.6 fps。
- **对白结束/章节结算**：第三踏板后是长对白 + 章节尾声（Rath 赠金、加入）；出现 `save_menu` 时选 Save（A）→ 存档写入 `saves/gba/FE7.sav`；之后还有章节尾声文字（“Araphen / Tus…”）。存档后单位 HP 被剧情恢复为满。

## 第 7 章新增机制（Siblings Abroad，进行中）

- **准备画面（Preparations）**：首次出现。显示 `Pick N more units 8/8`、`START: Fight!`、`SELECT: Unit List`；可看每人 Lv/EXP/物品；**Rath、Matthew 初始为灰（未上场）**。按 A 在灰名字上只会显示其状态（我们按 A 后顶栏仍 8/8，Rath 未上场；实际要换人需先取消一名已选单位再选，未验证）。
- **Bard / Nils / Play**：`Play` 可让我方**已行动（灰）**且**正交相邻**的队友再动一次；对角相邻不出现 Play；未行动队友也不能被 Play。Nils 不能战斗；Play 获得 EXP（Nils EXP10）。菜单示例：Nils 在 (3,2)（Florina 在 (4,2) 已 Wait）→ `Play | Visit | Item | Trade | Wait`；Nils 在 (4,5)（Lucius 在 (3,5) 未行动）→ 只有 `Item | Trade | Wait`，没有 Play。
- **Monk / Light 魔法 / Trinity of magic**：Lucius 的 Lightning 射程 1–2；Light 魔法对 Shaman 的 Dark 魔法有优势（教学：Lucius 对 Shaman Mt10 / Hit100 / Crit8，Shaman 的 Flux 对 Lucius Mt2 / Hit45 / Crit0）。对 Shaman 第一击 10（22→12），被反击 2（18→16）；第二回合 10×2 击破。Monk 的 Res 高，适合扛魔法。
- **Heintz 位置/槽位**：Boss slot 在 `0x0202CEC0`（`0x0202BD50+0x1170`），不在普通敌人 0x11B8 区；CharID 0x81，Lv5 HP22 pos(7,10)，固定不动（Turn 1–5 始终 (7,10)）。普通敌人为 0x11B8 起 10 个槽（+0x14D0 的 HP0/21 槽可能是被击破后的残留或特殊槽，未确认）。
- **敌方 AI 移动**：Archer 会移动到射程内攻击（Turn1 从 (10,1) 移动/射击 (10,3) 的 Florina），Brigand/Merc 会主动接近。Boss 不动。
- **15 回合限制**：通关需 ≤15 回合才解锁 7x；游戏 HUD 不显示 Turn 数，需要自己数。当前已完整结束 Turn 1–4，Turn 5 中途。
- **光标世界坐标辅助**：`tools/tmp/where.py` 运行 `fe7game.py status` 后对 `_live.png` 与 `ch7_map_reference.png` 做 16px 步长模板匹配，自动打印 `offset tiles` 和 `world` 坐标（屏幕 tiles + offset）。`cursor-move --dx/--dy` 按世界相对位置移动；镜头滚动时自动修正。
- **地图**：20×14 格（320×224 参考图）；`ch7_map_reference.png`、`ch7_map_grid.png`、`ch7_map_south.png`、`ch7_map_mid.png`、`ch7_castle_zoom.png`、`ch7_river_zoom.png`。Boss 在 (7,10)；北侧到南侧需经 (13,5) 一带的桥，再沿东侧南下；南侧城堡前有另一座桥约 (10–11,9)。

## 第 7 章通关复盘（2026-12-17 22:18，Turn 37）

- **北桥 (13,5) 南面 (13,6) 是 Mountain，不是路**。西侧 (12,6)/(12,7)/(11,6) 也是山；东侧 (14,5)/(15,5)/(16,4) 是 River。以后看到“桥那头走不动”，先用光标读 `status.terrain`，别反复用行动菜单猜。
- **东侧绕行路线（Chapter 7 已验证）**：`(16,3)→(17,3)→(17,4) Bridge→(17,5)→(16,5)→(16,6)→(15,7)→(15,8)→(13,9)→(12,9)→(11,9) Bridge→(10,9) Fort→(9,9)→(7,11)`。
- **Sain 在这条山路/林地上每回合基本只能走 1 格**：从 (16,3) 到 (18,10) 花了约 10 回合。如果地图有外传回合限制，这种绕行等于直接放弃外传；要提前放弃或更早改道。
- **不要用 9 HP 的 Erk 挑战 Heintz**：Erk 对 Heintz 的预测是 Mt5 / Hit51 / Crit0；Heintz 的 Flux 是 Mt7–9 / Hit67–69。Erk 在 (9,10) 的失败支线里被直接击杀；在 (10,9) Fort 也被靠近的 Shaman 击杀。脆皮法师只适合清小兵，Boss 交给高 HP 的近战。
- **Sain 的反击收尾**：Turn 37 Sain 在 (7,11) 对 Heintz 使用 Iron sword，Mt12 / Hit66；第一击 22→10，Boss miss。敌方阶段 Heintz 攻击 miss，Sain 反击 12 点 → HP0。**即使 Sain 只有 13/21 HP，也能吃下一次 Flux（9 点）**，所以血量 13 是安全的出手线。
- **章末存档画面**：`save_menu` 里按 A 选槽位，再按 A 确认；存档后 `saves/gba/FE7.sav` 更新（32768 字节），`PLAY TIME 21:01.33`。之后仍有一段尾声对白，`save_menu` → `dialogue` 循环按 A 即可，不要以为卡住。
- **7x 已错过**：Turn 16 起 15 回合上限已过；Chapter 7 仍可继续打完，只是没有外传。下一章进入 **Chapter 8: Vortex of Strategy — Preparations**。
- **失败反例**：`ch7_26_turn13_start_erk_dead.sav`（Erk 在 (9,10) 被 Heintz 击杀）、`ch7_35_turn18_after_erk_dead2.sav`（Erk 在 (10,9) Fort 被 Shaman 击杀）。两者都可作为“不要这样走”的对照；最终通关使用 `ch7_82_ch8_preparations.sav` 所沿时间线（0 损失）。

---

## Chapter 8 通关补记（2026-12-18 02:11）

- **Chapter 8: Vortex of Strategy — CLEAR**：Defeat enemy，**Turn 43**，8 人存活（Kent 阵亡），PLAY TIME **23:50.15**。
- 最终手：**Erk 的 Fire**（Mt10×2 / Hit98，Boss 无法反击）先在 Turn 41 从 (11,14) 对 (12,15) 的 Boss Yogi 打出 20（HP25→5）；Boss 逃到 (14,17)，Turn 43 Erk 从 (13,16) 再 Fire 收尾（Left 1→0）。
- **Lyn 的 Mani Katti 对 Axereaver Yogi 只有 1×2**（Boss Mt14/Hit23），6 HP 的 Lyn 不能硬拼；**Florina 的 Slim lance 对 Boss 是 0 伤害**。
- 路线要点：桥 (8,14) 不能直接向东，需 **向北** `(8,14)→(8,13)→(9,12)→(10,12)`；Serra 由 `(3,3)→(2,5)→(2,8)` 南下；(1,5) 是 Cliff。
- 真实存档：`saves/gba/FE7.sav`（2026-12-18 02:11:17，32768 B）；副本 `saves/gba/FE7_ch8_clear.sav`；下一章准备画面：`saves/states/ch9_01_preparations.sav`（Chapter 9: A Grim Reunion，目标 Seize gate）。
- 过关时存活：Lyn HP6/20、Sain HP9/22、Florina HP18/18、Wil HP22/22、Dorcas HP30/31、Erk HP1/18、Serra HP7/17、Rath HP3/26；Kent 阵亡（Turn 2 被两名 Cavalier 集火）。
- 相关文件：`reports/chapter8.md`、`reports/chapter8.html`、`screenshots/highlights/chapter8/`（8 图 + highlights.json）、`journal/2026-12-18.md`。
