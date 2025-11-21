#1) Importar librerias
from flask import Flask
from flask_cors import CORS

from controllers.user import user

#2) Creamos la app
app = Flask(__name__)

#3) Configuramos acceso desde otra url
CORS(app)

app.register_blueprint(user)

#4) Definimos la rura princupal
@app.route('/')
def home():
    return "Ruta principal funcionando de la Api Rest con Flask"

#5) Ejecutamos la app
if __name__ == '__main__':
    app.run(debug=True)
