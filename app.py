from flask import Flask, render_template

app = Flask(__name__)

# Configuración de las aplicaciones hijas
# Puedes modificar esto o cargarlo desde una base de datos/archivo de configuración
APLICACIONES = [
    {
        'nombre': 'Fútbol Rápido',
        'descripcion': 'Liga de Fútbol rápido Fuentezuelas, Tx. Qro.',
        'url': 'https://futrapidofuentezuelastx.lat/modo-invitado',
        'imagen': 'https://futrapidofuentezuelastx.lat/static/images/LOGO.png',
        'color': "#000985"
    }
    
]

@app.route('/')
def index():
    return render_template('index.html', aplicaciones=APLICACIONES)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)