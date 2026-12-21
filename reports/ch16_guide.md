# 第16章 Whereabouts Unknown（行踪不明）攻略与本线实战经验

> 外部资料仅作策略参考；实际敌情/地形以游戏内只读内存、截图与当回合观察为准。不改 ROM、不用金手指、不预知未来信息。

## 1. 章节信息

- 章节：**Whereabouts Unknown**（Eliwood Tale 第16章；Castle Caelin）
- 胜利条件：**Seize throne（Eliwood 压制王座 (14,1)）**
- 失败条件：**Eliwood / Hector / Lyn 任一死亡**（蓝方/NPC阵亡会触发GAME OVER；绿色Caelin士兵阵亡不触发本关失败）
- Boss：**Bernard**，General Lv1，HP29，Steel Lance，位于王座 (14,1)；用2格射程武器可无反击消耗，Hector Wolf Beil / 高攻单位可收尾
- 我方：本线蓝11（Eliwood、Marcus、Lowen、Rebecca、Bartre、Hector、Oswin、Serra、Guy、Dorcas、Matthew），无Priscilla；绿色NPC **Lyn（槽11，15,26 HP18）**、**Lucius（槽50，16,9 HP18）**、Caelin士兵×3（槽51-53：14,9；15,8；15,9）。**注意：槽50是Lucius，不是Caelin士兵。**
- 外传条件：**至少1名Caelin士兵存活**→解锁The Port of Badon（16x）。本线3名士兵于Turn9-10阵亡，已不满足。
- Raven：敌方Mercenary（Steel Sword，HP25），无Priscilla不能说得；他会攻击Caelin士兵/我军。

## 2. 外部攻略要点与来源

- 初始敌军：8 Knight、13 Archer、1 Fighter(Hammer)、1 Shaman(Flux)、1 Mercenary(Raven)；Boss Bernard(General, Steel Lance)。
- 增援（RPGClassics）：敌方第7回合后左下角2 Cavalier；第8回合后2 Cavalier+中央楼梯1 Shaman；第9回合后2 Cavalier+1 Shaman；第10回合后1 Shaman；第11回合后1 Shaman。IGN概述为 Turn8-10西南角Cavalier×2；Turn9-12西北楼梯Shaman；**击败Boss后停止增援**。
- RPGClassics建议：
  - **主力向北推进，带1-2把2格射程武器（Javelin/Hand axe/Spear）**；
  - **留1-2名强单位在后保护 Merlinus，防西南增援骑兵**；
  - **Caelin士兵在第7回合被解放**，要快速推进或让Lyn组对话；士兵很弱，最好Rescue至少1名；
  - **必须带Priscilla才能说得Raven/Lucius**；本线无Priscilla，不强求；
  - 打Boss最好用2格射程武器（Boss不能反击）或Hector Wolf Beil收尾。
- IGN：Caelin士兵要在城堡内保护；至少1名存活解锁16x；Lucius/士兵的门在第7回合打开。
- 来源：
  - RPGClassics Chapter 16: http://shrines.rpgclassics.com/gba/fe7/ch16_e.shtml
  - IGN Chapter 16: https://www.ign.com/wikis/fire-emblem/Chapter_16:_Whereabouts_Unknown
  - Fire Emblem Wiki: https://fireemblemwiki.org/wiki/Whereabouts_Unknown
  - Fire Emblem Fandom: https://fireemblem.fandom.com/wiki/Whereabouts_Unknown

## 3. 本线实战经验（ch16-restart-06…08：8次章首尝试+本次第9次）

### 3.1 已经稳定复现的 Turn1–Turn8 路线

- Turn1：Eliwood 11,25→10,27 Wait；Lowen 10,26→11,22 Iron sword 攻11,21红（HP→9，EXP67）；End→长Raven/Lucius剧情；敌阶段Lowen被Lahus Iron lance打HP31→28；Serra HP19→9；Eliwood HP18→11；红24。
- Turn2：Serra 9,27 Heal Eliwood（HP11→18，EXP27）；Bartre 12,26 Hand axe 打10,26红17（未中，HP31→24，EXP60）；Eliwood 10,27 Rapier 打10,26红17（HP22→13，EXP24）；End→Serra HP9 EXP28；Eliwood HP18 EXP25；红24。
- Turn3：Bartre 12,26 Hand axe 杀10,26红17 HP13（EXP60→97）；Eliwood 10,27→10,26 Rapier 打10,25红18 HP22→14（EXP37）；Guy 11,27→11,25 Killing edge 杀10,25红18（升Lv6 HP23 EXP1；红24→22）；**Serra 9,27 Item→Vulnerary→Use HP9→19**（EXP28；Vulnerary耗尽）；End→Eliwood HP18→11 EXP38；Lowen HP28 EXP93；红22。
- Turn4：Guy 10,25 Killing edge 杀10,24红7（EXP1→40；红22→21）；Serra 9,27→10,27 Heal Eliwood（HP11→18，EXP28→39；**Heal杖损坏**）；End→Eliwood被Shortbow打HP18（EXP39）；红21。
- Turn5：Guy 10,25 Killing edge 杀10,24红11（EXP40→72；红21→20）；End→无敌方战斗。
- Turn6：原地待机；End→敌阶段Eliwood被Ironbow打HP18；长魔法教学（约160s）；Turn7。
- Turn7：Eliwood 10,26→11,24 Rapier 打10,24红6 HP21→13（EXP52）；End→Lowen HP28 EXP95；Eliwood HP18→11 EXP53；红22。
- Turn8：**Guy 10,25→12,27绝对后方Wait；Eliwood 11,24→11,27 Wait；Lowen 11,22→11,25 Rescue Rebecca并Wait（携Rebecca）**；Bartre12,26 HP24；Dorcas13,27 HP34留位；End→敌阶段Serra HP19→8 EXP41；Lowen HP28→24 EXP97（携Rebecca17）；Marcus HP33→30 EXP24；Oswin HP32 EXP66；Eliwood HP18→11 EXP53；Guy12,27 HP23未受伤；红增援至25；绿4（Lyn+Lucius+3士兵）全活。**Turn9起点**：Eliwood11,27 HP11；Lowen11,25 HP24携Rebecca；Bartre12,26 HP24；Guy12,27 HP23；Serra10,27 HP8；Dorcas13,27 HP34；Oswin7,27 HP32；Marcus8,26 HP30；Hector14,26 HP22；Matthew15,27 HP18；红25（Boss14,1；红21=Ironlance骑兵10,26 HP19；红6 10,25；红19 10,24；红20 11,23；红23 11,24；红5 6,27；红7 7,26；等）。

### 3.2 Turn9关键结论

- Eliwood必须离开11,27：**Eliwood11,27→14,27** 可存活（restart-07/08验证）；Guy12,27 HP23安全（restart-05/07/08验证）；Lowen携Rebecca→11,26 HP24可撑住（验证）。
- **红21是Ironlance骑兵，不是弓手**：Bartre12,26 Hand axe先打红21 HP19→5（升Lv5 HP24/32 EXP7；7x2? dmg14），然后**Dorcas13,27→10,27 Steel axe击杀红21 HP5→0**（EXP10→37）是成功组合；Oswin杀7,26红7；Marcus→6,26杀6,27红5。
- Serra HP8：放13,26会被Ironbow dmg10一击杀（restart-07/08均阵亡）；放10,27留原地会被红21骑兵+弓集火；她没有Vulnerary余量（Turn3用掉）、Heal已坏。**无解则按用户授权接受Serra牺牲**；若要保她，需把她放到弓手绝对打不到处/由人携带（未验证可行位置）。
- 若Turn9零阵亡失败，restart-08经验：Turn9 Serra阵亡后接受，Turn10 Dorcas HP14在8,27被Ironbow集火阵亡（HP14→0，死前“I'm sorry, Natalie...”）；此后战线仍可推进，但慢性失血。

### 3.3 地图与北进路线（最重要教训）

- **中央楼梯x12不是通往王座的完整路线**：x12从y27→26→25→24→23→22→…→15都可走；但**y13–12在x7–15是一整排墙**（x12/x13/x14/x11/x10等均Wall）；北侧通道只有**左侧楼梯**。
- **正确路线**：底层沿 y14/y15 向左走到 x0–3；**在x2,x14→x2,x13→x2,x12（Brace/Stairs）上楼到x2,x11**；上层y11是横向走廊，可向右走到x8–11；**x9–11,y10–9为继续向北的开口**（x12–14,y10是墙）；之后向Boss(14,1)推进。
- 左侧楼梯附近：红2 (2,17) HP23 Steelbow在Turn24仍威协；红5 (3,9) HP18、红11 (3,8) HP17、红17 (4,9) HP18（Ironbow/ar弓）在左上区域；红22 (1,10) HP22 Flux（会反击射程2）；红13初始在5,21附近，后为Ironbow弓手。
- **Lowen/Rebecca在Turn23被放到(3,11)是致命错误**：那里正处Steelbow/弓手射程；Lowen HP7被集火阵亡，Rebecca被放下后HP8再被Flux反击阵亡。正确做法：Lowen HP7应留在8,15/后方（或远离弓手的位置），直到有把握清掉红2/红5/红11/红17；不要带Rebecca进入3,11。
- 其余低HP/无武器：Guy（Killing edge Turn5后损坏，此后无武器）、Matthew（被Ironbow打至HP2）、Bartre HP9、Serra/Dorcas已亡；没有治疗/回复，靠Eliwood的Vulnerary（Turn10/18用掉2瓶，Turn20最后1瓶也耗尽）。**新尝试要保留至少1瓶Vulnerary或早用治疗，不要浪费Eliwood行动去误触Support对话**（Turn14误触Support消耗Eliwood行动，少一次回血）。
- 增援：Turn8–10西南Cavalier（原红5/红7/红21等）在Turn9大量出现；Turn9–12西北Shaman（Flux）出现在楼梯附近；本线红9/红12/红13/红1/红22等即这些增援/初始弓手。**击败Boss后增援停止**，所以尽快斩首Boss是正道，而非清光所有增援。

### 3.4 操作/菜单教训

- x2,y13是**Brace/Stairs**；Hector从6,14直走2,13不可达（mov5且3,14需绕/距离），但**2,14→2,11**可达（上楼梯3格）。
- 菜单常在“Item/Trade/Wait”或“Support/Item/Trade/Wait”间变化：Hector和Lowen相邻时Eliwood会多出Support；**按A前必读OCR菜单**，不要连按A；按错Select/Unit List用B退出。
- 读到死亡后若使用时间魔法：当前尝试ch16-restart-08按新规5次可用，用了1次回Turn23起点（`rtm-ch16-01`），剩余4；**章首重试会刷新为5次**。
- 0阵亡严格约束下，8次尝试全部失败；用户2026-12-21新授权：第9次尝试起**接受必要牺牲**，且每次从章首重试刷新时间魔法可用次数（5次）。新尝试（restart-09）目标：完成第16章（不要求16x，因为Caelin士兵已全灭的历史经验；实际仍可顺其自然）。

## 4. 新尝试（ch16-restart-09）计划

1. **Turn1–8**：照3.1可靠路线；Guy撤12,27、Lowen Rescue Rebecca；不浪费Eliwood的Vulnerary/行动。
2. **Turn9**：Eliwood→14,27；Guy留12,27；Lowen→11,26携Rebecca；Bartre+**Dorcas(10,27)杀红21**；Oswin杀红7；Marcus杀红5；Serra可接受牺牲（或尝试放更安全位置由携带保护）。
3. **Turn10起尽早向左路楼梯推进**：不要像restart-08那样在右下缠斗到Turn22；Turn10–12用Hector/Lowen/Eliwood/Oswin/Marcus为主力沿y14–15向左；注意红2 Steelbow(2,17)与左上弓手群；Lowen/Rebecca必须远离3,11等射程格。
4. **Lowen HP7/Rebecca**：不要带进(3,11)；等Hector/主力清掉或压制弓手后再上楼；若危险可让Lowen留后排/救援。
5. **Boss**：用2格射程消耗（Bartre Hand axe、Rebecca Iron bow、Marcus/Oswin Javelin若有、Hector Wolf Beil仅1格），最后由Hector/主力收尾；Eliwood必须活着到 (14,1) Seize。
6. **时间魔法**：restart-09新尝试刷新5次可用；如关键角色阵亡可回档最近检查点；若真失败可按授权再评估是否章首重试。
7. **资源**：Turn1–9尽量保留Eliwood Vulnerary（不要误触其他菜单）；若Serra存活，Turn3 Vulnerary后She无回复；Heal Turn4损坏。可考虑让Eliwood的Vulnerary留给Eliwood自保，或转给关键角色。

## 5. 本线新增侦察（2026-12-21 Turn27起点，ch16-restart-09）

- **L/R键可把光标跳到下一/上一名我方单位**（定位用；OCR常把Marcus识成Morcus，可按HP20/33或位置识别）。
- 左侧楼梯x2–3,y13(Brace) → y11上层走廊；走廊y11从x2一直向东延伸到x16（实测x9–16,y11均Floor）。
- 西侧“宝箱房”（x3–7,y7–9，内有宝箱、红5/6/7/11等）被墙包围：y10在x3/x6/x7/x8/x9?/x12/x13/x15/x16多为墙；入口/出口主要在x9–11,y9–8（实测9,8/9,9/10,9/11,9 Floor；9,6/10,6/11,6墙；8,7/8,9墙）以及房间内的Stairs(3,8/3,9/5,8等)。**不要贸然让Eliwood进6,11**：红5(3,9,Flux,HP7)可移动到6,9用Flux打6,11(dmg12)。
- **东侧新通路（重要）**：y11走廊向东到**14,11**；**x14,y10为Floor**（x12,10/x13,10/x15,10/x16,10为Wall）；从14,10向上可探到14,9/14,8/14,7/14,6?/14,5 Floor；14,4为红16(HP19)，14,3/13,3 Floor；13,2为红14(HP20)，15,2红15(HP19)，14,1 Boss Bernard HP29；15,4/14,5/15,5/16,5/16,8/16,9(Lucius)等也有通路。东侧路线可绕开红5/6/7/11/8的正面堵口，直达王座区（需处理红16/红14/红15/Boss等）。
- 当前Turn27起点：Eliwood2,11；Marcus9,7 HP20 EXP88；Hector4,14；Lowen8,15携Rebecca；Guy7,15 HP11；Oswin10,16；Matthew10,18 HP3；Bartre11,19 HP9；红13。下一步优先走东侧14,11→14,10→北侧路线；Lowen可携带Rebecca到东侧后Drop，用Iron bow打Boss（2格射程）；Hector需跟进作肉盾/收尾。

## 6. 路线重要更正（2026-12-21 Turn31-33实测）

- **2,13的“Brace/Stairs”格不可作为落脚/通行**（Hector/Lowen多次尝试向上都失败）。
- 从左侧楼梯下(2,14)上到y11走廊，正确走法是**x1列**：**(2,14)→(1,14)→(1,13)→(1,12)→(1,11)→(2,11)**（Eliwood、Hector均实测成功）。
- Lowen“不能上楼”不是携带问题：携带Rebecca时也是尝试2,13失败；Drop Rebecca后走x1列同样可行（Rebecca1,14→1,12→1,11；Hector2,14→1,13→1,12；Lowen2,15→2,14→1,13）。
- Turn33起点列队：Eliwood2,11；Rebecca1,11(HP4)；Hector1,12(HP22)；Lowen1,13(HP19)；Marcus12,11(HP17)。红2 2,17 Steelbow HP17持续射Lowen；红14 14,5 HP20 Javelin在东北；红5 3,9 HP7 Flux、红6 4,9、红7 3,8、红11 4,8 Flux、红8 9,5仍堵西侧。

## 7. Turn34-35：Rebecca 射杀红5 Flux 但阵亡；红方剩11

- **Turn34**：Lowen6,11→5,11；**Rebecca (1,11→6,11) 用 Iron bow 攻击红5 (6,9 HP7 Flux)**：预报 Hit 66%/97%（界面数值因显示不同）；实际命中，伤害10/11，**击杀红5**（EXP9→49，红方12）。Hector1,12→4,11（无Attack选项：Hector无手斧，无法2格攻击）。
- **敌方阶段**：红7 (3,8→6,9 HP18 Flux) 对Rebecca (6,11 HP4) 施Flux → **Rebecca阵亡（HP0 EXP89 flags05）**；Lowen (5,11 HP19) 被Flux攻击存活（EXP1）；红6 (3,9 HP18) 也死亡。**红方11**（红5、红6死；红7 6,9 HP18 Flux；红11 5,9 HP17 Flux；红8 9,5 HP18；红14 14,5 HP20；红16 14,4 HP19；红15 15,2 HP19；Boss14,1 HP29；红2 2,17 Steelbow HP17）。
- **Turn35起点ch16_250**：蓝8：Eliwood2,11 HP8 EXP57；Marcus14,9 HP17 EXP90；Lowen5,11 Lv12 HP19 EXP1；Hector4,11 HP22 EXP51；Bartre11,19 HP9；Oswin10,16 HP32；Guy4,15 HP11；Matthew10,18 HP3；**Rebecca、Serra、Dorcas阵亡**。时间魔法3/5、剩余2。
- **注意**：红7/红11 Flux仍堵走廊（5,11/6,11在射程）；Lowen无武器仅Wait，Hector无手斧；Rebecca已死，Boss远程消耗需靠Bartre Hand axe/Oswin/低HP角色；若需挽回Rebecca可考虑用剩余时间魔法回Turn34起点ch16_248，但会复活红5/红6，目前按必要牺牲授权继续。

## 8. Turn35-38：Lowen 阵亡；Oswin 有 Thunder、Marcus 有 Hammer/Door key（重要）

- **Turn35**：Marcus14,9→14,7；**Oswin10,16→7,15**，查看物品：Iron lance33、**Thunder35（射程1-2魔法！）**；Marcus物品：Silver lance19、Steel lance、Secret book、**Door key**、**Hammer20（对重甲特效，Boss General可用）**；Guy4,15→2,14。End：Marcus HP14 EXP91；Hector HP22 EXP52；Lowen HP11；红7→4,9、红11→5,9。
- **Turn36**：Lowen5,11→6,11；Oswin7,15→3,15；Guy2,14→1,11。End：Oswin HP29 EXP41（红2 Steelbow）；Lowen HP3 EXP3、Hector HP11 EXP53（Flux）；红7→6,9、红11→4,9。
- **Turn37**：Lowen6,11→7,11；Hector4,11→5,11；Guy1,11→3,11；Oswin3,15→1,13；Marcus14,7→13,11。End：**红11(4,9→7,9 HP17 Flux)击杀Lowen(7,11 HP3)→Lowen阵亡（EXP3，对白“A knight of Pherae... must never falter..”）**；Hector HP11 EXP54；红7→5,9、红11→7,9。
- **Turn38起点ch16_256**：蓝7：Eliwood2,11 HP8 EXP57；Marcus13,11 HP14 EXP92；Hector5,11 HP11 EXP54；Oswin1,13 HP29 EXP41；Guy3,11 HP11 EXP74；Bartre11,19 HP9；Matthew10,18 HP3；**Lowen、Rebecca、Serra、Dorcas阵亡**。红11：Boss14,1 HP29；红2 3,17 HP17；红3 3,2 HP20；红7 5,9 HP18；红8 9,5 HP18；红10 1,23 HP16；红11 7,9 HP17；红13 5,21 HP19；红14 14,5 HP20；红15 15,2 HP19；红16 14,4 HP19。
- **Turn38注意**：Hector5,11 HP11在红7(5,9)Flux射程2内（会死）；应挪到4,11/3,11/2,11或更远。Oswin Thunder可从5,11/6,11打5,9/6,9/7,9；Oswin1,13→1,12→1,11→2,11→3,11→4,11→5,11（mov4，2回合）。Marcus Hammer可用于Boss重甲；但14,5红14 Javelin挡路。
- **选择**：本尝试剩余2次时间魔法；可考虑回Turn34起点ch16_248（复活Lowen/Rebecca及红5/红6）或继续用剩余人手收尾。

## 9. Turn38 第一次 Hector 阵亡 GAME OVER → 第4次时间魔法回Turn38重做 → Turn39起点（时间魔法已用4/5、剩1）

- **失败经过**：Turn38第一次：Hector5,11→4,11；Eliwood2,11→0,11；Oswin→2,11；End→红7(5,9→4,9 HP18 Flux)对Hector(4,11 HP11)施Flux dmg11→HP0；死亡对白“No! Not here! Not now. Forgive me, Eliwood. Tell my brother...” → Hector为领主，**GAME OVER**。
- **教训**：算安全必须按 **敌方移动后+射程2**；红7/红11是Flux Shaman，可移1-2格再施法。Hector4,11看似离红7(5,9)距离3安全，但红7移到4,9后距离2即命中；Hector HP11被dmg11秒杀。
- **回档**：用本尝试第4次正式时间魔法`rtm-ch16-09-04`读回Turn38起点ch16_256（已用4/5、剩1；历史全局23保留）。GAME OVER后的ch16_258_t39存档无效，勿用。
- **重做Turn38**：Hector5,11→**1,12**（x1列上端，离红7≥7格）；Eliwood2,11→**1,14**；Guy3,11→**1,11**；Oswin1,13不动。End→红7 5,9→**3,9 HP18**；红11 7,9→**3,8 HP17**；无敌方攻击、无人阵亡。
- **Turn39起点ch16_260_t39_restart09_redo.sav**：蓝7：Eliwood1,14 HP8 EXP57；Hector1,12 HP11 EXP54；Oswin1,13 HP29 EXP41；Guy1,11 HP11 EXP74；Marcus13,11 HP14 EXP92（Hammer/Door key）；Bartre11,19 HP9；Matthew10,18 HP3；Lowen/Rebecca/Serra/Dorcas阵亡。红11：Boss14,1 HP29；红2 3,17 HP17；红3 3,2 HP20；红7 3,9 HP18；红8 9,5 HP18；红10 1,23 HP16；红11 3,8 HP17；红13 5,21 HP19；红14 14,5 HP20；红15 15,2 HP19；红16 14,4 HP19。
- **Turn39紧急**：红7 3,9/红11 3,8已逼近；它们移动+射程2覆盖x1列上端(1,11~7,11)。Hector1,12、Guy1,11 HP11都在危险区；Oswin Thunder被困在1,13（Guy/Hector/Eliwood在x1单行道堵住，足系不能穿盟友）；需立刻安排后撤/换位，不能再丢领主。

## 10. Turn39 第一次 Eliwood 下移1格至1,15 → 被红2 Steelbow杀 GAME OVER；用最后第5次时间魔法回Turn39；Turn40起点（时间魔法5/5已用完，剩0）

- **失败经过**：Turn39第一次只把Eliwood1,14→1,15、Oswin1,13→1,14；End→红2(3,17→1,17 HP17 Steelbow)射Eliwood1,15，dmg8→HP0（对白“Mother...Father. Please...forgive me..”）→**Eliwood领主阵亡→GAME OVER**。
- **教训**：**Eliwood1,14本来安全，别乱动！** 红2(3,17)是 **mov2+射程2=威胁半径4**：1,14距离5安全；1,15距离4、2,14距离4、2,15距离3都会被红2移动后射击。红7(3,9)/红11(3,8)威胁不到x1列（墙阻隔），别把HP11角色送到3,11/4,11/5,11/6,11/7,11。
- **回档**：用本尝试第5次（最后）时间魔法`rtm-ch16-09-05`回Turn39起点ch16_260（**已用5/5、剩余0**；历史全局23保留）。GAME OVER后的ch16_262_t40无效，勿用。
- **重做Turn39**：全队原地不动，End→无人被攻击，进入**Turn40起点ch16_264_t40_restart09.sav**：蓝7（Eliwood1,14 HP8；Hector1,12 HP11；Oswin1,13 HP29；Guy1,11 HP11；Marcus13,11 HP14；Bartre11,19 HP9；Matthew10,18 HP3；Lowen/Rebecca/Serra/Dorcas亡）；红11（红7 3,9 HP18 Flux；红11 3,8 HP17 Flux；红8 9,5 HP18；红2 3,17 HP17；Boss14,1 HP29；红14 14,5 HP20；红16 14,4 HP19；红15 15,2 HP19等）。
- **Turn40**：无时间魔法可用；x1列单行道：Guy1,11→Hector1,12→Oswin1,13→Eliwood1,14；Oswin Thunder需站3,11打3,9红7（dist2），但Guy/Hector挡路，需谨慎换位/绕行；务必按“敌方移动+射程”算安全位，不能再丢Hector/Eliwood。

## 11. Turn40-47：Guy HP1反复幸存；Oswin不能用Thunder；Bartre被红13打至HP3；Matthew阵亡（永久损失第5人）；Turn47起点ch16_278（蓝6红11，时间魔法0）

- **关键纠正**：Oswin虽携带Thunder35，但到3,11面对红7(3,9)时**菜单没有Attack**——Oswin（重甲）**不能使用魔法**，Thunder是不可用物品。此前把Oswin当Thunder法师的计划无效！Hector只有Wolf Beil13+Vulnerary（可自疗）；Bartre有Iron axe32+Hand axe12（唯一可用远程）。
- **Turn40-41**：Guy1,11→2,11；Hector1,12→1,11；Oswin1,13→1,12；Hector→1,10；Guy→3,11作诱饵。End：红7 Flux打Guy HP11→1（幸存）。
- **Turn42**：Guy3,11→4,11(HP1)；Oswin1,12→3,11（无Attack）。End：红7攻Guy HP1仍未死(EXP76)；红11攻Oswin HP29→24；红7→4,9、红11→3,9。
- **Turn43**：Eliwood1,14→2,11（安全，x1列腾空）；End：Guy HP1幸存(EXP77)、Oswin→19(EXP43)。
- **Turn44**：Bartre误按Down从11,19→8,21（原意8,17），Wait；End：Guy HP1幸存(EXP78)、Oswin→14(EXP44)；红13 Ironbow射Bartre HP9→3。
- **Turn45**：Bartre8,21→11,19(HP3)；End：红13射杀**Matthew(10,18 HP3→0，对白“Leila....”)**；Oswin→9(EXP45)；Guy HP1(EXP79)。
- **Turn46**：Eliwood2,11→1,11；Oswin3,11→2,11(HP9)；Bartre11,19→12,22(HP3，距红13 8格安全)；End：Guy HP1又幸存(EXP80)。
- **Turn47起点ch16_278_t47_restart09.sav**：蓝6：Eliwood1,11 HP8；Hector1,10 HP11；Oswin2,11 HP9；Guy4,11 HP1；Marcus13,11 HP14；Bartre12,22 HP3；**Matthew、Lowen、Rebecca、Serra、Dorcas阵亡**。红11：Boss14,1 HP29；红2 3,17 HP17；红3 3,2 HP20；红7 4,9 HP18 Flux；红8 9,5 HP18；红10 1,23 HP16；红11 3,9 HP17 Flux；红13 8,18 HP19 Ironbow；红14 14,5 HP20；红15 15,2 HP19；红16 14,4 HP19。
- **Turn47注意**：Guy4,11 HP1在红7射程2内；x1列1,11 Eliwood、2,11 Oswin、3,11空、4,11 Guy；Hector1,10 HP11可用Vulnerary自疗；Bartre12,22 HP3需再调向x1（红13 8,18 Ironbow威胁大）；时间魔法已5/5用尽。

## 12. restart-10 章首重试启动（第11次章首尝试；Turn1起点，蓝11全活，时间魔法刷新5/5）

- **原因**：restart-09到Turn47为蓝6残阵（Eliwood1,11 HP8；Hector1,10 HP11；Oswin2,11 HP9；Guy4,11 HP1；Marcus13,11 HP14；Bartre12,22 HP3；Matthew/Lowen/Rebecca/Serra/Dorcas阵亡5人）对红11，时间魔法5/5已用尽；Oswin不能使用Thunder（到3,11菜单无Attack），唯一远程Bartre HP3且远，红7(4,9 Flux)/红11(3,9 Flux)守走廊口无法杀，Guy/Oswin濒死；判断无法收尾→按用户“每次章首重试刷新时间魔法可用次数”规则主动章首重试restart-10。
- **新尝试**：读取Turn1起点ch16_169_t1_restart09.sav另存ch16_279_t1_restart10.sav；蓝11全活全满；红25；**时间魔法刷新5/5（已用0、剩5）**；历史formal_total=23保留；restart-09的5条永久损失移入historical_failed_attempt_losses(voided_by restart-ch16-10)，不计入当前线最终损失。
- **重打要点（血泪教训）**：
  1. 左侧上楼走 **x1列** (2,14→1,14→1,13→1,12→1,11→2,11)；2,13 Brace不可走。
  2. **Eliwood别下到1,15/2,14**：红2(3,17) Steelbow mov2+射程2=威胁半径4；1,14安全（距5）。
  3. **Oswin不能使用Thunder**（Thunder是其不可用物品）；Hector只有Wolf Beil13+Vulnerary；Marcus Silver lance19/Steel lance/Hammer/Door key；Bartre Iron axe32+Hand axe12；Rebecca Iron bow+可能有Vulnerary。
  4. 红5(3,9 Flux HP7)可被Rebecca从6,11 Iron bow击杀但会暴露给红7/红11 Flux；需先/同时处理Flux或用Vulnerary/肉盾保护。
  5. 红7/红11 Flux按“移动+射程2”算威胁；别把HP11放3,11/4,11/5,11/6,11/7,11；x1列相对安全。
  6. 别让Lowen停7,11被红11杀；别让Hector停4,11被红7 Flux杀；别让Rebecca停6,11后挨Flux死（她死导致没弓）。

