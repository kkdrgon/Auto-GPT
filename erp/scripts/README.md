# Scripts

辅助脚本，帮助二次开发者快速扩展模块或验证流程。

## scaffold_module.py
根据模块名生成基础的 Schema、路由与服务骨架。
```bash
python scaffold_module.py inventory --name "库存管理" --resource "items"
```
生成内容：
- `backend/app/schemas/inventory.py`
- `backend/app/api/routes/inventory.py`
- `backend/app/modules/inventory/service.py`

## workflow_runner.py
加载 YAML 流程并模拟状态迁移，可验证条件脚本。
```bash
python workflow_runner.py ../backend/app/workflows/templates/sales_order.yaml \
  --payload '{"amount": 30000}'
```
