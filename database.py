# database.py
"""
Módulo para la gestión de la base de datos SQLite.

Este módulo se encarga de la conexión a la base de datos y de la
creación de las tablas necesarias para el funcionamiento de la aplicación.
"""

import sqlite3
import sys

DATABASE_NAME = "happy_burger.db"

def get_db_connection():
    """
    Establece una conexión con la base de datos SQLite.

    Returns:
        sqlite3.Connection: Objeto de conexión a la base de datos.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    # Permite acceder a las filas por nombre de columna
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    """
    Crea las tablas en la base de datos si no existen.

    Las tablas creadas son:
    - Clientes: Almacena la información de los clientes.
    - Menu: Almacena los productos del menú.
    - Pedidos: Almacena el historial de pedidos.
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # Crear tabla de Clientes
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Clientes (
        clave TEXT PRIMARY KEY,
        nombre TEXT NOT NULL,
        direccion TEXT,
        correo_electronico TEXT UNIQUE,
        telefono TEXT
    )""")

    # Crear tabla de Menú
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Menu (
        clave TEXT PRIMARY KEY,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL
    )""")

    conn.commit()
    conn.close()

def test_db_connection():
    """
    Verifica si la conexión a la base de datos se puede establecer.
    Si la conexión falla, notifica al usuario y termina el programa.
    """
    try:
        conn = get_db_connection()
        conn.close()
        print("Conexión con la base de datos establecida exitosamente.")
    except sqlite3.Error as e:
        print(f"[ERROR CRÍTICO] No se pudo conectar a la base de datos: {DATABASE_NAME}")
        print(f"Detalle del error: {e}")
        print("\nPor favor, asegúrese de que el programa tiene permisos para leer y escribir en el directorio actual.")
        sys.exit(1) # Termina el programa si no hay conexión a la BD