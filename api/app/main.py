import os

import psycopg
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import files

app = FastAPI()

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

DATABASE_URL = (
    f"dbname=ach_dashboard user={POSTGRES_USER} "
    f"password={POSTGRES_PASSWORD} host=postgres port=5432"
)

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(files.router)

@app.get("/")
async def read_root():
    return {"message": "Hello World!"}

@app.get("/health/status")
async def health_status():
    with psycopg.connect(DATABASE_URL) as conn:
        rows = conn.execute("SELECT id, status FROM health_check").fetchall()
        return [{"id": row[0], "status": row[1]} for row in rows]