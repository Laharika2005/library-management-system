from fastapi import FastAPI
from app.database import engine, Base

from app.routers import books, members, transactions, auth

app = FastAPI(title="Library Management System")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(auth.router)
app.include_router(books.router)
app.include_router(members.router)
app.include_router(transactions.router)


@app.get("/")
def root():
    return {"message": "Library Management API running"}
