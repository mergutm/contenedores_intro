from fastapi import FastAPI
from pymongo import MongoClient
import os

app = FastAPI()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
client = MongoClient(MONGO_URL)
db = client["testdb"]
collection = db["items"]

@app.get("/")
def read_root():
    return {"message": "FastAPI conectado a MongoDB"}

@app.post("/add/{name}")
def add_item(name: str):
    collection.insert_one({"name": name})
    return {"message": f"Item {name} agregado"}

@app.get("/items")
def get_items():
    items = list(collection.find({}, {"_id": 0}))
    return {"items": items}
