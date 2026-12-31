"""Carga los datos de ejemplo en las colecciones libros y editores."""
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

carpeta = Path(__file__).resolve().parent
raiz = carpeta.parent
load_dotenv(raiz / ".env")

usar_atlas = True
uri = os.getenv("MONGODB_URI_ATLAS" if usar_atlas else "MONGODB_URI")
nombre_bd = os.getenv("MONGODB_NAME")
if not uri or not nombre_bd:
    raise ValueError("Configura la URI seleccionada y MONGODB_NAME en .env.")

with (carpeta / "sample_data.json").open(encoding="utf-8-sig") as archivo:
    datos = json.load(archivo)

with MongoClient(uri, serverSelectionTimeoutMS=10000) as cliente:
    cliente.admin.command("ping")
    db = cliente[nombre_bd]
    for nombre in ("editores", "libros"):
        documentos = datos[nombre]
        coleccion = db[nombre]
        ids = [doc["_id"] for doc in documentos]
        existentes = {
            doc["_id"] for doc in coleccion.find({"_id": {"$in": ids}}, {"_id": 1})
        }
        pendientes = [doc for doc in documentos if doc["_id"] not in existentes]
        if pendientes:
            resultado = coleccion.insert_many(pendientes)
            print(f"{nombre}: {len(resultado.inserted_ids)} insertados")
        else:
            print(f"{nombre}: los ejemplos ya existen")
