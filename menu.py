# menu.py
"""
Módulo para la gestión del menú de productos de Happy Burger.

Contiene la clase `Menu` para manejar las operaciones sobre los productos,
como agregar, eliminar y actualizar. Los productos se guardan en un diccionario.
"""

import sqlite3
from database import get_db_connection

class Menu:
    """
    Clase para la administración de los productos del menú.
    """
    def __init__(self):
        """
        Inicializa la clase Menu.
        """
        pass

    def agregar_producto(self):
        """
        Agrega un nuevo producto a la tabla Menu en la base de datos.
        """
        print("--- Agregar Nuevo Producto al Menú ---")
        clave = input("Clave del producto (ej. HAM01): ")
        nombre = input("Nombre del producto: ")
        try:
            precio = float(input("Precio: "))
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO Menu (clave, nombre, precio) VALUES (?, ?, ?)",
                (clave, nombre, precio)
            )
            conn.commit()
            print(f"Producto '{nombre}' agregado al menú.")
        except ValueError:
            print("[Error] El precio debe ser un número.")
        except sqlite3.IntegrityError:
            print(f"[Error] Ya existe un producto con la clave '{clave}'.")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def eliminar_producto(self):
        """
        Elimina un producto del menú por su clave.
        """
        clave = input("Ingrese la clave del producto a eliminar: ")
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Menu WHERE clave = ?", (clave,))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"Producto con clave '{clave}' eliminado del menú.")
        else:
            print(f"No se encontró ningún producto con la clave '{clave}'.")
        conn.close()

    def actualizar_producto(self):
        """
        Actualiza el precio de un producto existente en el menú.
        """
        clave = input("Ingrese la clave del producto a actualizar: ")
        try:
            nuevo_precio = float(input("Ingrese el nuevo precio: "))
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE Menu SET precio = ? WHERE clave = ?", (nuevo_precio, clave))
            conn.commit()
            if cursor.rowcount > 0:
                print(f"Precio del producto '{clave}' actualizado a ${nuevo_precio:.2f}.")
            else:
                print(f"No se encontró producto con clave '{clave}'.")
        except ValueError:
            print("[Error] El precio debe ser un número.")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def listar_productos(self):
        """
        Muestra una lista de todos los productos en el menú.
        """
        print("\n--- Menú de Productos ---")
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT clave, nombre, precio FROM Menu")
        productos = cursor.fetchall()
        conn.close()

        if not productos:
            print("No hay productos en el menú.")
        else:
            print(f"{'Clave':<10} | {'Nombre':<25} | {'Precio':<10}")
            print("-" * 50)
            for producto in productos:
                print(f"{producto['clave']:<10} | {producto['nombre']:<25} | ${producto['precio']:<9.2f}")
        print("-" * 50)