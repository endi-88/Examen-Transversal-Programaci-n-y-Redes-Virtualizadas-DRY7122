import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)

db_name = "item3.db"


@app.route("/")
def index():
    return "Gestor de claves y usuarios en SQL\n"



@app.route("/signup/v1", methods=["POST"])
def signup_v1():

    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS USER_HASH(
            NOMBRE TEXT PRIMARY KEY NOT NULL,
            HASH TEXT NOT NULL
        )
    """)

    conn.commit()

    try:

        nombre = request.form["nombre"]
        password = request.form["password"]

        hash_value = hashlib.sha256(password.encode()).hexdigest()

        c.execute(
            "INSERT INTO USER_HASH(NOMBRE,HASH) VALUES(?,?)",
            (nombre, hash_value)
        )

        conn.commit()

        print("Nombre :", nombre)
        print("Hash   :", hash_value)

        return "Registro exitoso\n"

    except sqlite3.IntegrityError:

        return "El usuario ya está registrado.\n"

    finally:

        conn.close()


def verify_hash(nombre, password):

    conn = sqlite3.connect(db_name)

    c = conn.cursor()

    c.execute(
        "SELECT HASH FROM USER_HASH WHERE NOMBRE=?",
        (nombre,)
    )

    registro = c.fetchone()

    conn.close()

    if registro is None:
        return False

    hash_password = hashlib.sha256(password.encode()).hexdigest()

    return registro[0] == hash_password

@app.route("/login/v1", methods=["POST"])
def login_v1():

    nombre = request.form["nombre"]

    password = request.form["password"]

    if verify_hash(nombre, password):

        return "Inicio de sesión exitoso.\n"

    else:

        return "Nombre o contraseña incorrectos.\n"


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=7500
    )
