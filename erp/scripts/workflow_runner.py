"""命令行工具：加载并模拟 ERP 工作流。"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND_PATH = ROOT / "backend"
sys.path.append(str(BACKEND_PATH))

from app.services.workflow_engine import WorkflowEngine  # noqa: E402


def parse_payload(raw: str | None) -> dict:
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:  # pragma: no cover - CLI 校验
        raise SystemExit(f"payload 不是合法 JSON: {exc}") from exc


def load_definition(target: str, engine: WorkflowEngine) -> dict:
    path = Path(target)
    if path.exists():
        definition = engine.load_template(str(path))
    else:
        definition = engine.load_template(target)
    if not definition:
        raise SystemExit(f"未找到模板 {target}")
    return definition


def main() -> None:
    parser = argparse.ArgumentParser(description="工作流模拟器")
    parser.add_argument("target", help="模板名称或yaml路径")
    parser.add_argument("--payload", help="JSON 字符串，将传入条件脚本")
    args = parser.parse_args()

    engine = WorkflowEngine()
    payload = parse_payload(args.payload)
    definition = load_definition(args.target, engine)

    print(f"🚀 工作流: {definition['meta']['name']} ({definition['meta'].get('version')})")
    print(f"描述: {definition['meta'].get('description', '-')}")
    print("执行轨迹：")
    for step in engine.simulate(definition, payload):
        print(f" -> {step}")


if __name__ == "__main__":
    main()
