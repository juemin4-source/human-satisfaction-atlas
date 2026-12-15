# 拥挤赛道创新研究01：Roguelike卡组构筑

2026-12-15。目标：从成品结构比较转向开发过程的可追溯研究。采用[六维V2](../research/six-dimensional-framework-v2.md)和[21+4活动/组织原型](../research/cross-carrier-activity-archetypes-01.md)，不改旧编号。核心案例为Slay the Spire基准及六个有开发者一手叙述的变体；Backpack Hero是邻近的物品构筑，不强行归为严格卡组构筑。选择成功/可获得访谈的作品存在幸存者偏差，未建立创新与销售因果。D1–D6仅记录被改变的关键维度，非完整19字段。事实来源与分析H分开。

## 拥挤程度

Steam Page Analyzer 于2026-09-27按Steam用户标签抓取，报告898款已发行、2025年224款、2026年截至当日316款；这是特定时点、特定标签口径，不等于严格玩法定义，也不证明需求饱和。[市场统计](https://www.steampageanalyzer.com/niches/roguelike-deckbuilder)；[How To Market A Game 2025年度分析](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)；[Ars Technica 2024赛道报道](https://arstechnica.com/gaming/2024/04/why-there-are-861-roguelike-deckbuilders-on-steam-all-of-a-sudden/)。

## 7个案例：开发史与结构变化

### RD01 Slay the Spire（基准）
来源：[2019开发者视频文字稿](https://arstechnica.com/video/watch/war-stories-slay-the-spire-war-stories/?c=series)，开头及意图系统段；[2018平衡访谈](https://www.gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder)。
事实：Mega Crit尝试结合牌组构筑与roguelike，早期敌人行动信息呈现困难，最终意图系统成为关键解决方案。
H：A07获取→B03配置→A04推演+B01对抗→奖励→配置；D5公开敌人近期意图，使已知威胁与随机手牌成为可推演问题。不是消除全部未知，而是重新分配未知。反事实：隐藏相同敌方行动，检验决策可理解性。

### RD02 Monster Train
来源：[Mark Cooke 2020-02-13访谈](https://www.digitallydownloaded.net/2020/02/developer-q-a-monster-train-a-deckbuilding-roguelike-with-a-hellish-theme.html)，概念来源与制作过程问答；[GDC复盘摘要](https://gdcvault.com/play/1027281/Independent-Games-Summit-Monster-Train)。
事实：2018-09公司game jam原型为城堡、实时保护宝物；多楼层与单位位置重要性保留，实时进程被淘汰。先测试单位机制再设计美术与背景。
H：D1增加空间位置/单位配置，D2加入保护目标，D3部署后系统结算，A11维持守护+B03配置调控+B01对抗+A04推演。空间成为战局因果变量。反事实：合并楼层并保持卡牌数值，检验布防意义。

### RD03 Inscryption
来源：[Daniel Mullins 2022-03-14访谈](https://www.gamedeveloper.com/design/how-game-jam-sacrifices-became-inscryption)，起源、密室及规则问答；[GDC复盘报道](https://www.gamedeveloper.com/marketing/-i-inscryption-s-i-journey-from-game-jam-joint-to-cult-classic)。
事实：2018 Ludum Dare牺牲主题，48小时形成献祭、分路、拉锯胜负等原型规则。作者把房间谜题视为跨局持续进展的方式，也认为游戏吸引力不少来自卡牌规则以外。
H：在原卡牌对抗外嵌套A02开放发现、A04推演、A19见证；D5未知扩展至规则和房间秘密，D6局外谜题与局内重置不同。反事实：保留卡牌对战而删去房间互动及跨层叙事，体验是否退化为常规构筑。

### RD04 Backpack Hero（邻近变体）
来源：[Jasper Cole 2022-09-22访谈](https://www.escapistmagazine.com/backpack-hero-interview-jasper-cole-inventory-management-roguelike/)，起源与背包管理乐趣问答；[Shacknews访谈](https://www.shacknews.com/article/132048/backpack-hero-lead-on-game-influences-challenges)。
事实：从卡牌位置实验出发，经历塔防卡牌等原型后转向物品背包；Deus Ex格子背包是明确灵感。开发者指出许多背包管理缺少有后果的选择，本作让位置有意义且放弃物品有成本。
H：A10整治/排列与B03配置、A07获取、A04推演耦合。D1由卡牌集合转为空间化物品布局；K容量、邻接及放弃成本使整理成为核心决策。反事实：取消邻接效果或允许无限背包，检验排列的决策意义。

### RD05 Wildfrost
来源：[Will Lewis与Gaz 2023-06-27访谈](https://mcvuk.com/business-news/when-we-made-wildfrost/)，原型、卡牌构筑和规则一致性段；[官方presskit](https://www.wildfrostgame.com/presskit/)。
事实：纸牌试验、早期版本不理想，暂搁置；重做并排战场及行动推进计数器。Monster Train的队伍和排位设计是明确来源；基础交互规则反复迭代。为卡牌触感改用3D/Unity。
H：D6从玩家回合/敌方回合的简单划分转为各单位行动计数，D1加入单位位置，B03+B01+A04；选择行动也推进全场时间。反事实：保持阵容与卡牌，将计数改为普通统一行动阶段，检验时序联动。

### RD06 Cobalt Core
来源：[Rocket Rat Games开发者访谈](https://www.gamedeveloper.com/design/how-cobalt-core-makes-movement-as-exciting-as-fighting-in-its-roguelike-deckbuilder-combat)，原型、Tabletop Simulator、移动机制段。
事实：Inscryption的战斗内角色对话启发叙事；前作Sunshine Heavy Industries用户反复询问能否驾驶自造飞船。团队将飞船部件对齐、躲避与打弱点引入纸面/桌游模拟器原型，可快速试验；约一两天出现可辨认的Cobalt Core。
H：D1加入相对横向位置及部件，D2改变攻击可达性，D3离散移动；A05操演校正不必强行纳入，主要是A04+B01+B03加位置调度，移动改变攻击/防御有效性。反事实：固定飞船相对位置，检验战术空间损失。叙事对话与战斗同场另作A15/A19候选。

### RD07 Balatro
来源：[LocalThunk开发时间线](https://localthunk.com/blog/balatro-timeline-3aarh)，2021年12月、2022年1–8月、2023年5–7月；[2024访谈](https://toucharcade.com/2024/03/18/balatro-interview-mobile-port-localthunk-dlc-plans-updates-new-jokers-demo-feedback/)。
事实：最初拟制作朋友间Big Cheat的联机版，源于Big Two和Cheat；2021年底已转为单人分数原型，Luck Be a Landlord视频启发分数挑战，早期已有chips×mult但无Joker。2022年初尝试卡牌升级，2月加入Joker，3月停工、5月复工；2023年5月才首次玩Slay the Spire（解决手柄实现），公开测试后转向更多玩家反馈。避免同类游戏是个人创作爱好而非已证实的商业策略。
H：删去直接敌方攻防B01，以分数目标替代；D1由敌方行动状态换为牌型与计分机制，D2阈值达成，B03配置+A04推演+A07取得。Joker等改变后续结算逻辑，配置的对象从单纯行动选择扩展至评价函数。反事实：保留牌型与随机供给，固定所有计分规则，检验构筑深度。

## 初步创新算子（H）

1. 改变信息可见性（STS）；
2. 增加真正参与结算的空间关系（Monster Train、Cobalt Core、Backpack Hero），但前者是布防纵深、中者是相对对齐、后者是内部容量与邻接；
3. 改变时间推进和执行归属（Wildfrost）；
4. 更换构筑对象及结算目标、删除旧环节（Balatro、Backpack Hero）；
5. 嵌套另一个活动回路，跨时间连接结果（Inscryption）。
均不是正交分类：空间、对象与约束常同时改变。真正检验是保持内容和参数尽可能一致，移除新机制后看策略/体验是否退化；非实际实验结果。

## 开发过程的共同线索

原型、外部活动迁移、旧作未满足需求、失败机制淘汰、快速试玩。不同团队既有主动研究同行也有回避同行；不能将一种创作习惯定为成功公式。创新并非必须组合更多模块，移除敌人、把实时改回合、使信息更清晰都可改善结构。保存每个原型的被保留结构、被替换条件、耦合边、失败分支、来源与反事实。后续应补同年普通/失败产品对照、商店评价和实际试玩，区分新颖度、体验增量、可传播性、商业结果。