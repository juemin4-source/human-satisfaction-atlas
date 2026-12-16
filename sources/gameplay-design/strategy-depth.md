# 策略深度评价与自动玩法生成

[返回子库](index.md)。以下为已初查或借鉴过的方法，不代表全文精读完成。

## GD11 Depth in Strategic Games

Lantz, F., Isaksen, A., Jaffe, A., Nealen, A., & Togelius, J. (2017). *Depth in Strategic Games*. AAAI-17 Workshop on What's Next for AI in Games? [作者 PDF](https://www.nealen.net/papers/Lantz2017Depth.pdf)。

策略深度的形式理论：在逐步增加求解资源的条件下，最好可用策略是否能够持续获得实质性提升。关键是同资源下最佳候选形成的阶梯，而不是任意一族策略单调曲线；策略空间大也不保证深度。完美策略及全预算最优通常无法完整测量，代理阶梯只能近似。已作为内部策略实验的启发，不等于严格原论文复现。精读：策略资源、强度单位、阶梯定义、饱和情况和边界。

## GD12 Restricted Play

Jaffe, A., Miller, A., Andersen, E., Liu, Y.-E., Karlin, A., & Popović, Z. (2012). *Evaluating Competitive Game Balance with Restricted Play*. AIIDE. [原文](https://grail.cs.washington.edu/wp-content/uploads/2015/08/jaffe2012ecg.pdf)。

限制代理可用的行为、信息或策略以定义竞争平衡问题，再与能利用该限制的强代理对抗。例如限制行动或使代理只关注即时得分，检测其性能损失。用于早期诊断，而非预测人类玩法。迁移（H）：对照固定、即时、规划策略，检验复杂规则是否真正影响决策，保留最佳简单基准。精读：不同限制与对照如何配对，怎样控制代理强度，哪些结论依赖双方竞争。

## GD13 Skill Depth

Goodman, J., Perez-Liebana, D., & Lucas, S. (2024). *Skill Depth in Tabletop Board Games*. IEEE Conference on Games. [DOI](https://doi.org/10.1109/CoG60054.2024.10645624)｜[作者 PDF](https://tabletopgames.ai/assets/pdf/Goodman2024SkillAnalysis.pdf)。

16 种多样桌游的搜索预算对局网格，扩展算法族并拟合三参数深度模型。相比仅相邻预算的对局，网格可更充分比较技能差异。原研究的代理表现、模型拟合与人类乐趣不同。迁移：比较多个策略族与资源上限；不能只用随机代理或固定浅层实现。精读：拟合参数、算法变化如何改变结果、置信区间、估计偏差及扩展到单人游戏的风险。

## GD14 Mortar

Nasir, M. U., Li, Y., James, S., & Togelius, J. (2026). *Mortar: Evolving Mechanics for Automatic Game Design*. GECCO '26, 310–318. [DOI](https://doi.org/10.1145/3795095.3805100)｜[arXiv](https://arxiv.org/abs/2601.00105)｜[官方代码](https://github.com/umair-nasir14/Mortar)。

- 将 LLM 机制变异/交叉与质量多样性进化相结合；以树搜索将机制组装为游戏，使用不同强度代理的相对表现评价技能排序，并有消融与用户研究。
- 研究工具主要针对可执行玩法机制及小型游戏合成；不能直接提供宏观多阶段玩法的完整设计公式。技能排序、可运行性、可玩性、创新性与愉悦程度须分开。
- 此次项目此前曾在独立环境测试种子与小规模交叉/组装；只做局部工程探索，未完整复现论文进化流程。内部试验结果未作为原论文的实证依据；未将原始代码生成日志或私有项目资料纳入公开库。
- 精读：候选表示、质量多样性指标、技能排序指标、树搜索、消融设计、真人研究与失败案例。问题 Q1 优先抽象决策结构，本工具暂不作为主要生成器。

