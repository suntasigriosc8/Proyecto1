from flask import Flask, render_template, request, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, DecimalField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange
from db_setup import init_db, DB_PATH
from inventory import ProductoRepository, Inventario
from models import Producto
import os

# Inicializar DB (crea archivo si no existe)
init_db()

app = Flask(__name__, static_folder="static", template_folder="templates")
app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY", "mysecretkey_123")

repo = ProductoRepository(DB_PATH)
inv = Inventario(repo)

class ProductoForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired(), Length(min=2, max=100)])
    cantidad = IntegerField('Cantidad', validators=[DataRequired(), NumberRange(min=0)])
    precio = DecimalField('Precio', places=2, validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField('Guardar')

@app.route('/')
def index():
    return render_template('index.html', title='Inicio')

@app.route('/productos')
def productos_list():
    q = request.args.get('q', '').strip()
    products = inv.buscar_por_nombre(q) if q else inv.todos()
    return render_template('producto/List.html', products=products, q=q)

@app.route('/productos/nuevo', methods=['GET', 'POST'])
def producto_nuevo():
    form = ProductoForm()
    if form.validate_on_submit():
        p = Producto(id=None, nombre=form.nombre.data, cantidad=int(form.cantidad.data), precio=float(form.precio.data))
        inv.agregar(p)
        flash("Producto agregado.", "success")
        return redirect(url_for('productos_list'))
    return render_template('producto/Form.html', form=form, title="Nuevo Producto")

@app.route('/productos/editar/<int:producto_id>', methods=['GET', 'POST'])
def producto_editar(producto_id):
    producto = inv.productos.get(producto_id)
    if not producto:
        flash("Producto no encontrado.", "danger")
        return redirect(url_for('productos_list'))
    form = ProductoForm(obj=producto)
    if form.validate_on_submit():
        inv.actualizar(producto_id, nombre=form.nombre.data, cantidad=int(form.cantidad.data), precio=float(form.precio.data))
        flash("Producto actualizado.", "success")
        return redirect(url_for('productos_list'))
    return render_template('producto/Form.html', form=form, title="Editar Producto", producto=producto)

@app.route('/productos/eliminar/<int:producto_id>', methods=['POST'])
def producto_eliminar(producto_id):
    if inv.eliminar(producto_id):
        flash("Producto eliminado.", "success")
    else:
        flash("No se pudo eliminar.", "danger")
    return redirect(url_for('productos_list'))

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        flash(f"Gracias {nombre}, hemos recibido tu mensaje.", "success")
        return redirect(url_for("contacto"))
    return render_template("contacto.html", title="Contacto")

# Consola: menú interactivo simple (opcional)
def consola_menu():
    print("Menú Inventario (consola)")
    print("1. Mostrar todos")
    print("2. Añadir")
    print("3. Editar")
    print("4. Eliminar")
    print("5. Buscar por nombre")
    print("0. Salir")
    while True:
        opt = input("Opción: ").strip()
        if opt == "1":
            for p in inv.todos():
                print(p)
        elif opt == "2":
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inv.agregar(Producto(id=None, nombre=nombre, cantidad=cantidad, precio=precio))
            print("Agregado")
        elif opt == "3":
            pid = int(input("ID a editar: "))
            nombre = input("Nombre nuevo (dejar vacío para no cambiar): ")
            cantidad_txt = input("Cantidad nueva (vacío para no cambiar): ")
            precio_txt = input("Precio nuevo (vacío para no cambiar): ")
            cantidad = int(cantidad_txt) if cantidad_txt else None
            precio = float(precio_txt) if precio_txt else None
            inv.actualizar(pid, nombre or None, cantidad, precio)
            print("Actualizado")
        elif opt == "4":
            pid = int(input("ID a eliminar: "))
            inv.eliminar(pid)
            print("Eliminado si existía")
        elif opt == "5":
            q = input("Buscar nombre: ")
            for p in inv.buscar_por_nombre(q):
                print(p)
        elif opt == "0":
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    # si quieres abrir el menú de consola descomenta la línea siguiente
    # consola_menu()
    app.run(debug=True)
