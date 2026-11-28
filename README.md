# FastAPIDemo · 法务服务首页

一个用 **FastAPI** 搭建的静态页面示例项目：后端使用 FastAPI 提供路由，前端为一个「正义法务 · 专业法律服务」品牌首页（HTML + CSS）。

## 功能特性

- 使用 FastAPI 构建 Web 服务
- 通过 `StaticFiles` 挂载静态资源目录（CSS / JS / 图片等）
- 根路由 `/` 返回前端首页 `index.html`
- 使用 `uvicorn` 启动，支持热重载（`reload`）

## 技术栈

- [FastAPI](https://fastapi.tiangolo.com/) — Python Web 框架
- [Uvicorn](https://www.uvicorn.org/) — ASGI 服务器
- HTML + CSS（前端静态页面）

## 目录结构

```
FastAPIDemo/
├── main.py              # FastAPI 入口：路由 + 静态目录挂载
├── static/
│   └── index.html       # 前端首页（法务服务品牌页）
├── requirements.txt     # 依赖清单
└── README.md
```

## 快速开始

### 1. 创建虚拟环境（可选，推荐）

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
```

### 2. 安装依赖

```bash
pip install fastapi uvicorn
```

### 3. 启动服务

```bash
python main.py
```

启动后访问：<http://127.0.0.1:8001>

也可以用 uvicorn 命令直接启动：

```bash
uvicorn main:app --host 127.0.0.1 --port 8001 --reload
```

## 接口说明

| 方法 | 路径 | 说明 |
|------|------|------|
| GET  | `/`  | 返回前端首页 `index.html` |

静态资源通过 `/static/*` 路径访问（已用 `StaticFiles` 挂载）。

## 许可证

仅用于学习练习。
