from fastapi import FastAPI

app = FastAPI(
    title="Library Management System API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Library Management API is running"}
