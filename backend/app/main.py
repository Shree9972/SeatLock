
from fastapi import FastAPI
from sqlalchemy import text

from app.db.session import engine


app = FastAPI(
    title="SeatLock API",
    description="Cinema ticket reservation platform",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to SeatLock API"}


@app.get("/health/db")
def database_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"database": "connected"}
