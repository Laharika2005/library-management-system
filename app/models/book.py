from sqlalchemy import Column, Integer, String, Enum
from app.database import Base
from app.models.enums import BookStatus

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    isbn = Column(String(20), unique=True, nullable=False)
    title = Column(String(200), nullable=False)
    author = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)

    status = Column(
        Enum(BookStatus),
        default=BookStatus.available,
        nullable=False
    )

    total_copies = Column(Integer, nullable=False)
    available_copies = Column(Integer, nullable=False)
