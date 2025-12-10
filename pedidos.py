# pedidos.py
"""
Módulo para la gestión de pedidos de Happy Burger.

Este módulo define la clase `Pedido` que permite crear y cancelar
pedidos. Los pedidos se almacenarán en un diccionario.
"""

import sqlite3
from database import get_db_connection
from datetime import datetime

class Pedido:
    """
    Clase que gestiona la creación y cancelación de pedidos.
    """
    def __init__(self):
        """
        Inicializa la clase Pedido y crea la tabla si no existe.
        """
        self._crear_tabla_pedidos()

    def _crear_tabla_pedidos(self):
        """Crea la tabla de Pedidos si no existe."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Pedidos (
            pedido_id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_clave TEXT,
            producto_clave TEXT,
            cantidad INTEGER,
            precio_total REAL,
            fecha TEXT,
            FOREIGN KEY (cliente_clave) REFERENCES Clientes (clave),
            FOREIGN KEY (producto_clave) REFERENCES Menu (clave)
        )""")
        conn.commit()
        conn.close()

    def crear_pedido(self):
        """
        Crea un nuevo pedido, lo guarda en la BD y genera un ticket.
        """
        print("--- Crear Nuevo Pedido ---")
        cliente_clave = input("Ingrese la clave del cliente: ")
        producto_clave = input("Ingrese la clave del producto: ")
        try:
            cantidad = int(input("Ingrese la cantidad: "))
            if cantidad <= 0:
                print("[Error] La cantidad debe ser un número positivo.")
                return

            conn = get_db_connection()
            cursor = conn.cursor()

            # Consultar datos del cliente y producto
            cliente = cursor.execute("SELECT nombre FROM Clientes WHERE clave = ?", (cliente_clave,)).fetchone()
            producto = cursor.execute("SELECT nombre, precio FROM Menu WHERE clave = ?", (producto_clave,)).fetchone()

            if not cliente:
                print(f"[Error] No se encontró el cliente con clave '{cliente_clave}'.")
                return
            if not producto:
                print(f"[Error] No se encontró el producto con clave '{producto_clave}'.")
                return

            # Calcular precio y registrar pedido
            precio_total = producto['precio'] * cantidad
            fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute(
                "INSERT INTO Pedidos (cliente_clave, producto_clave, cantidad, precio_total, fecha) VALUES (?, ?, ?, ?, ?)",
                (cliente_clave, producto_clave, cantidad, precio_total, fecha_actual)
            )
            pedido_id = cursor.lastrowid
            conn.commit()
            print(f"\n¡Pedido #{pedido_id} creado con éxito!")

            # Generar ticket
            self._generar_ticket(pedido_id, cliente['nombre'], producto['nombre'], cantidad, producto['precio'], precio_total, fecha_actual)

        except ValueError:
            print("[Error] La cantidad debe ser un número entero.")
        except sqlite3.Error as e:
            print(f"[Error de base de datos]: {e}")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def _generar_ticket(self, pedido_id, cliente_nombre, prod_nombre, cantidad, precio_unit, total, fecha):
        """Genera un archivo .txt como simulación de un ticket de compra."""
        nombre_archivo = f"ticket_pedido_{pedido_id}.txt"
        with open(nombre_archivo, "w") as f:
            f.write("--- Ticket Happy Burger ---\n")
            f.write("===========================\n")
            f.write(f"Pedido No: {pedido_id}\n")
            f.write(f"Fecha: {fecha}\n")
            f.write(f"Cliente: {cliente_nombre}\n")
            f.write("---------------------------\n")
            f.write("Producto      Cant.   P.U.    Subtotal\n")
            f.write(f"{prod_nombre:<12} {cantidad:<7} ${precio_unit:<7.2f} ${total:<7.2f}\n")
            f.write("---------------------------\n")
            f.write(f"TOTAL: ${total:.2f}\n")
            f.write("===========================\n")
            f.write("¡Gracias por su compra!\n")
        print(f"Ticket guardado como '{nombre_archivo}'")

    def cancelar_pedido(self):
        """
        Cancela un pedido existente (elimina el registro de la BD).
        """
        try:
            pedido_id = int(input("Ingrese el ID del pedido a cancelar: "))
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Pedidos WHERE pedido_id = ?", (pedido_id,))
            conn.commit()

            if cursor.rowcount > 0:
                print(f"Pedido #{pedido_id} cancelado con éxito.")
            else:
                print(f"No se encontró ningún pedido con el ID '{pedido_id}'.")
        except ValueError:
            print("[Error] El ID del pedido debe ser un número.")
        finally:
            if 'conn' in locals() and conn:
                conn.close()

    def consultar_pedido_web(self, pedido_id):
        """
        Consulta los detalles completos de un pedido para la interfaz web.

        Realiza un JOIN entre las tablas Pedidos, Clientes y Menu para
        obtener toda la información en una sola consulta.

        Args:
            pedido_id (int): El ID del pedido a consultar.

        Returns:
            dict: Un diccionario con todos los detalles del pedido, o None si no se encuentra.
        """
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = """
                SELECT
                    p.pedido_id, p.fecha, p.cantidad, p.precio_total,
                    c.nombre as cliente_nombre, c.correo_electronico as cliente_correo,
                    m.nombre as producto_nombre, (p.precio_total / p.cantidad) as precio_unitario
                FROM Pedidos p
                JOIN Clientes c ON p.cliente_clave = c.clave
                JOIN Menu m ON p.producto_clave = m.clave
                WHERE p.pedido_id = ?
            """
            pedido = cursor.execute(query, (pedido_id,)).fetchone()
            return dict(pedido) if pedido else None
        finally:
            if 'conn' in locals() and conn:
                conn.close()