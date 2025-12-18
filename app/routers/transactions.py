from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.database import get_db
from app.models.book import Book
from app.models.member import Member
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionResponse

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/", response_model=TransactionResponse)
def borrow_book(
    data: TransactionCreate,
    db: Session = Depends(get_db)
):
    book = db.query(Book).filter(Book.id == data.book_id).first()
    member = db.query(Member).filter(Member.id == data.member_id).first()

    if not book or not member:
        raise HTTPException(status_code=404, detail="Book or Member not found")

    if book.available_copies <= 0:
        raise HTTPException(status_code=400, detail="No copies available")

    transaction = Transaction(
        book_id=book.id,
        member_id=member.id,
        borrowed_at=datetime.utcnow(),
        due_date=datetime.utcnow() + timedelta(days=14),
        status="active"
    )

    book.available_copies -= 1

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return transaction


@router.post("/{transaction_id}/return", response_model=TransactionResponse)
def return_book(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    if transaction.status != "active":
        raise HTTPException(status_code=400, detail="Book already returned")

    transaction.status = "returned"
    transaction.returned_at = datetime.utcnow()

    book = db.query(Book).filter(Book.id == transaction.book_id).first()
    book.available_copies += 1

    db.commit()
    db.refresh(transaction)

    return transaction
