# 🧪 Simple Online Judge (OJ)

一个轻量级、安全的在线判题系统（Online Judge）原型，支持用户提交代码并异步执行判题。适用于教学演示、编程练习平台或 OJ 系统入门学习。

> ✨ 基于 Python + FastAPI + Celery + Redis + Docker 容器沙箱  
> 🔒 用户代码在隔离环境中运行，防止恶意操作

---

## 🚀 功能特性

- ✅ 支持用户提交 Python 代码
- ✅ 异步判题（Celery + Redis 任务队列）
- ✅ 安全执行：Docker 容器隔离 + 资源限制（CPU/内存/时间/网络）
- ✅ RESTful API 接口（提交 & 查询结果）
- ✅ 轻量 SQLite 存储（可替换为 PostgreSQL/MySQL）
- ✅ 一键部署：Docker Compose 编排

> 💡 当前仅支持 Python，但架构易于扩展至 C/C++、Java、Go 等语言。

---

## 🛠 技术栈

| 组件 | 技术 |
|------|------|
| Web 框架 | [FastAPI](https://fastapi.tiangolo.com/) |
| 任务队列 | [Celery](https://docs.celeryq.dev/) + [Redis](https://redis.io/) |
| 执行环境 | [Docker](https://www.docker.com/) 容器沙箱 |
| 数