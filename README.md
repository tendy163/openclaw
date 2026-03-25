# OpenClaw

OpenClaw - 权限控制的量化交易API平台

## 项目概述

OpenClaw是一个基于FastAPI的量化交易API平台，集成了Tushare Pro数据接口，支持多租户权限控制和API访问管理。

## 主要特性

- 🔐 **四级权限体系**: VIP/标准/试用/公开，精细化权限控制
- 📊 **Tushare Pro集成**: 完整的金融数据API接口
- 🏢 **多租户架构**: 支持多用户独立数据隔离
- ⚡ **高性能**: 基于FastAPI和异步编程
- 🚀 **容器化部署**: Docker和Supervisor支持
- 📈 **监控告警**: 实时服务监控和告警

## 技术栈

- **后端**: Python 3.11+, FastAPI, SQLAlchemy, PostgreSQL
- **认证**: JWT, OAuth2
- **部署**: Docker, Supervisor, Nginx
- **监控**: Prometheus, Grafana
- **CI/CD**: GitHub Actions

## 快速开始

### 环境要求

- Python 3.11+
- PostgreSQL 13+
- Redis 6+ (可选，用于缓存)

### 安装

```bash
# 克隆仓库
git clone https://github.com/tendy163/openclaw.git
cd openclaw

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑.env文件，设置数据库连接等

# 运行应用
uvicorn app.main:app --host 0.0.0.0 --port 9000
```

## 项目结构

```
openclaw/
├── app/
│   ├── main.py           # FastAPI应用入口
│   ├── api/             # API路由模块
│   ├── core/            # 核心配置和工具
│   ├── models/          # 数据模型
│   ├── schemas/         # Pydantic模型
│   └── services/        # 业务逻辑服务
├── tests/               # 测试用例
├── requirements.txt     # Python依赖
├── Dockerfile          # Docker配置
└── docker-compose.yml  # Docker Compose配置
```

## 部署

详细部署指南请参考 [deployment/README.md](deployment/README.md)

## API文档

启动服务后访问：
- Swagger UI: http://localhost:9000/docs
- ReDoc: http://localhost:9000/redoc

## 许可证

MIT License
