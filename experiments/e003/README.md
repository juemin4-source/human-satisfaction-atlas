# E003 可复现脚本

- [研究协议](../e003-macro-feedback-protocol.md) · [合成预跑计划](../e003-synthetic-player-plan.md) · [结果](../e003-results.md)
- Python 3 标准库，无第三方依赖。

确定性模拟（无 API、免费）：
```sh
python e003_baseline.py --out-dir baseline_results
```

合成模型预跑的离线管线测试（不是真实数据）：
```sh
python run_synthetic.py --mock --output mock_run
```

真实模型重跑会调用付费 API，不保证逐次输出完全相同。默认最多128次请求，按历史保守单价估算预算≤1元；密钥由交互式隐藏输入或 DEEPSEEK_API_KEY 环境变量提供。
```sh
python run_synthetic.py --output new_real_run
```

公开文件：E003a 配置表、策略阶梯表、汇总及 E003-S 聚合汇总。全量 E003a 轨迹和 E003-S 请求/响应、顺序、逐轮数据另存私人原始复现档案。此数据没有真人参与者。没有 API 凭证进入输出。
