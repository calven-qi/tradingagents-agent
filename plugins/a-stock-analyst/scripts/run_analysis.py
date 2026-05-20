#!/usr/bin/env python3
"""run_analysis.py — CLI entry point for TradingAgents A-stock deep analysis.

Usage:
    python run_analysis.py <stock_code> [date]

Examples:
    python run_analysis.py 601138
    python run_analysis.py 600674 2026-05-20
"""
import sys
import os

# Ensure project root is on path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from dotenv import load_dotenv
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))


def main():
    if len(sys.argv) < 2:
        print("用法: python run_analysis.py <股票代码> [日期]")
        print("示例: python run_analysis.py 601138")
        print("      python run_analysis.py 600674 2026-05-20")
        sys.exit(1)

    stock_code = sys.argv[1]
    trade_date = sys.argv[2] if len(sys.argv) > 2 else None

    from datetime import date
    if trade_date is None:
        trade_date = date.today().strftime("%Y-%m-%d")

    print(f"🔍 启动 TradingAgents 深度分析: {stock_code} @ {trade_date}")
    print(f"⏳ 预计耗时 ~5 分钟，共 7 分析师 + 多空辩论 + 风控辩论…")

    from tradingagents.default_config import DEFAULT_CONFIG
    from tradingagents.graph.trading_graph import TradingAgentsGraph

    config = {**DEFAULT_CONFIG}
    config.update({
        "llm_provider": os.getenv("TA_LLM_PROVIDER", "deepseek"),
        "deep_think_llm": os.getenv("TA_DEEP_MODEL", "deepseek-chat"),
        "quick_think_llm": os.getenv("TA_QUICK_MODEL", "deepseek-chat"),
        "output_language": "Chinese",
        "max_debate_rounds": int(os.getenv("TA_DEBATE_ROUNDS", "1")),
        "max_risk_discuss_rounds": int(os.getenv("TA_RISK_ROUNDS", "1")),
    })

    ta = TradingAgentsGraph(debug=False, config=config)
    final_state, decision = ta.propagate(stock_code, trade_date)

    print("\n" + "=" * 60)
    print(f"📊 最终决策: {decision}")
    print("=" * 60)

    # Print key sections
    plan = final_state.get("investment_plan", "")
    if plan:
        print("\n## 投资经理综合研判")
        print(plan[:2000])

    trader = final_state.get("trader_investment_plan", "")
    if trader:
        print("\n## 交易方案")
        print(trader[:1000])

    log_dir = os.path.expanduser(f"~/.tradingagents/logs/{stock_code}")
    print(f"\n📁 完整分析日志: {log_dir}")


if __name__ == "__main__":
    main()
