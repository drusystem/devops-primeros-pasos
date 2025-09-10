from fastapi import FastAPI

app = FastAPI()

# Endpoint raíz
@app.get("/")
def read_root():
    return {"message": "Hola, FastAPI está funcionando 🚀"}

# Endpoint con parámetro fijo
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}

# Endpoint tipo POST
@app.post("/items/")
def create_item(item: dict):
    return {"message": "Item creado", "data": item}
