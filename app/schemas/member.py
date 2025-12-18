from pydantic import BaseModel, EmailStr
from enum import Enum
from typing import Optional


class MemberStatus(str, Enum):
    active = "active"
    suspended = "suspended"


class MemberBase(BaseModel):
    name: str
    email: EmailStr
    membership_number: str


class MemberCreate(MemberBase):
    pass


class MemberUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    status: Optional[MemberStatus] = None


class MemberResponse(MemberBase):
    id: int
    status: MemberStatus

    class Config:
        from_attributes = True
