from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.member import Member
from app.schemas.member import MemberCreate, MemberResponse
from app.utils.dependencies import require_admin

router = APIRouter(prefix="/members", tags=["Members"])


@router.post("/", response_model=MemberResponse, dependencies=[Depends(require_admin)])
def create_member(member: MemberCreate, db: Session = Depends(get_db)):
    db_member = Member(**member.dict())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member


@router.get("/", response_model=list[MemberResponse], dependencies=[Depends(require_admin)])
def list_members(db: Session = Depends(get_db)):
    return db.query(Member).all()
