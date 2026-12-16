# 玩法生成与决策研究｜文献库

建立日期：2026-12-16。继承 [总文献队列](../index.md) 与 [证据规范](../../research/method.md)。服务于宏观玩法设计研究，同时保留跨活动研究的可迁移性；并不重定义整个图谱的研究范围。

## 快速续读

**当前问题 Q1**：有哪些可以复用的规则操作，使玩家在宏观玩法中产生非平凡的决策？已经存在怎样的系统分类？先吸收现成知识，再抽取最小算子；不先将六项候选硬定为完备分类。

**已完成：GD01 第一轮主题精读**，[2003 原论文与 Trade-Offs 直接关系编码笔记](gd01-reading-01.md)。已完成 [GD06 的规则作用对象精读](gd06-reading-01.md)，保留世界状态转移、信息、收益与可行行动的独立字段。已完成 [GD03 选择诗学精读及GD04定向补读](gd03-reading-01.md)，将真实差异、感知、目标和时域分开。已完成 [GD05 生成约束与真人验证](gd05-reading-01.md)。本轮核心文献内化结束，输出 [宏观玩法生成矩阵 V0.1](../../research/gameplay-generation-matrix-v0.1.md)；后续仅就明确缺口补读。[研究续接记录](../../research/decision-generation-01.md)。

## 文献索引

编号为本子库的稳定检索索引（GD），不是证据等级或原图谱正式编号。一个编号可容纳同一研究系列的论文、书目、代码与扩展。状态“初查”表示已经核对书目、摘要或可见相关原文章节；尚未完成按统一模板的全文精读。“主题精读01”指已完成明确范围的精读笔记，不等于读完该系列全部材料。“方法已用”仅指在内部小型模拟中借鉴，不等于已复现论文完整结果。

| ID | 文献系列 | 方法/类型 | 状态 | 优先级 |
|---|---|---|---|---|
| [GD01](decision-structures.md#gd01-gameplay-design-patterns) | Game Design Patterns（2003/2004 及 GDP3） | 模式库、设计研究 | 主题精读01 | P0 |
| [GD02](decision-structures.md#gd02-goal-playable-concepts) | Goal Playable Concepts (2023) | 可玩设计知识原型 | 初查 | P1 |
| [GD03](decision-structures.md#gd03-choice-poetics-2014) | Towards a Theory of Choice Poetics (2014) | 选择结构理论 | 主题精读01 | P0 |
| [GD04](decision-structures.md#gd04-choice-poetics-2018) | Choice Poetics by Example (2018) | 案例分析 | 定向补读 | P1 |
| [GD05](decision-structures.md#gd05-dunyazad) | Dunyazad (2015/2016) | 约束生成、真人实验 | 主题精读01（2015） | P0 |
| [GD06](formal-tools.md#gd06-iad) | Ostrom IAD (2011) | 规则作用对象分类 | 主题精读01 | P0 |
| [GD07](formal-tools.md#gd07-choice-architecture) | Choice Architecture Techniques (2016) | 实证干预分类综述 | 初查 | P1 |
| [GD08](formal-tools.md#gd08-constraint-programming) | Conditional Time-Intervals / CP Optimizer (2008–2018) | 可计算约束语言 | 初查 | P1 |
| [GD09](formal-tools.md#gd09-pddl21) | PDDL2.1 (2003) | 形式规划语言 | 初查 | P2 |
| [GD10](formal-tools.md#gd10-environment-design) | Environment Design (2009/2022) | 多步决策与环境干预 | 初查 | P1 |
| [GD11](strategy-depth.md#gd11-depth-in-strategic-games) | Depth in Strategic Games (2017) | 策略阶梯形式定义 | 方法已用 | P0 |
| [GD12](strategy-depth.md#gd12-restricted-play) | Evaluating Competitive Game Balance with Restricted Play (2012) | 受限代理对照 | 方法已用 | P1 |
| [GD13](strategy-depth.md#gd13-skill-depth) | Skill Depth in Tabletop Board Games (2024) | 计算预算与实测代理对局 | 方法已用 | P1 |
| [GD14](strategy-depth.md#gd14-mortar) | Mortar (2026) | LLM、质量多样性搜索、游戏合成 | 局部代码试验 | P1 |
| [GD15](experience-and-practice.md#gd15-interesting-decisions) | Sid Meier, Interesting Decisions (2012) | 行业讲座 | 初查 | P1 |
| [GD16](experience-and-practice.md#gd16-decision-making-and-flow-theory) | Ian Schreiber, Decision-Making and Flow Theory (2009) | 行业课程分类 | 初查 | P1 |
| [GD17](experience-and-practice.md#gd17-meaningful-choices) | Choosing to Help Monsters (2018) | 混合方法、玩家体验 | 初查 | P2 |
| [GD18](experience-and-practice.md#gd18-narrative-choice) | Yin & Xiao (2022) | 探索性叙事选择研究 | 初查 | P2 |

| [GD19](../../research/q1-matrix-audit.md) | Dormans 模型变换、任务空间语法及反馈（2010–2011） | 构造语法 | 定向摘要/原文片段 | P1 |
| [GD20](../../research/q1-matrix-audit.md) | Sutton 等：Options (1999) | 时域抽象/复合行动 | 定向摘要 | P2 |
| [GD21](../../research/q1-matrix-audit.md) | Roijers 等：Multi-Objective Sequential Decision-Making (2013) | 多目标序贯决策 | 定向摘要 | P2 |

定向补读只针对Q1模型审计的实际缺口，详见[审计及原文入口](../../research/q1-matrix-audit.md)，不新增无界全文阅读任务。

## 维护约定

- 每次新研究先查这里、总文献目录与相关研究笔记，避免重复检索；已有条目不重复编号。
- 每次讨论引入的新来源，当轮追加书目、原始链接、阅读状态和证据边界；如精读则新增定位明确的读书笔记，并回写本表、研究续接和 CHANGELOG。
- 区分原文主张、原文实证、我们自己的类比/假说、工程模拟和真实玩家证据。不能把有趣决策的诊断、策略深度或玩家乐趣混为一谈。
- 源链接应尽量稳定（DOI、会议、大学、作者、官方代码）；不复制整篇受版权保护的材料，不收录访问密钥、内部日志或未授权资料。
- 阅读优先级 P0 = 当前问题的核心，P1 = 辅助，P2 = 暂缓；不需要为了阅读全部条目拖延项目。
- 新增精读记录模板：书目信息；实际阅读范围（章节/页码）；问题及方法；原文支持的结论；不支持/反例；迁移假说及验证方式；决定是否继续阅读。

