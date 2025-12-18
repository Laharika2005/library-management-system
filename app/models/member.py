from sqlalchemy import Column, Integer, String, Enum
from app.database import Base
from app.models.enums import MemberStatus

class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    membership_number = Column(String(50), unique=True, nullable=False)

    status = Column(
        Enum(MemberStatus),
        default=MemberStatus.active,
        nullable=False
    )
