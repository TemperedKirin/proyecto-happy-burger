# clientes.py
"""
Módulo para la gestión de clientes de Happy Burger.

Este módulo contiene la clase `Cliente` que se encarga de
las operaciones CRUD (Crear, Leer, Actualizar, Eliminar) para los clientes.
Los datos de los clientes se almacenarán en un diccionario.
"""

import sqlite3
from database import get_db_connection

class Cliente:
    """
    Clase que representa a los clientes del sistema.
    """
    def __init__(self):
        """
        Inicializa la clase Cliente.
        No se necesita un diccionario, ya que los datos se gestionan en la BD.
        """
        pass  # El constructor puede estar vacío

    def agregar_cliente(self):
        """
        Agrega un nuevo cliente a la base de datos.
        Solicita los datos al usuario y los inserta en la tabla Clientes.
        """
        print("--- Agregar Nuevo Cliente ---")
        clave = input("Clave del cliente: ")
        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        correo = input("Correo electrónico: ")
        telefono = input("Teléfono: ")

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO Clientes (clave, nombre, direccion, correo_electronico, telefono) VALUES (?, ?, ?, ?, ?)",
                (clave, nombre, direccion, correo, telefono)
            )
            conn.commit()
            print(f"Cliente '{nombre}' agregado con éxito.")
        except sqlite3.IntegrityError:
            print(f"[Error] Ya existe un cliente con la clave '{clave}' o el correo '{correo}'.")
        finally:
            if conn:
                conn.close()

    def eliminar_cliente(self):
        """
        Elimina un cliente existente de la base de datos por su clave.
        """
        clave = input("Ingrese la clave del cliente a eliminar: ")
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Clientes WHERE clave = ?", (clave,))
        conn.commit()

        # rowcount nos dice cuántas filas fueron afectadas.
        if cursor.rowcount > 0:
            print(f"Cliente con clave '{clave}' eliminado con éxito.")
        else:
            print(f"No se encontró ningún cliente con la clave '{clave}'.")
        conn.close()

    def actualizar_cliente(self):
        """
        Actualiza los datos de un cliente existente, buscado por su clave.
        """
        clave = input("Ingrese la clave del cliente a actualizar: ")
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Primero, verificar si el cliente existe
            cliente = cursor.execute("SELECT * FROM Clientes WHERE clave = ?", (clave,)).fetchone()
            if not cliente:
                print(f"[Error] No se encontró ningún cliente con la clave '{clave}'.")
                return

            print("\nIngrese los nuevos datos (deje en blanco para no cambiar):")
            nombre = input(f"Nuevo nombre ({cliente['nombre']}): ")
            direccion = input(f"Nueva dirección ({cliente['direccion']}): ")
            correo = input(f"Nuevo correo ({cliente['correo_electronico']}): ")
            telefono = input(f"Nuevo teléfono ({cliente['telefono']}): ")

            updates = []
            if nombre:
                cursor.execute("UPDATE Clientes SET nombre = ? WHERE clave = ?", (nombre, clave))
                updates.append("nombre")
            if direccion:
                cursor.execute("UPDATE Clientes SET direccion = ? WHERE clave = ?", (direccion, clave))
                updates.append("dirección")
            if correo:
                cursor.execute("UPDATE Clientes SET correo_electronico = ? WHERE clave = ?", (correo, clave))
                updates.append("correo")
            if telefono:
                cursor.execute("UPDATE Clientes SET telefono = ? WHERE clave = ?", (telefono, clave))
                updates.append("teléfono")

            if updates:
                conn.commit()
                print(f"Datos del cliente '{clave}' actualizados con éxito.")
            else:
                print("No se ingresaron datos para actualizar.")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def listar_clientes(self):
        """
        Muestra una lista de todos los clientes registrados en la base de datos.
        """
        print("\n--- Lista de Clientes Registrados ---")
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT clave, nombre, correo_electronico, telefono FROM Clientes")
        clientes = cursor.fetchall()
        conn.close()

        if not clientes:
            print("No hay clientes registrados.")
        else:
            print(f"{'Clave':<10} | {'Nombre':<20} | {'Correo':<25} | {'Teléfono':<15}")
            print("-" * 80)
            for cliente in clientes:
                print(f"{cliente['clave']:<10} | {cliente['nombre']:<20} | {cliente['correo_electronico']:<25} | {cliente['telefono']:<15}")
        print("-" * 80)