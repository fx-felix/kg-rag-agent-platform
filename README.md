# KG-RAG Agent Platform

一个面向学习与简历展示的“大模型应用工程项目”，目标是构建基于 `LangChain + LangGraph + RAG + Function Calling + MCP + Milvus` 的知识图谱构建与问答平台。

## 项目定位

这个项目不是一次性 Demo，而是一个可运行、可迭代、可持续扩展的工程骨架，后续将围绕以下能力持续演进：

- RAG 检索与检索优化
- LangGraph Agent / Workflow 编排
- Function Calling 工具调用
- MCP 协议扩展与工具暴露
- Prompt Engineering 与结构化输出约束
- Milvus / Weaviate 向量库抽象
- 知识图谱构建与图谱问答

## 当前技术栈

- Python
- FastAPI
- Pydantic Settings
- LangChain
- LangGraph
- Milvus
- Pytest
- Docker Compose

## 当前已实现内容

- FastAPI 项目初始化
- 分层目录结构与模块边界设计
- 基础配置管理与 `.env` 模板
- 健康检查接口 `GET /health`
- RAG / KG / Agent / Tools / MCP 的占位模块入口
- Milvus 默认后端与 Weaviate 预留抽象
- 初版 README 与架构说明文档
- Docker Compose 初始占位配置

## 目录结构

```text
.
├── app
│   ├── api            # FastAPI 路由层
│   ├── core           # 配置、日志、基础设施
│   ├── rag            # RAG 检索与向量库抽象
│   ├── kg             # 知识图谱构建流程入口
│   ├── agent          # LangGraph Agent / Workflow 入口
│   ├── tools          # Function Calling 工具注册与管理
│   ├── mcp            # MCP 协议扩展入口
│   ├── models         # Pydantic 数据模型
│   └── services       # 业务服务层
├── docs               # 架构与设计文档
├── tests              # 测试
├── .env.example
├── docker-compose.yml
└── requirements.txt
```

## 启动方式

### 1. 创建虚拟环境并安装依赖

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 准备环境变量

```bash
copy .env.example .env
```

### 3. 启动服务

```bash
uvicorn app.main:app --reload
```

启动后可访问：

- API: [http://localhost:8000](http://localhost:8000)
- Docs: [http://localhost:8000/docs](http://localhost:8000/docs)
- Health: [http://localhost:8000/health](http://localhost:8000/health)

## Docker Compose

当前 `docker-compose.yml` 提供了 API + Milvus 相关基础占位，适合作为本地开发起点。后续可以再补：

- 独立的 embedding / rerank 服务
- 文档解析服务
- 图数据库或图谱存储组件
- 观测与 tracing 组件

## 后续迭代路线

### 阶段 1：工程骨架与最小可运行系统

- 完成基础应用结构
- 统一配置管理
- 健康检查与基础测试

### 阶段 2：RAG MVP

- 文档上传、切分、向量化、入库
- Milvus 检索链路打通
- 基础问答接口

### 阶段 3：知识图谱构建流程

- 实体抽取
- 关系抽取
- 三元组生成、校验、融合
- 图谱入库与查询

### 阶段 4：LangGraph Agent + Function Calling

- 基于状态图编排问答流程
- 工具选择与工具调用
- 结构化输出与错误恢复

### 阶段 5：MCP 扩展与高级检索优化

- 暴露 MCP 工具
- 混合检索、重排、召回评估
- 多数据源接入

## 简历表达建议

这个项目后续适合突出以下工程点：

- 设计并实现基于 FastAPI 的大模型应用后端骨架
- 基于 LangChain / LangGraph 构建可编排的 Agent 工作流
- 实现面向 Milvus 的 RAG 检索链路，并预留 Weaviate 抽象切换能力
- 设计知识图谱构建流程，覆盖实体/关系抽取与三元组融合
- 通过 Function Calling 与 MCP 扩展工具调用能力

