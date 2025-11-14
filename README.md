# 🧪 Simple Online Judge (OJ)

一个轻量级、安全的在线判题系统（Online Judge）原型，支持用户提交代码并异步执行判题。适用于教学演示、编程练习平台或 OJ 系统入门学习。

> ✨ 基于 Python + FastAPI + Celery + Redis + Docker 容器沙箱  
> 🔒 用户代码在隔离环境中运行，防止恶意操作

---

## 🚀 功能特性

- ✅ 支持用户提交 Python 代码
- ✅ 异步判题（Celery + Redis 任务队列）
- ✅ 安全执行：本地Python执行 + 资源限制（CPU/内存/时间/网络）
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
| 执行环境 | 本地 Python 解释器 + 资源限制 |
| 数据库 | [SQLite](https://www.sqlite.org/index.html) |
| 部署 | [Docker Compose](https://docs.docker.com/compose/) |

---

## 📥 安装与部署

### 1. 克隆仓库

```bash
git clone https://github.com/yourusername/simple-oj.git
cd simple-oj
```

### 2. 使用 Docker Compose 部署

```bash
docker-compose up -d --build
```

### 3. 本地开发环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# Linux/MacOS
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动 Redis (需要本地安装)
redis-server

# 启动 Web 服务器
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# 启动 Celery worker (在另一个终端)
celery -A app.judge.tasks.celery_app worker --loglevel=info
```

---

## 📋 API 使用说明

### 1. 提交代码

**POST /api/submit**

参数：
- `code`: Python 代码字符串
- `language`: 编程语言 (目前仅支持 'python')

示例响应：
```json
{
  "submission_id": "uuid-string",
  "status": "submitted",
  "message": "代码已提交，等待判题"
}
```

### 2. 查询结果

**GET /api/result/{submission_id}**

示例响应：
```json
{
  "submission_id": "uuid-string",
  "status": "accepted",  // 或 "runtime_error", "time_limit_exceeded", "system_error"
  "output": "程序输出内容",
  "execution_time": 0.123
}
```

---

## 🔧 项目结构

```
simple-oj/
├── app/                      # 应用主目录
│   ├── judge/                # 判题相关模块
│   │   ├── runner.py         # 代码执行器
│   │   └── tasks.py          # Celery 任务定义
│   ├── main.py               # FastAPI 应用入口
│   ├── models.py             # 数据模型
│   ├── schemas.py            # 请求/响应模型
│   └── database.py           # 数据库配置
├── docker-compose.yml        # Docker Compose 配置
├── requirements.txt          # Python 依赖
└── static/                   # 静态文件
```

---

## 📝 注意事项

- 当前版本使用本地 Python 解释器执行代码，为安全起见，已添加资源限制
- 生产环境建议使用 Docker 容器进行代码隔离执行
- 系统默认限制：内存 64MB，CPU 时间 2秒

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件