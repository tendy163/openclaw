# XG-ai TypeScript Monorepo

基于TypeScript + Hono的6微服务架构，支持量化交易和AI聊天功能。

## 项目结构

```
xg-ai-typescript-monorepo/
├── packages/           # 共享包
│   ├── common/        # 通用工具和配置
│   ├── types/         # TypeScript类型定义
│   └── utils/         # 工具函数
├── services/          # 微服务
│   ├── auth/          # 认证服务 (端口: 3006)
│   ├── chat/          # 聊天服务 (端口: 3007)
│   ├── quant/         # 量化分析服务 (端口: 3008)
│   ├── client/        # 客户端服务 (端口: 3009)
│   ├── notify/        # 通知服务 (端口: 3010)
│   └── gateway/       # API网关 (端口: 3000)
├── apps/              # 应用
│   ├── admin/         # 管理后台
│   └── web/           # 用户界面
├── scripts/           # 脚本
├── docs/              # 文档
└── tests/             # 测试
```

## 技术栈

- **运行时**: Node.js 18+
- **语言**: TypeScript 5.3+
- **Web框架**: Hono 4.2+
- **数据库**: PostgreSQL 16 + Prisma ORM
- **缓存**: Redis 7
- **容器化**: Docker + Docker Compose
- **测试**: Vitest + Playwright + k6

## 快速开始

1. 安装依赖：
   ```bash
   npm install
   ```

2. 启动开发环境：
   ```bash
   npm run dev
   ```

3. 构建项目：
   ```bash
   npm run build
   ```

4. 运行测试：
   ```bash
   npm run test
   ```

## 端口分配

| 服务 | 端口 | 说明 |
|------|------|------|
| gateway-service | 3000 | API网关 |
| auth-service | 3006 | 认证服务 |
| chat-service | 3007 | 聊天服务 |
| quant-service | 3008 | 量化分析服务 |
| client-service | 3009 | 客户端服务 |
| notify-service | 3010 | 通知服务 |
| DeepSeek Mock | 3001 | 小策Mock服务 |
| Tushare Mock | 3002 | 小策Mock服务 |

## 开发约定

- 使用TypeScript严格模式
- 遵循ESLint代码规范
- 单元测试覆盖率 ≥87.5%
- 接口文档使用OpenAPI 3.0规范
- 提交前运行 lint 和 test

## 许可证

MIT