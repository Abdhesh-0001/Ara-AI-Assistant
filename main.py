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