# 组合增殖型规则研究02：动作语法

2026-12-15。延续[共享状态与反应语法](combinatorial-rule-systems-01.md)与[成熟耦合库](../cases/third-person-action-couplings-02.md)。动作语法是研究K层的一个视角，不是新的活动原型或独立维度。六组公开案例，O为机制或作者自述，H为结构推断，未实测帧数据、玩家体验或商业因果。

## AG01 猎天使魔女：闪避续段
O：[白金官方博客2014访谈](https://www.platinumgames.com/official-blog/article/6421) 第22–24、50–56行，官方攻略作者Saurian Dash谈动作中断与Dodge Offset；[神谷英树2026访谈](https://www.videogameschronicle.com/features/interviews/hideki-kamiyas-clovers-on-the-end-of-discs-capcoms-trust-on-okami-2-and-scalebound-hopes/?pubDate=20260905) 对该机制的回顾。通过特定输入操作将闪避嵌入连招并保留进度，不是任何闪避都自动续段。
H：D6.3局部连招状态跨闪避保留，D3/K规定输入条件；制约关系变为可交织。对照同一敌人和连段，闪避重置/保留，比较玩家何时愿意防御，以及是否产生无代价最优动作。

## AG02 鬼泣系列：实时切换动作集合
O：[Capcom制作人Matt Walker访谈2019-03-08](https://blog.playstation.com/2019/03/08/old-dante-new-tricks-capcom-talks-devil-may-cry-5-out-today-on-ps4/) 系列演化问答：初代挑空与空中连段，2代引入即时武器切换，3代风格，4代实时风格切换、Nero牵引，5代Devil Breakers与V。具体取消窗口参考[社区指南](https://steamcommunity.com/sharedfiles/filedetails/?id=1743588803)，非官方帧表。
H：K由进入战斗前选集合改为局内可切换集合；D3输入与D6时序耦合，D1敌人位置作为连接介质。可达连段图变大而非单纯增加节点。对照同样武器及招式，限制仅在遭遇外切换；比较动作序列和输入负担。

## AG03 只狼：攻防共享目标
O：[Activision机制说明](https://support.activision.com/sekiro/articles/sekiro-shadows-die-twice-game-mechanics)、[官方攻略2019](https://blog.activision.com/it/sekiro/2019-03/Sekiro-Shadows-Die-Twice-Strategies-Surviving-Your-First-Few-Hours-as-the-One-Armed-Wolf)：攻击和成功弹反都可破坏敌方架势，架势破坏提供忍杀机会；识破针对突刺。
H：攻击和防御仍是不同动作，但共享D2目标属性，B01→A05→B01；防御可直接推进进攻目标。不同攻击预兆规定不同适宜反制，防止反制完全通用。对照弹反只免伤而不影响敌方架势，比较攻防节奏及学习动机。

## AG04 怪物猎人世界：变形武器与资源分工
O：[Kiranico世界版盾斧指南](https://mhworld.kiranico.com/en/guide/charge-blade) Sword/Axe mode、phials、Guard Reaction and Guard Point：剑模式机动、防御、积累能量；装瓶后可为斧模式攻击供能；特定攻击动画的防御判定可接派生反击。[MH4U官方手册](https://game.capcom.com/manual/MH4U/en-UK/page-92.html) 为历史同武器近邻，不混用数值及具体动作表。
H：D1武器模式、D6资源跨动作保留、K充能与消耗、特定转换的防御功能。不同动作具有生产、消费、保全角色；不是单纯比较DPS。对照取消能量依赖或取消变形中的防御窗口，分别观察两模式是否仍有使用理由。

## AG05 艾尔登法环：获得反击资格不等于保证安全
O：[Bandai Namco官方战斗指南](https://www.bandainamcoent.com/pt_br/news/elden-ring-introduction-part-4-combat-guide) Guard Counters、Critical Attacks：格挡后可用重攻击键发动防御反击，但敌人后续攻击可能打断；盾牌类别影响格挡、攻击弹开及反击机会；致命攻击另有站位等要求。
H：K资格条件与战术安全分开；D3时机、D5敌人后续招式、D1距离和朝向共同限制有效边。对照反击自动无敌与保留风险，比较玩家判断最后一击的价值。不声称风险越大越好。

## AG06 忍者龙剑传4：让新旧动作系统彼此供给
O：[白金制作人/导演Nakao开发博客2025-10-21](https://www.platinumgames.com/official-blog/article/13995) Yakumo部分第29–39行：团队认为过度华丽会破坏系列精细攻防，保留标准战斗并加入高爆发Bloodraven Form；灭却技补充Bloodbind Gauge，Bloodraven Form造成击败后可利用Blood Essence与Ultimate Guidance形成循环。此为开发者描述的目标，不是平衡实测。
H：新系统通过旧动作结果获得资源，形成节奏切换；不是并列增加一个大招。对照按时间自动补充变身资源，比较旧动作在新系统下的价值。

## 动作语法候选 H
| 局部编号 | 操作 | 规则改变 | 案例 |
|---|---|---|---|
| AG-K01 | 顺序派生 | 前一动作规定后续分支 | 盾斧 |
| AG-K02 | 中断/取消 | 提前退出当前动作并转入另一动作 | 鬼泣社区技术 |
| AG-K03 | 进度保留 | 插入动作而不重置原序列 | 闪避续段 |
| AG-K04 | 集合切换 | 局内切换动作库 | 鬼泣 |
| AG-K05 | 条件赋权 | 事件或状态临时开放动作 | 防御反击、忍杀 |
| AG-K06 | 目标共享 | 不同动作推进同一目标状态 | 只狼 |
| AG-K07 | 功能叠合 | 一个动作同时具备不同功能 | 盾斧Guard Point |
| AG-K08 | 资源接力 | 一类动作生成另一类动作所需资源 | 盾斧、忍龙4 |
| AG-K09 | 情境约束 | 距离、敌人动作、窗口限制实际有效性 | 法环 |
| AG-K10 | 空间状态传递 | 上一动作改变位置以供下一动作利用 | 鬼泣挑空/空连 |

不是正交分类：AG-K06是结果关系，AG-K09是边的约束，AG-K02和03可并存；资源接力与上轮R07重合，保留为动作视角，不重复计数为新规则基元。

## 表达与检验
局部动作图：节点为有实际状态转移的动作，不是按钮或动画文件；边记录触发、可执行条件、被保留/清除状态、输入及容差、资源、风险、位移、反馈。动作可执行不代表实际可命中、值得执行或玩家可理解。区分固定连段、局部可分支、情境反应与自由表达；并非等级或必然进步。理论路径计数不等于有效策略：需要排除循环刷分、同收益支配策略与不可达边。比较相同动作表而不同边规则，测量操作可读性、情境适应、策略分布、学习迁移。尚未实验。下一轮空间语法，再回到状态与资源语法的共用结构。