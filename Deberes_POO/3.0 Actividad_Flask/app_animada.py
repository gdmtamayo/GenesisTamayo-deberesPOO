from flask import Flask

app = Flask(__name__)

def plantilla(titulo, mensaje):
    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{titulo}</title>

        <style>

        *{{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:'Segoe UI', sans-serif;
        }}

        body{{
            height:100vh;
            overflow:hidden;
            display:flex;
            justify-content:center;
            align-items:center;

            background:linear-gradient(
                -45deg,
                #ffd6e8,
                #d8e2ff,
                #d4f8e8,
                #fff0c9,
                #e6d7ff
            );

            background-size:500% 500%;
            animation:fondo 15s ease infinite;
        }}

        @keyframes fondo{{
            0%{{background-position:0% 50%;}}
            50%{{background-position:100% 50%;}}
            100%{{background-position:0% 50%;}}
        }}

        .card{{
            position:relative;
            z-index:10;

            background:rgba(255,255,255,.35);
            backdrop-filter:blur(15px);

            padding:50px;
            border-radius:35px;

            text-align:center;

            min-width:500px;

            box-shadow:
            0 8px 30px rgba(0,0,0,.08);

            animation:entrada 1.2s ease;
        }}

        @keyframes entrada{{
            from{{
                opacity:0;
                transform:translateY(60px) scale(.9);
            }}
            to{{
                opacity:1;
                transform:translateY(0) scale(1);
            }}
        }}

        h1{{
            color:#7b68ee;
            font-size:3rem;
            margin-bottom:15px;

            animation:latido 2s infinite;
        }}

        @keyframes latido{{
            0%{{transform:scale(1);}}
            50%{{transform:scale(1.05);}}
            100%{{transform:scale(1);}}
        }}

        p{{
            color:#555;
            font-size:1.5rem;
        }}

        .burbuja{{
            position:absolute;
            border-radius:50%;
            opacity:.5;
            animation:subir linear infinite;
        }}

        .b1{{
            width:90px;
            height:90px;
            background:#ffc8dd;
            left:10%;
            animation-duration:12s;
        }}

        .b2{{
            width:60px;
            height:60px;
            background:#cdb4db;
            left:30%;
            animation-duration:9s;
        }}

        .b3{{
            width:120px;
            height:120px;
            background:#bde0fe;
            left:55%;
            animation-duration:15s;
        }}

        .b4{{
            width:70px;
            height:70px;
            background:#a2d2ff;
            left:75%;
            animation-duration:11s;
        }}

        .b5{{
            width:100px;
            height:100px;
            background:#d8f3dc;
            left:90%;
            animation-duration:18s;
        }}

        @keyframes subir{{
            from{{
                transform:translateY(120vh) rotate(0deg);
            }}
            to{{
                transform:translateY(-120vh) rotate(360deg);
            }}
        }}

        .estrella{{
            position:absolute;
            top:20px;
            right:30px;
            font-size:35px;
            animation:girar 5s linear infinite;
        }}

        @keyframes girar{{
            from{{transform:rotate(0deg);}}
            to{{transform:rotate(360deg);}}
        }}

        </style>
    </head>

    <body>

        <div class="burbuja b1"></div>
        <div class="burbuja b2"></div>
        <div class="burbuja b3"></div>
        <div class="burbuja b4"></div>
        <div class="burbuja b5"></div>

        <div class="card">

            <div class="estrella">✨</div>

            <h1>{titulo}</h1>
            <p>{mensaje}</p>

        </div>

    </body>
    </html>
    """

# Ruta principal
@app.route('/')
def inicio():
    return plantilla(
        "🏫 Institución Educativa",
        "Bienvenido al sistema"
    )

# Ruta carrera
@app.route('/carrera')
def carrera():
    return plantilla(
        "📚 Carrera",
        "Desarrollo de Software"
    )

# Ruta profesor
@app.route('/profesor')
def profesor():
    return plantilla(
        "👨‍🏫 Profesor",
        "Ing. Juan Pérez"
    )

# Ruta estudiante
@app.route('/estudiante/<nombre>')
def estudiante(nombre):
    return plantilla(
        "🎓 Estudiante",
        f"Bienvenida {nombre}"
    )

if __name__ == '__main__':
    app.run(debug=True)
    
    
    
    