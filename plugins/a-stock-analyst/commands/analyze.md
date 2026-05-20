---
description: A股个股深度多Agent分析 — 7分析师+Bull/Bear辩论+风控评估
argument-hint: '<股票代码> [日期]'
allowed-tools: Bash, Read
---

对指定A股标的执行 TradingAgents 多Agent深度分析。

## 用法

```
/astock:analyze <股票代码> [日期]
```

- 股票代码：6位数字（如 601138、002335）
- 日期：可选，YYYY-MM-DD格式，默认最近交易日

## 示例

```
/astock:analyze 601138
/astock:analyze 600674 2026-05-20
```

## 执行

分析脚本位于 `scripts/run_analysis.py`，依赖 `.venv` 中的 Python 环境。

如果 `.venv` 不存在，先执行：
```bash
cd "${CLAUDE_PLUGIN_ROOT}/../.." && python3.12 -m venv .venv && .venv/bin/pip install -e .
```

配置 `.env` 文件（LLM API Key）后运行：
```bash
cd "${CLAUDE_PLUGIN_ROOT}/../.." && .venv/bin/python scripts/run_analysis.py "$ARGUMENTS"
```

## 注意事项

- 每次分析约需5分钟，30-50次LLM调用
- 需要有效的 LLM API Key（支持 DeepSeek/MiniMax/OpenAI/Anthropic 等9个供应商）
- 分析结果同时保存为 JSON 日志到 `~/.tradingagents/logs/`
