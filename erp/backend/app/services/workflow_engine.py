"""YAML 工作流编排引擎，供 API 及脚本共用。"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List

import yaml

REQUIRED_ROOT_KEYS = {"meta", "states", "transitions"}


class WorkflowEngine:
    def __init__(self, template_dir: Path | None = None) -> None:
        root = Path(__file__).resolve().parent.parent
        self.template_dir = template_dir or root / "workflows" / "templates"

    # ---------- 模板操作 ----------
    def list_templates(self) -> List[str]:
        if not self.template_dir.exists():
            return []
        return sorted([p.name for p in self.template_dir.glob("*.y*ml")])

    def load_template(self, name: str) -> Dict[str, Any] | None:
        path = self._resolve_template_path(name)
        if not path or not path.exists():
            return None
        with path.open("r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle) or {}
        self.validate(data)
        return data

    def _resolve_template_path(self, name: str) -> Path | None:
        candidate = Path(name)
        if candidate.exists():
            return candidate
        normalized = name if name.endswith(('.yaml', '.yml')) else f"{name}.yaml"
        return self.template_dir / normalized

    # ---------- 校验与执行 ----------
    def validate(self, definition: Dict[str, Any]) -> None:
        missing = REQUIRED_ROOT_KEYS - definition.keys()
        if missing:
            raise ValueError(f"缺少必须节点: {', '.join(sorted(missing))}")
        states = definition.get("states", {})
        for transition in definition.get("transitions", []):
            source = transition.get("from")
            target = transition.get("to")
            if source not in states:
                raise ValueError(f"状态 {source} 未在 states 中定义")
            if target not in states:
                raise ValueError(f"状态 {target} 未在 states 中定义")

    def simulate(self, definition: Dict[str, Any], payload: Dict[str, Any] | None = None) -> Iterable[str]:
        self.validate(definition)
        current = definition["meta"].get("start_state")
        if current not in definition["states"]:
            raise ValueError("起始状态未在 states 中声明")
        yield current
        transitions = definition.get("transitions", [])
        while True:
            next_state = self._next_state(current, transitions, payload)
            if not next_state:
                break
            yield next_state
            current = next_state

    def _next_state(self, current: str, transitions: List[Dict[str, Any]], payload: Dict[str, Any] | None) -> str | None:
        payload = payload or {}
        for transition in transitions:
            if transition.get("from") != current:
                continue
            condition = transition.get("condition")
            if condition:
                context = {"payload": payload}
                if not eval(condition, {"__builtins__": {}}, context):  # noqa: S307 - 条件由管理员提供
                    continue
            return transition.get("to")
        return None
