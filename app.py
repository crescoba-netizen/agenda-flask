from flask import Flask, render_template_string, request

app = Flask(__name__)

# Lista temporal para guardar reservas
reservas = []

# Página principal con formulario
html_form = """
<!DOCTYPE html>
<html>
<head>
    <title>Agendar Hora</title>
</head>
<body>
    <h2>Agendar Hora</h2>
    <form method="POST">
        Nombre: <input type="text" name="nombre" required><br><br>
        Fecha: <input type="date" name="fecha" required><br><br>
        Hora: <input type="time" name="hora" required><br><br>
        <button type="submit">Reservar</button>
    </form>

    <h3>Reservas registradas:</h3>
    <ul>
        {% for r in reservas %}
            <li>{{ r }}</li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def agendar():
    if request.method == "POST":
        nombre = request.form["nombre"]
        fecha = request.form["fecha"]
        hora = request.form["hora"]

        reserva = f"{nombre} reservó el {fecha} a las {hora}"
        reservas.append(reserva)

    return render_template_string(html_form, reservas=reservas)

if __name__ == "__main__":
    app.run(debug=True)