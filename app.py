# app.py

from flask import Flask
from controllers.inventario_controller import *

# Se crea la aplicación Flask
app = Flask(__name__)

# Se conectan las rutas con las funciones del controller
app.add_url_rule("/", "inicio", inicio)
app.add_url_rule("/login", "login", login, methods=["GET", "POST"])
app.add_url_rule("/logout", "logout", logout)
app.add_url_rule("/agregar", "agregar", agregar, methods=["POST"])
app.add_url_rule("/eliminar/<nombre>", "eliminar", eliminar)
app.add_url_rule("/editar/<nombre>", "editar", editar, methods=["GET", "POST"])

# Se ejecuta el servidor
if __name__ == "__main__":
    app.run(debug=True)