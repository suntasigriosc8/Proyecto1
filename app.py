from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Necesario para flash messages

@app.route('/')
def index():
    return render_template('index.html', title='Página de Inicio')

@app.route('/usuarios/<nombre>')
def usuario(nombre):
    return f"Hola, {nombre}!"

@app.route('/about')
def acerca():
    return render_template('about.html', title='Acerca de Mi sitio Flask')

@app.route('/productos')
def listar_productos():
    return "<h1>Listado de productos</h1>"

@app.route('/inventario')
def inventario():
    return "<h1>Gestión de inventario</h1>"

@app.route('/clientes')
def clientes():
    return "<h1>Listado de clientes</h1>"

@app.route('/contacto', methods=["GET", "POST"])
def contacto():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        correo = request.form.get("correo")
        mensaje = request.form.get("mensaje")

        # Aquí podrías guardar los datos en una base de datos o enviar un email
        flash(f"Gracias {nombre}, hemos recibido tu mensaje.", "success")
        return redirect(url_for("contacto"))

    return render_template("contacto.html", title="Contacto")
