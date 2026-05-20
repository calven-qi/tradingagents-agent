# A股多Agent深度投研分析

基于 [TradingAgents-Astock](https://github.com/simonlin1212/TradingAgents-astock) 的 Claude Code 插件封装。7个AI分析师协作，通过Bull/Bear辩论和三方风控辩论，对A股标的进行全方位深度分析。

## 架构

```
用户输入: 6位A股代码 + 日期
        ↓
┌──────────────────────────────────────┐
│  7 个 Analyst 并行生成研报              │
│  市场 | 舆情 | 新闻 | 基本面             │
│  政策 | 游资追踪 | 解禁监控 (A股特化)     │
├──────────────────────────────────────┤
│  Quality Gate → 过滤数据不足的报告       │
├──────────────────────────────────────┤
│  Bull vs Bear 多空辩论                  │
├──────────────────────────────────────┤
│  Research Manager → 综合研判            │
├──────────────────────────────────────┤
│  Trader → 交易方案 (T+1/涨跌停约束)      │
├──────────────────────────────────────┤
│  三方风控辩论: Aggressive vs             │
│  Conservative vs Neutral                │
├──────────────────────────────────────┤
│  Portfolio Manager → 最终决策            │
│  → Buy / Hold / Sell + 仓位 + 价位      │
└──────────────────────────────────────┘
```

## 快速开始

### 1. 安装

```bash
git clone https://github.com/calven-qi/tradingagents-agent.git
cd tradingagents-agent
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 2. 配置LLM

```bash
cp .env.example .env
# 编辑 .env，填入你的 DeepSeek/MiniMax/Anthropic API Key
```

### 3. 运行分析

```bash
python plugins/a-stock-analyst/scripts/run_analysis.py 601138
```

### 4. Claude Code 插件安装

```bash
# 在 Claude Code 中：
/plugin marketplace add calven-qi/tradingagents-agent
/plugin install a-stock-analyst@calven-tradingagents

# 然后使用：
/astock:analyze 601138
```

## 数据源

全部免费直连，零API Key依赖：

| 来源 | 提供内容 |
|------|---------|
| mootdx (TCP 7709) | OHLCV K线、财务快照 |
| 腾讯财经 | PE/PB/市值/换手率 |
| 东方财富 | 龙虎榜、限售解禁、板块行情、资金流向 |
| 新浪财经 | K线历史、财报三表 |
| 同花顺 | EPS一致预期 |
| 财联社 | 全球财经快讯 |

## LLM 供应商

支持9个供应商：DeepSeek / MiniMax / 智谱GLM / 通义千问 / OpenAI / Anthropic / Google Gemini / xAI / Ollama

推荐 DeepSeek（性价比最高）或 MiniMax（国内直连）。

## 与Bridge的分工

| 场景 | 工具 |
|------|------|
| 快速方向判断、支撑/压力位 | Bridge (飞书bot, 单次LLM调用) |
| **深度全面分析、操作决策** | **本Agent (30-50次LLM调用)** |

## Docker部署

```bash
docker build -t tradingagents-agent .
docker run -e DEEPSEEK_API_KEY=sk-xxx tradingagents-agent 601138
```

## 免责声明

本项目仅供学习研究与技术演示，不构成任何投资建议。投资决策请咨询持牌专业机构。股市有风险，投资需谨慎。
