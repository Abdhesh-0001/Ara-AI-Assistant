from fastapi import FastAPI

app = FastAPI(title="Ara Backend")

@app.get("/health")
def health():
    return {"status": "ok", "service": "ara-backend"}

@app.get("/items/{item_id}")
def get_item(item_id: int, verbose: bool = False):
    response = {"item_id": item_id}
    if verbose:
        response["message"] = "Verbose mode is off"
    return response

from sqlalchemy import text
from db import engine

@app.get("/db-check")
def db_check():
    with engine.connect() as conn:
        version = conn.execute(text("SELECT version()")).scalar()
    return {"database": "connected", "version": version}