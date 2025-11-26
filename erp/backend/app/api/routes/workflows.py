from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.api.deps import get_db
from app.models.workflow import WorkflowDefinition
from app.schemas.workflow import WorkflowCreate, WorkflowRead
from app.services.workflow_engine import WorkflowEngine

router = APIRouter(prefix="/workflows", tags=["workflows"])
engine = WorkflowEngine()


@router.get("/", response_model=List[WorkflowRead])
def list_workflows(db: Session = Depends(get_db)) -> List[WorkflowRead]:
    items = db.exec(select(WorkflowDefinition)).all()
    return [WorkflowRead.from_orm(item) for item in items]


@router.post("/", response_model=WorkflowRead)
def create_workflow(payload: WorkflowCreate, db: Session = Depends(get_db)) -> WorkflowRead:
    workflow = WorkflowDefinition(**payload.model_dump())
    db.add(workflow)
    db.commit()
    db.refresh(workflow)
    return WorkflowRead.from_orm(workflow)


@router.get("/templates", response_model=List[str])
def list_templates() -> List[str]:
    return engine.list_templates()


@router.get("/templates/{name}")
def load_template(name: str) -> dict:
    definition = engine.load_template(name)
    if not definition:
        raise HTTPException(status_code=404, detail="模板不存在")
    return definition
