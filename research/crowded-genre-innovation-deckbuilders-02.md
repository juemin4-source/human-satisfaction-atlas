# 拥挤赛道创新研究02：机制迁移、复杂度预算与续作

2026-12-15。补充[第一组7案例](crowded-genre-innovation-deckbuilders-01.md)，不重复编号、不改变六维或21+4模块。以下四个相邻或同类案例及开发者原话来源为事实依据；结构解释、反事实和开发方法均为H。未试玩或建立销售因果，幸存者偏差仍在。

市场口径补充：[Savepoint Research](https://savepointresearch.com/roguelike-deckbuilder-market-2024-vs-2026) 2026-08-17标签快照835已发行、769未发行；[可复现项目](https://github.com/Xanderr1/savepoint-research) 报告2019至2026年发行数18、17、32、49、84、145、221、253（最后一年非全年）。不同于第一组9月快照，不能直接拼接为同口径时间序列或证明需求饱和。

## RD08 Dicey Dungeons（2019）
[2019-03-11 Terry Cavanagh访谈](https://www.gamedeveloper.com/business/road-to-the-igf-cavanagh-houston-dobbe-s-i-dicey-dungeons-i-) “Taking deckbuilders in a new direction”“Choosing how to make the best of RNG”“How focusing on die rolls changes deck-building design”各节。
事实：2018七天roguelike jam；受Dream Quest启发，以骰子分配到装备作为实验。随机手牌叠加随机骰子过于混乱，转为战间配置的静态装备布局（Jester为例外）。
H：D1由抽取行动变为随机数值与常驻装备匹配；D5把随机结果放到分配决策之前，并控制随机源数量；B03配置+A04推演。对照：相同装备及骰子下随机抽取装备 vs 固定装备，考察有意义选择及认知负担。

## RD09 Peglin（2022抢先体验，2024正式版）
[2024-01-31开发者访谈](https://gamemaker.io/en/blog/peglin-developers-interview)，玩法与来源问答；[Indie Cup自述](https://indiecup.net/canada/participants/peglin-2/)。
事实：2019以Fall为主题的game jam，最初尝试打砖块，发现圆形碰撞更有趣；参考Peggle、弹珠和Puzzle Quest等，把物理操作输出连接到回合战斗；收集不同弹珠及效果代替牌组。开发者认为回合间停顿和物理不确定性利于直播互动，但不是验证过的传播因果。
H：D1构筑对象由卡变为具有物理参数的球；D3瞄准和发射；D5物理轨迹复杂性；A05候选（瞄准校正跨次，非飞行中实时操控）与B03+A04+B01耦合。边：构筑改变弹珠物理/效果→碰撞结算→战斗结果。对照：保持弹珠效果，移除物理过程直接数值结算。

## RD10 StarVaders（2025）
[2025-05-01 Pengonauts访谈](https://www.cheatcc.com/articles/starvaders-interview-pengonauts-discuss-the-origins-and-design-philosophy-of-its-debut-title/)，起源及“Merging Turn-Based Tactics With a Deckbuilding Roguelite”节。
事实：团队有桌游和卡牌经验，Into the Breach的清晰、直观设计是明确参考。担心两类策略游戏叠加过于复杂，移除传统生命与伤害数值，大多一击击杀，为网格和卡牌留下复杂度空间。
H：D1加入空间邻接、位置与攻击覆盖；K修改结算；A04+B03+B01。对照：保持网格与卡牌，恢复复杂HP/伤害计算，观察空间推演是否被数值计算挤占。复杂度预算不是固定总量定律，而是待测的注意力/学习成本权衡。

## RD11 Slay the Spire 2（2026抢先体验）
[2026-03-05官方press kit](https://www.megacrit.com/press-kits/slay-the-spire-2/)，[2026-08-24 AIAS访谈简介](https://gamemakersnotebook.libsyn.com/slay-the-spire-2-and-building-the-deckbuilder-genre-with-mega-crits-casey-yano)，[2026-10-29官方开发通讯](https://www.megacrit.com/news/2026-10-29-neowsletter-issue-27/)。
事实：加入合作多人模式；开发者称合作反馈积极并计划增强长期可玩性。此处只读访谈简介及可访问报道，不声称听完96分钟访谈。
H：D4由单人对抗系统变为玩家间协作+系统对抗；B02+B01+B03+A04。共享目标并不自动证明每张牌都产生互补；需进一步检查行动、资源和反馈依赖。对照：并行独立战斗 vs 有共享战斗状态及相互影响的组队。

## 从开发史抽取的操作方法（H）
- 不必从同行题材入手：卡牌结构可接入传统骰子、弹珠、格子背包、战术桌游。迁移应改变结算依赖，而非只换表现。
- 复杂度预算：新增一个真正影响决策的变量时，尝试删除另一项不再必要的决策负担。Monster Train去实时、Dicey Dungeons去随机装备抽取、StarVaders去传统HP，均为有出处的设计取舍；并非证明每次创新必须删除机制。
- 将原型分支记录为保留/移除/替换/新增/重连。以相同初态和相近资源条件进行反事实对照，比较可理解性、策略差异、重玩意愿等；未执行实验。
- 组合粒度：构筑和推演是共享骨架，D1/D5/D6及K的改变可以在不新增活动原型的情况下产生新的玩法；改变B02等组织关系则可能引入新的依赖边。区别最终机制与实际创意来源。
- 第一组与本组共11个案例，其中邻近变体非严格卡组构筑。下一轮需要同期普通/失败作品和玩家体验对照，不能用成功故事推出商业规律。