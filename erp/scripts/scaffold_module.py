"""为业务团队快速生成ERP模块骨架。"""
from __future__ import annotations

import argparse
import keyword
import sys
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]
APP_ROOT = ROOT / "backend" / "app"


def camelize(value: str) -> str:
    return "".join(part.capitalize() for part in value.split("_"))


def validate_identifier(value: str) -> str:
    if not value.isidentifier() or keyword.iskeyword(value):
        raise argparse.ArgumentTypeError("请输入合法的Python标识符，例如 inventory")
    return value


def write_file(path: Path, content: str, force: bool) -> None:
    if path.exists() and not force:
        raise SystemExit(f"文件 {path} 已存在，使用 --force 覆盖")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def render_schema(module: str) -> str:
    class_name = camelize(module)
    return dedent(
        f"""
        from __future__ import annotations

        from datetime import datetime

        from pydantic import BaseModel


        class {class_name}Base(BaseModel):
            name: str
            description: str | None = None


        class {class_name}Create({class_name}Base):
            pass


        class {class_name}Read({class_name}Base):
            id: int
            created_at: datetime = datetime.utcnow()
        """
    ).strip() + "\n"


def render_route(module: str, resource: str, display_name: str) -> str:
    class_name = camelize(module)
    return dedent(
        f"""
        from __future__ import annotations

        from fastapi import APIRouter, Depends
        from sqlmodel import Session

        from app.api.deps import get_db
        from app.schemas.{module} import {class_name}Read

        router = APIRouter(prefix="/{resource}", tags=["{display_name}"])


        @router.get("/")
        def list_{resource}(db: Session = Depends(get_db)) -> list[{class_name}Read]:
            """示例列表接口，开发者可在此接入真实逻辑。"""

            return []
        """
    ).strip() + "\n"


def render_service(module: str) -> str:
    class_name = camelize(module)
    return dedent(
        f"""
        from __future__ import annotations

        from sqlmodel import Session


        class {class_name}Service:
            def __init__(self, db: Session) -> None:
                self.db = db

            def list(self) -> list[dict]:
                return []
        """
    ).strip() + "\n"


def scaffold(module: str, display_name: str, resource: str, force: bool) -> None:
    schema_path = APP_ROOT / "schemas" / f"{module}.py"
    route_path = APP_ROOT / "api" / "routes" / f"{module}.py"
    service_path = APP_ROOT / "modules" / module / "service.py"

    write_file(schema_path, render_schema(module), force)
    write_file(route_path, render_route(module, resource, display_name), force)
    write_file(service_path, render_service(module), force)

    print("✅ Scaffold 完成：")
    print(f" - {schema_path.relative_to(ROOT)}")
    print(f" - {route_path.relative_to(ROOT)}")
    print(f" - {service_path.relative_to(ROOT)}")


def main(argv: list[str]) -> None:
    parser = argparse.ArgumentParser(description="ERP 模块脚手架")
    parser.add_argument("module", type=validate_identifier, help="模块英文名，例如 inventory")
    parser.add_argument("--name", default="自定义模块", help="模块中文名")
    parser.add_argument("--resource", default="resource", help="API 路由名")
    parser.add_argument("--force", action="store_true", help="若文件存在则覆盖")
    args = parser.parse_args(argv)

    scaffold(args.module, args.name, args.resource, args.force)


if __name__ == "__main__":
    main(sys.argv[1:])
