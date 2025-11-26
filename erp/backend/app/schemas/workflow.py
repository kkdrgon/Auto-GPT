from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class WorkflowBase(BaseModel):
    name: str
    version: str = "v1"
    category: str = "core"
    description: Optional[str] = None
    definition: Dict[str, Any] = Field(default_factory=dict)
    is_active: bool = True


class WorkflowCreate(WorkflowBase):
    pass


class WorkflowRead(WorkflowBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
