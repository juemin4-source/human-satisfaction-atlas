# 王道第三人称动作游戏成熟耦合库 V0.2

2026-12-15。继承[三张关联表](third-person-action-design-tables-01.md)原16条记录，按原表顺序建立本文件局部ID C01–C16，原文不改。新增24条 C17–C40，包含对马岛之魂、漫威蜘蛛侠2、地平线西之绝境三个补样。共40条案例记录，不等于40种唯一边或40种已验证创新。采用[21+4原型](../research/cross-carrier-activity-archetypes-01.md)、[六维V2.0](../research/six-dimensional-framework-v2.md)、[十类候选关系](../research/core-behavior-combinations.md)。原记录中含多边链与同边变体，保留；本次不填充19字段。活动原型的标注、关系类别、创新变量、反事实均为H；链接支持现有机制，不支持创新因果。未试玩、未测商业效果。

## C01–C16 原表继承
| ID | 游戏 | 边 | 传递介质 | 机制与反事实候选 | 风险 |
|---|---|---|---|---|---|
| C01 | 鬼泣5 | B03→A05 | 武器/招式组合→执行动作与连段路线 | 切换让不同攻击的用途衔接；移除切换后检验动作选择 | 招式差异可辨识、操作成本 |
| C02 | 鬼泣5 | A05→A13 | 操作反馈→玩家掌握 | 同一招式能否迁移到不同敌人/情境 | 区分玩家学习和解锁数值 |
| C03 | 怪猎世界 | B01→A07 | 攻击部位/完成狩猎→素材 | 部位选择改变附加奖励；对照仅按胜负发放 | 素材价值是否诱导单一最优部位 |
| C04 | 怪猎世界 | A07→A09→B03→A05 | 素材→制作装备→配置→攻击方式 | 不同武器动作与限制形成不同狩猎方式 | 避免仅数值升级、资产成本 |
| C05 | 战神 | B02→B01 | 伙伴指令及控制效果→主角跟进机会 | 伙伴箭矢或近战支援制造窗口；不假定不可替代的多人协作 | 配合是否等同自动伤害 |
| C06 | 战神 | A07→B03→A05 | 装备及符文→能力配置→战斗动作 | 新符文攻击改变行动选择 | 冷却技能是否挤占基本攻防 |
| C07 | 只狼 | A03/A04→A05→B01 | 观察敌招及推断→弹反→架势变化 | 架势与生命状态影响后续交锋；对照只保留扣血 | 时机反馈是否可学 |
| C08 | 只狼 | A05→A13→A05 | 失败及反馈→玩家学习→后续执行 | 同一敌人重复交锋可检验真实学习 | 失败成本、反馈清晰 |
| C09 | 旷野之息 | A02→A04→A21 | 发现环境属性→试验→改变可行动条件 | 同一物理规则用于多种局部解法 | 系统交互的可预测性 |
| C10 | 旷野之息 | A21→B01/A06 | 改变物体状态及环境→战斗/通行机会 | 同一能力影响两类活动 | 能力是否沦为专用钥匙 |
| C11 | 艾尔登法环 | A02→A07→B03 | 探索→取得装备与技能→构筑 | 偏离路线可获得后续战斗选项 | 奖励是否形成强制路线 |
| C12 | 艾尔登法环 | B03→A05/B01 | 武器战技与配置→执行/对抗方案 | 装备不只加数值，也改变攻击方式 | 构筑数量与动作制作成本 |
| C13 | 尼尔 | B03→A05 | 武器组合、芯片和Pod→动作及战斗条件 | 武器套组切换改变连段；芯片另改变参数 | 复杂度与输入门槛 |
| C14 | 尼尔 | A07/B03→A19 | 武器升级→解锁武器故事 | 成长作为叙事揭示条件，不把文字当战斗收益 | 内容成本、叙事动机 |
| C15 | 原神 | B03→B01 | 队伍配置→元素附着/反应→战斗 | 前一角色的行动改变下一角色的有效行动；不等于真人协作 | 元素系统解释成本 |
| C16 | 原神 | A02→A07→B03 | 探索→奖励与资源→角色培养配置 | 探索所得支持构筑；不假定所有探索均直接产生角色 | 避免资源循环变成纯重复劳动 |

## C17–C40 新记录
| ID | 主题 | 边 | 游戏 | 既有机制及介质 | 关系 | 创新变量H | 断边/最小对照H | 机制来源 |
|---|---|---|---|---|---|---|---|---|
| C17 | 战斗 | A05→A05 | 艾尔登法环 | 防御成功→可发动防御反击 | 生成、制约 | D3/K：转换条件、动作承诺 | 若反击无需防御，防御的主动价值是否下降 | [资料](https://www.bandainamcoent.com/pt_br/news/elden-ring-introduction-part-4-combat-guide) |
| C18 | 战斗 | B01→B01 | 只狼 | 敌人生命降低→架势恢复减慢→持续施压更有效 | 反馈、制约 | D1/K：多状态依赖 | 固定架势恢复速度，观察战斗路径 | [资料](https://support.activision.com/fi/sekiro/articles/sekiro-shadows-die-twice-game-mechanics) |
| C19 | 战斗 | A03→A05 | 只狼 | 识别突刺→采用识破动作 | 信息 | D5/K：预兆与反制对应 | 若任意反制都有效，辨认价值是否下降 | [资料](https://blog.activision.com/it/sekiro/2019-03/Sekiro-Shadows-Die-Twice-Strategies-Surviving-Your-First-Few-Hours-as-the-One-Armed-Wolf) |
| C20 | 战斗 | A05→B01 | 战神2018 | 徒手攻击积累怒气→爆发状态可用 | 供给、反馈 | D6/K：积累与消耗规则 | 按时间自动补充怒气，比较普通攻击策略 | [资料](https://blog.playstation.com/2018/05/16/16-tips-to-conquer-the-give-me-god-of-war-difficulty-mode/) |
| C21 | 战斗 | A05→B01 | 艾尔登法环 | 失衡伤害积累→失衡→致命攻击机会 | 生成 | D2/D6：阶段阈值与窗口 | 改为纯生命伤害，对比重击选择 | [资料](https://www.bandainamcoent.com/pt_br/news/elden-ring-introduction-part-4-combat-guide) |
| C22 | 战斗 | B01→A05 | 战神2018 | 打断或眩晕→后续攻击窗口 | 生成、反馈 | D3/D6：窗口时长与动作选择 | 去掉打断效果，保留伤害 | [资料](https://blog.playstation.com/2018/05/16/16-tips-to-conquer-the-give-me-god-of-war-difficulty-mode/) |
| C23 | 探索 | A03→A06 | 旷野之息 | 登高观察→发现远方目的地→规划行进 | 信息 | D5：观察范围与线索精度 | 直接显示所有坐标，比较登高行为 | [资料](https://zelda.nintendo.com/features/) |
| C24 | 探索 | A03→A03/A06 | 怪物猎人：世界 | 搜集足迹→导虫记忆并引向更多痕迹→追踪 | 信息、反馈 | D5：逐步揭露与信息保留 | 移除追踪，仅给固定地图标点 | [资料](https://us-store.captown.capcom.com/products/1020017-us) |
| C25 | 探索 | A07→A03 | 艾尔登法环 | 取得地图碎片→地图信息与引导可见 | 供给、信息 | D5：地图揭露条件 | 地图预先完整，比较碎片搜寻价值 | [资料](https://www.bandainamcoent.com/es_mx/news/elden-ring-introduction-part-3-gameplay-overview) |
| C26 | 探索 | A03→A06 | 对马岛之魂 | 追踪目标→风向提示→保持在场景中导航 | 信息 | D5：信息呈现媒介 | 同路线使用小地图箭头，比较注意力 | [资料](https://blog.playstation.com/2020/05/29/ghost-of-tsushima-your-questions-answered/) |
| C27 | 探索 | A05→A06 | 只狼 | 钩绳操作→跨越高差与通行 | 生成 | D3/K：移动动作与可达地形 | 改为固定点传送，比较操作及路径 | [资料](https://blog.activision.com/sekiro/archives/sekiro-shadows-die-twice-launching-on-march-22-2019) |
| C28 | 探索 | A05→A06 | 漫威蜘蛛侠2 | 翼装滑翔与风洞→更快横穿城市 | 生成、互补（环境非主体） | D1/D3：环境条件与移动方式 | 移除风洞加速，比较路径选择 | [资料](https://blog.playstation.com/2023/07/20/marvels-spider-man-2-new-story-trailer/) |
| C29 | 成长 | A07→B01 | 艾尔登法环 | 探索取得黄金种子→增加圣杯瓶使用次数→战斗容错 | 供给 | D1/D6：跨遭遇补给预算 | 给等量伤害加成而非补给，比较策略 | [资料](https://www.bandainamcoent.com/es_mx/news/elden-ring-introduction-part-3-gameplay-overview) |
| C30 | 成长 | A07→A09 | 旷野之息 | 采集不同食材→可制作料理 | 转化 | D1/K：材料属性与配方 | 所有食材通用，比较寻找特定材料的意义 | [资料](https://zelda.nintendo.com/features/) |
| C31 | 成长 | A09→B01 | 旷野之息 | 料理提供恢复或属性增益→改变下一场战斗条件 | 供给 | D2/D6：增益类型与持续时间 | 只保留恢复效果，比较战前准备 | [资料](https://zelda.nintendo.com/features/) |
| C32 | 成长 | A07→A05 | 鬼泣5 | 红魂用于购买招式/技能→扩大动作选择 | 供给、生成 | D3/K：技能解锁对象及成本 | 等成本仅提高伤害，比较动作多样性 | [资料](https://blog.playstation.com/2019/03/14/devil-may-cry-5-tips-for-demon-slaying-success/) |
| C33 | 成长 | A07→B03/A05 | 只狼 | 取得一定数量忍具→解锁忍具招式学习条件 | 生成 | D1/K：集合门槛及解锁规则 | 用单一等级门槛替代工具组合条件 | [资料](https://blog.activision.com/it/sekiro/2019-03/Sekiro-Shadows-Die-Twice-Strategies-Surviving-Your-First-Few-Hours-as-the-One-Armed-Wolf) |
| C34 | 成长 | A07→B01→A07 | 鬼泣5 | Dr. Faust消耗红魂→战斗表现可能赚取更多红魂 | 制约、反馈 | K：风险收益与资源可逆性 | 改用独立法力，比较资源取舍 | [资料](https://blog.playstation.com/2019/03/08/old-dante-new-tricks-capcom-talks-devil-may-cry-5-out-today-on-ps4/) |
| C35 | 跨系统 | A03→A04/B01 | 地平线：西之绝境 | 扫描机器→识别弱点与部件→选择策略 | 信息 | D5：信息粒度与识别成本 | 全部弱点直接可见，比较扫描价值 | [资料](https://www.playstation.com/en-us/games/horizon-forbidden-west/) |
| C36 | 跨系统 | B01→A07 | 地平线：西之绝境 | 战斗中拆离可收集部件→获得资源；Easy Loot会削弱此需求 | 供给、制约 | K/D2：奖励条件与局部目标 | 对照Easy Loot，比较部件瞄准动机 | [资料](https://blog.playstation.com/2022/02/10/accessibility-features-in-horizon-forbidden-west/) |
| C37 | 跨系统 | B01→A07→B01 | 地平线：西之绝境 | 取得敌方可用武器→反过来攻击敌方 | 供给、反馈 | D1/D6：战场临时装备及寿命 | 将敌方武器只设为战后材料，比较局内变化 | [资料](https://www.playstation.com/en-us/games/horizon-forbidden-west/) |
| C38 | 跨系统 | A05→A13→A05 | 只狼 | 无风险训练→练习操作→实战迁移 | 反馈 | K/D6：训练失败成本与反馈 | 对比直接进入实战，测试迁移而非练习时长 | [资料](https://blog.activision.com/it/sekiro/2019-03/Sekiro-Shadows-Die-Twice-Strategies-Surviving-Your-First-Few-Hours-as-the-One-Armed-Wolf) |
| C39 | 跨系统 | A16→A03/A06→A19 | 旷野之息 | 调用已有照片→寻找对应地点→触发回忆 | 信息、赋义 | D5/D6：记录与地点绑定、揭露顺序 | 直接播放同样剧情，比较主动搜寻和理解 | [资料](https://www.nintendolife.com/guides/zelda-breath-of-the-wild-all-captured-memories-locations) |
| C40 | 跨系统 | B01→B01 | 原神 | 前一元素状态→后续元素反应→不同范围或效果 | 反馈、转化 | D1/K：状态组合及结算规则 | 保留总伤害，取消组合反应，比较技能顺序 | [资料](https://blog.playstation.com/2020/09/28/your-journey-in-genshin-impact-begins-now/) |

## 使用方式
- 同边异构：C17、C19、C21均涉及动作选择，分别由防御、信息、阈值形成后续机会。C18与C40同为B01→B01，但前者生命影响架势恢复，后者元素状态触发不同效果。C36为原C03同边变体，不算新边型。
- D1–D6描述局部实现；K记录具体转移函数、阈值、限制、失败成本；V另测玩家体验。不把状态本身称为活动。C23登高是观察的条件，C26风不是协作主体；C39已有照片并非玩家自己拍摄的记录。
- 三种时间尺度：秒级状态传递；任务内路线、工具、临时武器；跨任务的资源、能力、记忆。成熟产品经常把这些尺度连接起来。不是强制所有游戏包含全部尺度。
- 设计时选一条边，先做基准再改变介质、条件、时序、状态寿命或目标参照。保持其他变量尽量一致；观察决策是否变化、是否易感知、是否可持续、制作是否可控。没有额外体验增量则不保留变体。
- 注意旧表中“完整19字段”是战斗活动的定性编码，不是精确帧数据。A13仅指技能掌握；A07→A05解锁动作不是A13。成功先例不能证明移植机制必然成功。