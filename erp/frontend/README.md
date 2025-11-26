# Frontend

Vite + React + TypeScript 管理后台，用于演示 B/S 架构下的 ERP 交互界面。

## 快速开始
```bash
npm install
npm run dev
```

## 主要功能
- 侧边导航：组织、流程、模块入口
- 仪表盘：展示组织列表、流程模板、实时状态
- Workflow Designer：加载后端 YAML 模板，预览状态机

API 基础地址默认 `http://localhost:8000`，可在 `src/lib/api.ts` 中修改。
