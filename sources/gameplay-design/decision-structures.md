# 决策结构与生成模式

[返回子库](index.md)。以下为 2026-12-16 定向初查笔记，并非完整精读报告。

## GD01 Gameplay Design Patterns

**更新：** 已完成[GD01 主题精读01：原论文方法与35+7+4条直接关系编码](gd01-reading-01.md)，保留以下初查索引供复查。

- Björk, S., Lundgren, S., & Holopainen, J. (2003). *Game Design Patterns*. DiGRA 2003: Level Up. [原论文](https://doi.org/10.26503/dl.v2003i1.60)。
- Björk, S., & Holopainen, J. (2004). *Patterns in Game Design*. Charles River Media, ISBN 1-58450-354-8. [作者机构书目](https://research.chalmers.se/en/publication/46805)。
- [Gameplay Design Patterns 3.0](https://gdp.cse.chalmers.se/index.php?title=Category:Patterns)；Holopainen (2011), *Foundations of Gameplay*, 印刷页 43–44 [作者论文](https://www.diva-portal.org/smash/get/diva2%3A835337/FULLTEXT01.pdf#page=60)。

**证据性质**：设计研究、描述性与生成性模式库。记录可复用的交互结构，以及模式之间的实例化、调制、被实例化、被调制、潜在冲突关系；不是互斥完备的公理系统，也不证明每个模式都能产生乐趣。Wiki 条目完成程度不同。

[Trade-Offs](https://gdp.cse.chalmers.se/index.php?title=Trade-Offs) 是当前直接入口。它区分不同正负后果之间的取舍和一项行动同时带来正负后果的组合取舍。查看 Can Be Instantiated By 与 Can Be Modulated By。

| 本项目候选操作（H） | 已有模式对应，非作者六分类 |
|---|---|
| 互斥 | [Excluding Goals](https://gdp.cse.chalmers.se/index.php?title=Excluding_Goals)、[Incompatible Goals](https://gdp.cse.chalmers.se/index.php?title=Incompatible_Goals)；永久排除不同于不可同时完成 |
| 竞争 | [Budgeted Action Points](https://gdp.cse.chalmers.se/index.php?title=Budgeted_Action_Points)、有限资源 |
| 条件化 | [Orthogonal Differentiation](https://gdp.cse.chalmers.se/index.php?title=Orthogonal_Differentiation) 的质的区别、[Complex Gameplay](https://gdp.cse.chalmers.se/index.php?title=Complex_Gameplay) 中非传递克制；仅为条件价值的可能实现 |
| 延迟 | [Delayed Effects](https://gdp.cse.chalmers.se/index.php?title=Delayed_Effects)、发展时间、投资 |
| 转化 | [Resources](https://gdp.cse.chalmers.se/index.php?title=Resources)、生产—消耗关系；注意 Converters Wiki 条目为简略条目 |
| 改变可行性 | [Unlocking](https://gdp.cse.chalmers.se/index.php?title=Unlocking)、[Access Rewards](https://gdp.cse.chalmers.se/index.php?title=Access_Rewards)、能力获得和丧失 |

精读目标：从直接关系中抽取生成结构；区分改变目标关系/预算/条件价值/时间/状态/行动集合；记录信息、风险、不确定性、承诺、可逆性等潜在遗漏，并找删除某项后不再形成决策的最小反例。

## GD02 Goal Playable Concepts

Lyu, Z., Holopainen, J., & Björk, S. (2023). *Goal Playable Concepts: Coupling Gameplay Design Patterns with Playable Concepts*. 26th International Academic Mindtrek Conference, 57–66. [DOI](https://doi.org/10.1145/3616961.3616986)｜[原型站](https://gameplaydesignpatterns.itch.io/)。

- 设计研究：研究者构造了 26 个体现目标及目标结构模式的可玩概念，让文字描述与交互表示互补。
- 迁移：每种候选生成算子可有一个最小可玩原型。论文并未证明这些模式必然提高乐趣或创新性。
- 精读：选择了什么模式、原型如何体现模式、如何讨论表示知识的局限？

## GD03 Choice Poetics 2014

**更新：** [GD03主题精读01、GD04定向补读及宏观诊断](gd03-reading-01.md)。

Mawhorter, P., Mateas, M., Wardrip-Fruin, N., & Jhala, A. (2014). *Towards a Theory of Choice Poetics*. Foundations of Digital Games. [作者原文](https://www.cs.hmc.edu/~pmawhorter/research/papers/towards_a_theory_of_choice_poetics-Mawhorter_Mateas_Wardrip-Fruin_Jhala-2014.pdf)，§4.2 Choice Idioms。

- 初步选择结构理论；八种典型结构包括两难、延迟后果、推理解谜、盲选、死路、伪选择、风味选择、实际上别无选择。
- 将选择联系到玩家目标、预期、选项和后果；正面或负面结构都可能服务叙事意图。
- 主要研究叙事中的离散选择，不能视为宏观策略的完备分类或体验的普适因果模型。
- 精读：对每项 idiom 标注目标、信息、实际结果与感知结果；辨别策略选择、表现性选择与伪选择。

## GD04 Choice Poetics 2018

**更新：** 已定向核阅四步分析及假设/支配案例，见[GD03笔记第4节](gd03-reading-01.md)（非完整精读）。

Mawhorter, P., Zegura, C., Gray, A., Jhala, A., Mateas, M., & Wardrip-Fruin, N. (2018). *Choice Poetics by Example*. Arts, 7(3), 47. [DOI/全文](https://doi.org/10.3390/arts7030047)。

- 案例化分析选择的结构与体验；进一步读目标、选项和后果的分析方法，而不是把叙事结论直接迁移到动作游戏。
- 精读：能否用同样的结构分析局内构筑、路线与长期发展机会？目标冲突在不同参与模式下是否不同？

## GD05 Dunyazad

**更新：** [GD05主题精读01（2015原文）](gd05-reading-01.md)。核实生成约束、79人/9例及20/25假设、5项未支持与失败诊断；2016论文暂留初查。

- Mawhorter, P., Mateas, M., & Wardrip-Fruin, N. (2015). *Generating Relaxed, Obvious, and Dilemma Choices with Dunyazad*. AIIDE-15, 58–64. [AAAI 原文](https://cdn.aaai.org/ojs/12791/12791-52-16308-1-2-20201228.pdf)。
- Mawhorter, P. A. (2016). *Artificial Intelligence as a Tool for Understanding Narrative Choices: A Choice-Point Generator and a Theory of Choice Poetics*. PhD dissertation, UC Santa Cruz. [大学论文库](https://escholarship.org/uc/item/1tn22145)。

**方法**：用回答集编程（ASP）约束表达叙事情境、可选行动和目标关联后果，生成轻松、明显最佳、两难等结构。作者通过人类问卷检验生成是否达到预期，并使用失败结果反向修正理论。2015 实验筛选后 79 份有效回应，25 项具体假设中 20 项以作者未报告多重校正的显著性标准获支持；不是玩法生成成功率。

**迁移与局限**：理论→可执行规则→生成→检验→修订，是直接相关的研究范式；叙事单次选择实验不能证明宏观玩法的乐趣、创新性或长期策略深度。精读时重点检查生成约束、样本/分组、预设指标、未支持的假设与相对价值判断。

