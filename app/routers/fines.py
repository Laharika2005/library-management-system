from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models.fine import Fine
from app.models.transaction import Transaction
from app.schemas.fine import FineCreate, FinePay, FineResponse

router = APIRouter(prefix="/fines", tags=["Fines"])


@router.post("/", response_model=FineResponse, status_code=status.HTTP_201_CREATED)
def create_fine(data: FineCreate, db: Session = Depends(get_db)):
    txn = db.query(Transaction).filter(Transaction.id == data.transaction_id).first()
    if not txn:
        raise HTTPException(status_code=404, detail="Transaction not found")

    fine = Fine(
        member_id=data.member_id,
        transaction_id=data.transaction_id,
        amount=data.amount,
        paid_at=None
    )
    db.add(fine)
    db.commit()
    db.refresh(fine)
    return fine


@router.post("/{fine_id}/pay", response_model=FineResponse)
def pay_fine(fine_id: int, db: Session = Depends(get_db)):
    fine = db.query(Fine).filter(Fine.id == fine_id).first()
    if not fine:
        raise HTTPException(status_code=404, detail="Fine not found")

    if fine.paid_at:
        raise HTTPException(status_code=400, detail="Fine already paid")

    fine.paid_at = datetime.utcnow()
    db.commit()
    db.refresh(fine)
    return fine


@router.get("/unpaid", response_model=list[FineResponse])
def list_unpaid_fines(db: Session = Depends(get_db)):
    return db.query(Fine).filter(Fine.paid_at.is_(None)).all()
