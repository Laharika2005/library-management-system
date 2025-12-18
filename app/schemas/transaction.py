from pydantic import BaseModel
from enum import Enum
from datetime import datetime


class TransactionStatus(str, Enum):
    active = "active"
    returned = "returned"
    overdue = "overdue"


class TransactionCreate(BaseModel):
    book_id: int
    member_id: int


class TransactionResponse(BaseModel):
    id: int
    book_id: int
    member_id: int
    borrowed_at: datetime
    due_date: datetime
    returned_at: datetime | None
    status: TransactionStatus

    class Config:
        from_attributes = True
