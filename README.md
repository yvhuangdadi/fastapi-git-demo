# fastapi-git-demo

基于 FastAPI 的 Git 协作实践项目，托管于 GitHub 组织 `yvhuangdadi`。

## 环境要求

- Python 3.13.14
- Git 2.56.1.windows.2
- FastAPI 0.170.1 / Uvicorn 0.58.0

## 安装与启动

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

服务默认监听 `127.0.0.1:8000`，接口文档地址为 `http://127.0.0.1:8000/docs`。

## 接口列表

| 路径 | 说明 |
| --- | --- |
| `/` | 返回欢迎信息 |
| `/health` | 健康检查 |
| `/item/{name}` | 返回传入的 item 名称 |
| `/version` | 版本信息（由协作者 TeamMate 在 `feature/add-version` 分支新增） |

## 常用 Git 命令

```bash
git status
git add .
git commit -m "feat: xxx"
git push -u origin main
git pull origin main
git checkout -b feature/xxx
```
