# TradingAgents: Multi-Agents LLM Financial Trading Framework

一个基于多智能体 LLM 的金融交易框架，模拟真实交易公司的运作模式。

## 框架介绍

TradingAgents 部署了多个专业化的 LLM 智能体：基本面分析师、情绪分析师、技术分析师、交易员、风控团队等，协同评估市场状况并做出交易决策。

<p align="center">
  <img src="assets/schema.png" style="width: 100%; height: auto;">
</p>

### 分析师团队
- **基本面分析师**: 评估公司财务和业绩指标
- **情绪分析师**: 分析社交媒体和公众情绪
- **新闻分析师**: 监控全球新闻和宏观经济指标
- **技术分析师**: 使用技术指标（MACD、RSI等）检测交易模式

### 研究员团队
- 包括看多和看空研究员，通过辩论来平衡潜在收益和风险

### 交易员
- 综合分析师和研究员的报告，做出交易决策

### 风险管理和投资组合经理
- 持续评估投资组合风险，审批或拒绝交易提案

## 安装

```bash
# 创建虚拟环境
conda create -n tradingagents python=3.13
conda activate tradingagents

# 安装依赖
pip install -r requirements.txt
```

## 配置 API

需要 OpenAI API 和 Alpha Vantage API：

```bash
export OPENAI_API_KEY=your_openai_api_key
export ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key
```

或者在 `.env` 文件中配置。

## 使用

### CLI 方式

```bash
python -m cli.main
```

### Python 代码

```python
from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG

ta = TradingAgentsGraph(debug=True, config=DEFAULT_CONFIG.copy())
_, decision = ta.propagate("NVDA", "2024-05-10")
print(decision)
```

## 免责声明

本框架仅供研究用途，不构成任何投资建议。
