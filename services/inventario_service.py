# services/inventario_service.py

from repositories.inventario_repository import cargar_inventario, guardar_inventario

# Lista en memoria cargada al iniciar el sistema
inventario = cargar_inventario()

def obtener_productos():
    # Retorna todos los productos del inventario
    return inventario

def producto_existe(nombre):
    # Verifica si ya existe un producto con el mismo nombre
    return any(p["nombre"].lower() == nombre.lower() for p in inventario)

def agregar_producto(nombre, cantidad, precio):
    # Agrega un nuevo producto al inventario
    inventario.append({
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    })
    guardar_inventario(inventario)

def eliminar_producto(nombre):
    # Elimina un producto por su nombre
    global inventario
    inventario = [p for p in inventario if p["nombre"] != nombre]
    guardar_inventario(inventario)

def obtener_producto(nombre):
    # Busca un producto específico por nombre
    return next((p for p in inventario if p["nombre"] == nombre), None)

def actualizar_producto(nombre_original, nuevo_nombre, cantidad, precio):
    # Modifica los datos de un producto existente
    producto = obtener_producto(nombre_original)
    if producto:
        producto["nombre"] = nuevo_nombre
        producto["cantidad"] = cantidad
        producto["precio"] = precio
        guardar_inventario(inventario)