# 通用B/S ERP 项目

本项目提供一个可扩展的浏览器/服务器（B/S）架构 ERP 骨架，涵盖组织管理、用户权限、基础业务模块以及可二次开发的流程编排脚本。目录结构：

```
erp/
  backend/        # FastAPI + SQLModel 服务
  frontend/       # Vite + React 管理端
  scripts/        # 二次开发/流程脚本工具
```

## 核心特性
- **模块化服务**：业务域（组织、工作流等）通过独立路由和服务层解耦。
- **流程脚本**：YAML 定义流程，统一经 `workflow_engine` 校验/执行，可快速二次开发。
- **前后端分离**：Backend 提供 REST API，Frontend 通过统一 API 客户端访问。
- **可部署性**：依赖轻量（FastAPI + SQLite + Vite），适合快速 PoC 及后续扩展。

## 开发指南
1. **后端**
   ```bash
   cd backend
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
2. **前端**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
3. **流程脚本**
   ```bash
   cd scripts
   python workflow_runner.py workflows/templates/sales_order.yaml
   ```

更多细节请分别参阅 `backend/README.md`、`frontend/README.md` 与 `scripts/README.md`。
