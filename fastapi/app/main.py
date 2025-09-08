from fastapi import FastAPI
from app.mongo_client import collection
from pydantic import BaseModel
from typing import List
from bson import ObjectId
from datetime import date


app = FastAPI()

# Modelo para la entrada de datos
class Estudiante(BaseModel):
    nombre: str
    fecha_nacimiento: date
    carrera: str

# Función auxiliar para convertir ObjectId a string
def estudiante_serializer(estudiante) -> dict:
    return {
        "id": str(estudiante["_id"]),
        "nombre": estudiante["nombre"],
        "fecha_nacimiento": estudiante["fecha_nacimiento"].strftime("%Y-%m-%d"),
        "carrera": estudiante["carrera"]
    }

# Endpoint: mostrar todos los estudiantes
@app.get("/estudiantes", response_model=List[dict])
def obtener_estudiantes():
    estudiantes = list(collection.find())
    return [estudiante_serializer(est) for est in estudiantes]

# Endpoint: insertar estudiante
@app.post("/estudiantes")
def insertar_estudiante(estudiante: Estudiante):
    nuevo_estudiante = {
        "nombre": estudiante.nombre,
        "fecha_nacimiento": estudiante.fecha_nacimiento,
        "carrera": estudiante.carrera
    }
    resultado = collection.insert_one(nuevo_estudiante)
    return {"mensaje": "Estudiante insertado", "id": str(resultado.inserted_id)}



@app.get("/")
def read_root():
    return {"message": "FastAPI conectado a MongoDB"}

@app.get("/items")
def get_items():
    items = list(collection.find())
    return {"items": items}

@app.post("/items")
def add_item(item: dict):
    collection.insert_one(item)
    return {"message": "Item added successfully"}
