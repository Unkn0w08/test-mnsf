from flask import Flask, request, render_template

app = Flask(__name__)

# Ruta principal que sirve el formulario
@app.route("/")
def index():
    return render_template("index.html")

# Ruta para recibir el POST
@app.route("/recibir", methods=["POST"])
def recibir():
    mensaje = request.form["mensaje"]
    print("Mensaje recibido:", mensaje)
    return "Mensaje enviado con éxito!"
