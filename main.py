# main.py

# Importamos las clases desde sus respectivos módulos
from database import create_tables, test_db_connection
from pedidos import Pedido
from clientes import Cliente
from menu import Menu

def mostrar_menu():
    """
    Imprime en pantalla el menú principal de opciones para el usuario.
    """
    print("\n--- Menú Principal de Happy Burger ---")
    print("1. Pedidos")
    print("2. Clientes")
    print("3. Menú de Productos")
    print("4. Salir")
    print("------------------------------------")

def submenu_pedidos(gestor):
    """Muestra y gestiona el submenú de pedidos."""
    while True:
        print("\n--- Gestión de Pedidos ---")
        print("1. Crear Pedido")
        print("2. Cancelar Pedido")
        print("3. Volver al menú principal")
        opcion = input("Seleccione una opción: ")
        if opcion == '1':
            gestor.crear_pedido()
        elif opcion == '2':
            gestor.cancelar_pedido()
        elif opcion == '3':
            break
        else:
            print("[Error] Opción no válida.")

def submenu_clientes(gestor):
    """Muestra y gestiona el submenú de clientes."""
    while True:
        print("\n--- Gestión de Clientes ---")
        print("1. Agregar Cliente")
        print("2. Eliminar Cliente")
        print("3. Actualizar Cliente")
        print("4. Listar Clientes")
        print("5. Volver al menú principal")
        opcion = input("Seleccione una opción: ")
        if opcion == '1':
            gestor.agregar_cliente()
        elif opcion == '2':
            gestor.eliminar_cliente()
        elif opcion == '3':
            gestor.actualizar_cliente()
        elif opcion == '4':
            gestor.listar_clientes()
        elif opcion == '5':
            break
        else:
            print("[Error] Opción no válida.")

def submenu_menu(gestor):
    """Muestra y gestiona el submenú de productos del menú."""
    while True:
        print("\n--- Gestión de Menú de Productos ---")
        print("1. Agregar Producto")
        print("2. Eliminar Producto")
        print("3. Actualizar Producto")
        print("4. Listar Productos")
        print("5. Volver al menú principal")
        opcion = input("Seleccione una opción: ")
        if opcion == '1':
            gestor.agregar_producto()
        elif opcion == '2':
            gestor.eliminar_producto()
        elif opcion == '3':
            gestor.actualizar_producto()
        elif opcion == '4':
            gestor.listar_productos()
        elif opcion == '5':
            break
        else:
            print("[Error] Opción no válida.")

def main():
    """
    Función principal que controla el flujo de la aplicación.
    """
    # 1. Probar la conexión a la base de datos antes de hacer nada más.
    test_db_connection()

    # Aseguramos que las tablas de la BD existan al iniciar
    create_tables()

    # Creamos instancias de nuestras clases de gestión
    gestor_pedidos = Pedido()
    gestor_clientes = Cliente()
    gestor_menu = Menu()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            # Opción Pedidos
            submenu_pedidos(gestor_pedidos)
        elif opcion == '2':
            # Opción Clientes
            submenu_clientes(gestor_clientes)
        elif opcion == '3':
            # Opción Menú
            submenu_menu(gestor_menu)
        elif opcion == '4':
            # Opción Salir
            print("\nGracias por usar el sistema de Happy Burger. ¡Hasta pronto!")
            break
        else:
            print("\n[Error] Opción no válida. Por favor, elija un número del 1 al 4.")


if __name__ == "__main__":
    main()
