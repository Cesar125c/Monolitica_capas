# controllers/inventario_controller.py

from flask import render_template, request, redirect
from services.inventario_service import *

# Credenciales del administrador
ADMIN_USUARIO = "admin"
ADMIN_PASSWORD = "12345678"

# Variable global que simula sesión
sesion_activa = False

def inicio():
    # Muestra la página principal del sistema. Solo permite acceso si el usuario está logueado.
    global sesion_activa

    if not sesion_activa:
        return redirect("/login")

    productos = obtener_productos()
    return render_template("index.html", productos=productos)


def login():
    # Controla el inicio de sesión del administrador.
    # Verifica usuario y contraseña.
    global sesion_activa

    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        if usuario == ADMIN_USUARIO and password == ADMIN_PASSWORD:
            sesion_activa = True
            return redirect("/")

        return redirect("/login")

    return render_template("login.html")


def logout():
    # Cierra la sesión del usuario.
    global sesion_activa
    sesion_activa = False
    return redirect("/login")


def agregar():
    # Recibe datos del formulario y agrega un nuevo producto.
    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    precio = request.form["precio"]

    # Validaciones básicas
    if not nombre or not cantidad or not precio:
        return redirect("/")

    try:
        cantidad = int(cantidad)
        precio = float(precio)
    except:
        return redirect("/")

    if producto_existe(nombre):
        return redirect("/")

    agregar_producto(nombre, cantidad, precio)
    return redirect("/")


def eliminar(nombre):
    # Elimina un producto del inventario.
    eliminar_producto(nombre)
    return redirect("/")


def editar(nombre):
    # Permite modificar un producto existente.
    producto = obtener_producto(nombre)

    if not producto:
        return redirect("/")

    # Si se envía formulario, actualiza
    if request.method == "POST":
        actualizar_producto(
            nombre,
            request.form["nombre"],
            int(request.form["cantidad"]),
            float(request.form["precio"])
        )
        return redirect("/")

    return render_template("editar.html", producto=producto)