# 规则对象、行为干预与形式工具

[返回子库](index.md)。以下为 2026-12-16 定向初查笔记，尚未系统精读。

## GD06 IAD

**更新：** 已完成 [GD06 主题精读01：IAD七类规则、GDP交叉编码及动态状态接口](gd06-reading-01.md)，下方保留初查来源。

Ostrom, E. (2011). *Background on the Institutional Analysis and Development Framework*. Policy Studies Journal, 39(1), 7–27. [DOI](https://doi.org/10.1111/j.1541-0072.2010.00394.x)｜[作者论文 Fig. 3](https://gpde.direito.ufmg.br/wp-content/uploads/2019/03/Ostrom-2011-Policy_Studies_Journal.pdf)｜[2009 诺奖讲座](https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf)。

- 分类依据不是穷举具体规则，而是规则作用的行动情境组件：参与边界、角色位置、行动选择、决策聚合、信息、成本收益、结果范围。
- 性质：制度与多参与者分析框架，不是游戏趣味实验；规则本身并不能完整解释结果。
- 迁移（H）：用结构对象作为矩阵一轴。精读：单人宏观决策中的时间、资源流、状态及不确定性应如何归位？一个规则可以改变多个对象吗？

## GD07 Choice Architecture

Münscher, R., Vetter, M., & Scheuerle, T. (2016). *A Review and Taxonomy of Choice Architecture Techniques*. Journal of Behavioral Decision Making, 29(5), 511–524. [DOI](https://doi.org/10.1002/bdm.1897)｜[作者大学论文集 Table 1](https://archiv.ub.uni-heidelberg.de/volltextserver/21615/1/Dissertation%2020160724.pdf#page=98)。

- 从实证干预归纳三组九种技术：信息（重构表达、提高可见性、社会参照）；结构（默认项、选项成本、选项范围/组成、选项后果）；辅助（提醒、承诺）。
- 性质：行为干预分类及分类一致性；不证明趣味、创意或多步资源策略。
- 迁移（H）：信息呈现与真实行动/后果结构分别建模，防止把界面便利当成新增策略深度。精读纳入/排除标准、分类一致性及边界。

## GD08 Constraint Programming

- Laborie, P., & Rogerie, J. (2008). *Reasoning with Conditional Time-Intervals*. FLAIRS. [论文](https://cse.unl.edu/~choueiry/F14-421-821/Documents/Laborie-FLAIRS08.pdf)。
- Laborie et al. (2009). *Reasoning with Conditional Time-Intervals Part II: An Algebraical Model for Resources*. [论文](https://cdn.aaai.org/ocs/60/60-2374-1-PB.pdf)。
- Laborie et al. (2018). *IBM ILOG CP optimizer for scheduling: 20+ years of scheduling with constraints at IBM/ILOG*. [DOI](https://doi.org/10.1007/s10601-018-9281-x)｜[IBM 手册](https://public.dhe.ibm.com/software/websphere/ilog/docs/optimization/cpoptimizer/gscpoptimizer.pdf)。

形式关系：可选区间、择一、禁止时间重叠、先后与时距、覆盖、同步、累计资源约束、状态函数；配合存在性与逻辑依赖。它支持把操作表达为可执行约束而不是口头标签。适用的是规划/调度求解能力，非玩家乐趣；信息不完全、主观偏好和战略互动仍需另建模型。精读：精确语义、输入输出、逻辑等价与冗余、可行域与生成对照。

## GD09 PDDL2.1

Fox, M., & Long, D. (2003). *PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains*. Journal of Artificial Intelligence Research, 20, 61–124. [作者原文](https://www.cs.cmu.edu/afs/cs/project/jair/pub/volume20/fox03a-html/JAIRpddl.html)。

形式化前置条件、状态效果、数值变量、持时行动及并发约束。适合表达资源转化、能力解锁和行动可行域；语言表达力与玩法深度不同。精读放在生成器实现阶段，不为当前问题无穷延伸。

## GD10 Environment Design

- Zhang, H., Chen, Y., & Parkes, D. C. (2009). *A General Approach to Environment Design with One Agent*. IJCAI. [会议原文](https://ijcai.org/proceedings/2009/330)。
- Yu, G., & Ho, C.-J. (2022). *Environment Design for Biased Decision Makers*. IJCAI. [会议论文](https://ijcai.org/proceedings/2022/84)。

2022 研究在多步决策中区分预先改变奖励与动态激励，考虑有限前瞻等行为偏差，并实施在线人类实验；研究的是环境设计对行为和设计者目标的作用，并非乐趣或自主性提升。迁移（H）：最优代理、有限前瞻代理、真人可能对相同延迟收益给出不同答案。精读时验证模型、实验规模、任务与指标，不将诱导特定行为视为游戏设计成功。

