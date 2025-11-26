# Backend

FastAPI + SQLModel ERP 服务，提供组织、用户、流程脚本等通用接口。

## 环境准备
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 启动
```bash
uvicorn app.main:app --reload
```

## 主要模块
- `core`：配置、加密、常量
- `db`：SQLModel 会话与元数据
- `models` & `schemas`：ORM 与 Pydantic Schema
- `api.routes`：领域路由（auth、organizations、workflows）
- `services.workflow_engine`：解析 YAML 流程，供 API 与脚本共用
- `workflows/templates`：示例流程定义，可复制扩展

## 配置
通过 `.env` 或环境变量覆盖，可参见 `app/core/config.py`：
- `DATABASE_URL`（默认 `sqlite:///./erp.db`）
- `SECRET_KEY`
- `ACCESS_TOKEN_EXPIRE_MINUTES`

## 迁移
当前示例使用 SQLite + `SQLModel.metadata.create_all`。生产环境可接入 Alembic，由 `app/db/base.py` 导出 metadata。
