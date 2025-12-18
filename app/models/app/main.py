from fastapi import FastAPI
from app.database import engine, Base

# IMPORT MODELS SO SQLALCHEMY CAN SEE THEM
from app.models.book import Book
from app.models.member import Member
from app.models.transaction import Transaction
from app.models.fine import Fine

app = FastAPI(title="Library Management System")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Library Management API running"}
