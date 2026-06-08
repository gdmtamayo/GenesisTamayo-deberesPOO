from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return "Bienvenido al sistema de la institución educativa"

@app.route('/carrera')
def carrera():
    return "Carrera: Desarrollo de Software"

@app.route('/profesor')
def profesor():
    return "Profesor: Ing. Juan Pérez"

@app.route('/estudiante/<nombre>')
def estudiante(nombre):
    return f"Bienvenida {nombre}"

if __name__ == '__main__':
    app.run(debug=True)
    