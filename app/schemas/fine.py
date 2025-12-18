from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class FineCreate(BaseModel):
    member_id: int
    transaction_id: int
    amount: float


class FinePay(BaseModel):
    paid_at: Optional[datetime] = None


class FineResponse(BaseModel):
    id: int
    member_id: int
    transaction_id: int
    amount: float
    paid_at: Optional[datetime]

    class Config:
        from_attributes = True
