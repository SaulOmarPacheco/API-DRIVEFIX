import os
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Producto(db.Model):
    __tablename__ = 'producto'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    marca = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    categoria = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(300))
    imagen = db.Column(db.String(500))


@app.route('/')
def index():

    productos = Producto.query.all()

    lista = []

    for p in productos:
        lista.append({
            'id': p.id,
            'nombre': p.nombre,
            'marca': p.marca,
            'precio': p.precio,
            'stock': p.stock,
            'categoria': p.categoria,
            'descripcion': p.descripcion,
            'imagen': p.imagen
        })

    return jsonify(lista)


@app.route('/productos', methods=['GET'])
def get_productos():
    productos = Producto.query.all()

    lista = []

    for p in productos:
        lista.append({
            'id': p.id,
            'nombre': p.nombre,
            'marca': p.marca,
            'precio': p.precio,
            'stock': p.stock,
            'categoria': p.categoria,
            'descripcion': p.descripcion,
            'imagen': p.imagen
        })

    return jsonify(lista)


@app.route('/productos/<int:id>', methods=['GET'])
def get_producto(id):
    producto = Producto.query.get(id)

    if producto is None:
        return jsonify({'mensaje': 'Producto no encontrado'}), 404

    return jsonify({
        'id': producto.id,
        'nombre': producto.nombre,
        'marca': producto.marca,
        'precio': producto.precio,
        'stock': producto.stock,
        'categoria': producto.categoria,
        'descripcion': producto.descripcion,
        'imagen': producto.imagen
    })


@app.route('/productos', methods=['POST'])
def crear_producto():
    data = request.get_json()

    nuevo = Producto(
        nombre=data['nombre'],
        marca=data['marca'],
        precio=data['precio'],
        stock=data['stock'],
        categoria=data['categoria'],
        descripcion=data.get('descripcion'),
        imagen=data.get('imagen')
    )

    db.session.add(nuevo)
    db.session.commit()

    return jsonify({'mensaje': 'Producto agregado correctamente'}), 201


@app.route('/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    producto = Producto.query.get(id)

    if producto is None:
        return jsonify({'mensaje': 'Producto no encontrado'}), 404

    data = request.get_json()

    producto.nombre = data.get('nombre', producto.nombre)
    producto.marca = data.get('marca', producto.marca)
    producto.precio = data.get('precio', producto.precio)
    producto.stock = data.get('stock', producto.stock)
    producto.categoria = data.get('categoria', producto.categoria)
    producto.descripcion = data.get('descripcion', producto.descripcion)
    producto.imagen = data.get('imagen', producto.imagen)

    db.session.commit()

    return jsonify({'mensaje': 'Producto actualizado correctamente'})


@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    producto = Producto.query.get(id)

    if producto is None:
        return jsonify({'mensaje': 'Producto no encontrado'}), 404

    db.session.delete(producto)
    db.session.commit()

    return jsonify({'mensaje': 'Producto eliminado correctamente'})


if __name__ == '__main__':
    app.run(debug=True, port=5020)