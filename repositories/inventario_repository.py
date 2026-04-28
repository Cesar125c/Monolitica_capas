# repositories/inventario_repository.py

import json, os

ARCHIVO_DATOS = "inventario.json"

def cargar_inventario():
    #Lee el archivo JSON y devuelve la lista de productos. Si no existe, retorna una lista vacía.

    if os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    return []

def guardar_inventario(lista_productos):
    # Guarda la lista de productos en el archivo JSON.
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        json.dump(lista_productos, archivo, indent=4, ensure_ascii=False)