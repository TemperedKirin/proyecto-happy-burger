# app.py
"""
Módulo Flask para la interfaz web de consulta de pedidos.

Crea una aplicación web simple que permite a los usuarios buscar un pedido
por su ID y ver los detalles completos.
"""

from flask import Flask, render_template, request
from pedidos import Pedido

# Creamos una instancia de la aplicación Flask
app = Flask(__name__)

# Creamos una instancia de nuestro gestor de pedidos para usar sus funciones
gestor_pedidos = Pedido()

@app.route('/', methods=['GET', 'POST'])
def consultar_pedido():
    """
    Renderiza la página de consulta y maneja la búsqueda de pedidos.

    Si el método es GET, solo muestra el formulario de búsqueda.
    Si el método es POST, busca el pedido por el ID proporcionado y muestra
    los resultados o un mensaje de error.
    """
    pedido_info = None
    error = None
    if request.method == 'POST':
        try:
            pedido_id = int(request.form['pedido_id'])
            pedido_info = gestor_pedidos.consultar_pedido_web(pedido_id)
            if not pedido_info:
                error = f"No se encontró ningún pedido con el ID: {pedido_id}"
        except (ValueError, TypeError):
            error = "Por favor, ingrese un número de pedido válido."
            
    return render_template('consulta.html', pedido=pedido_info, error=error)

if __name__ == '__main__':
    print("Servidor web iniciado. Abre http://127.0.0.1:5000 en tu navegador.")
    app.run(debug=True)