from flask import Flask, request

app = Flask(__name__)

@app.route("/recibir", methods=["POST"])
def recibir():
    mensaje = request.form["mensaje"]
    print("Mensaje recibido:", mensaje)
    return "Mensaje enviado con éxito!"

app.run(host="0.0.0.0", port=5000)
