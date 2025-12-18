from pydantic import BaseModel
from typing import Optional
from enum import Enum


class BookStatus(str, Enum):
    available = "available"
    borrowed = "borrowed"
    reserved = "reserved"
    maintenance = "maintenance"


class BookBase(BaseModel):
    isbn: str
    title: str
    author: str
    category: str
    total_copies: int


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    category: Optional[str] = None
    status: Optional[BookStatus] = None
    total_copies: Optional[int] = None
    available_copies: Optional[int] = None


class BookResponse(BookBase):
    id: int
    status: BookStatus
    available_copies: int

    class Config:
        from_attributes = True
