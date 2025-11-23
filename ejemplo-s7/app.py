from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

productos = []

@app.route('/')
def index():
    return render_template('form_producto.html')

@app.route('/agregar_producto', methods=['POST'])
def agregar_producto():
    nombre = request.form.get('nombre')
    precio = request.form.get('precio')
    descripcion = request.form.get('descripcion')

    nuevo_producto = {
        'nombre': nombre,
        'precio': precio,
        'descripcion': descripcion
    }
    if nuevo_producto in productos:
        return render_template('Error.html')
    else:
        productos.append(nuevo_producto)
        return redirect(url_for('lista_productos'))

@app.route('/lista_productos')
def lista_productos():
    return render_template('lista_productos.html', productos=productos)

if __name__ == '__main__':
    app.run(debug=True)
