from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.api.deps import get_db
from app.models.organization import Organization
from app.schemas.organization import OrganizationCreate, OrganizationRead

router = APIRouter(prefix="/organizations", tags=["organizations"])


@router.get("/", response_model=List[OrganizationRead])
def list_organizations(db: Session = Depends(get_db)) -> List[OrganizationRead]:
    result = db.exec(select(Organization)).all()
    return [OrganizationRead.from_orm(item) for item in result]


@router.post("/", response_model=OrganizationRead)
def create_organization(payload: OrganizationCreate, db: Session = Depends(get_db)) -> OrganizationRead:
    existing = db.exec(select(Organization).where(Organization.code == payload.code)).first()
    if existing:
        raise HTTPException(status_code=400, detail="组织编码重复")

    org = Organization(**payload.model_dump())
    db.add(org)
    db.commit()
    db.refresh(org)
    return OrganizationRead.from_orm(org)
