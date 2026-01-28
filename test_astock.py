from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG
from dotenv import load_dotenv

load_dotenv()

# 配置
config = DEFAULT_CONFIG.copy()
config["deep_think_llm"] = "gpt-4o-mini"
config["quick_think_llm"] = "gpt-4o-mini"
config["max_debate_rounds"] = 1

config["data_vendors"] = {
    "core_stock_apis": "yfinance",
    "technical_indicators": "yfinance",
    "fundamental_data": "openai",  # OpenAI 会搜索财务数据
    "news_data": "openai",         # OpenAI 会搜索新闻
}

# 初始化
ta = TradingAgentsGraph(debug=True, config=config)

# 分析贵州茅台 (上海: 600519.SS)
print("=" * 50)
print("开始分析 A股: 贵州茅台 (600519.SS)")
print("=" * 50)

_, decision = ta.propagate("600519.SS", "2026-01-08")
print("\n最终决策:")
print(decision)
