FROM python:3.12-slim

WORKDIR /app

# 系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Python 依赖
COPY pyproject.toml requirements.txt ./
RUN pip install --no-cache-dir -e . 2>/dev/null || pip install --no-cache-dir -r requirements.txt

# 应用代码
COPY tradingagents/ ./tradingagents/
COPY plugins/ ./plugins/
COPY .env.example ./

# 创建数据目录
RUN mkdir -p /root/.tradingagents/{logs,cache,memory}

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

ENTRYPOINT ["python", "plugins/a-stock-analyst/scripts/run_analysis.py"]
