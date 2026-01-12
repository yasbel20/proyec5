from fastapi import FastAPI

app = FastAPI(title="Mi API", version="0.1.0")

@app.get("/")
def root():
    return {"message": "API lista 🚀"}

@app.get("/saludo/{nombre}")
def saludo(nombre: str):
    return {"hola": nombre}
