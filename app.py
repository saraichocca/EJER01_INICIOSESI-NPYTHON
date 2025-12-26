from flask import Flask, render_template

app = Flask(__name__)

# ===== CLASE BASE =====
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} años."


# ===== CLASE DERIVADA =====
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def estudiar(self):
        return f"{self.nombre} está estudiando {self.carrera}."

    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."


# ===== INTERFAZ WEB =====
@app.route('/')
def index():
    alumno = Estudiante("SARAID", 20, "Ingeniería de Sistemas")
    return render_template(
        "index.html",
        nombre=alumno.nombre,
        edad=alumno.edad,
        carrera=alumno.carrera,
        presentacion=alumno.presentarse(),
        estudio=alumno.estudiar()
    )


if __name__ == '__main__':
    app.run(debug=True)
