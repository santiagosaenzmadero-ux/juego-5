
from fastapi import FastAPI

app = FastAPI()

# Página principal
@app.get("/")
def inicio():
    return {"mensaje": "Hola mundo"}

# Lista de usuarios
@app.get("/usuarios")
def obtener_usuarios():
    return [
        {"id": 1, "nombre": "Ana"},
        {"id": 2, "nombre": "Luis"},
        {"id": 3, "nombre": "Santiago"}
    ]
