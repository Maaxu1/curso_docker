from pathlib import Path
from flask import Flask, abort, request

OUTPUT = Path('salida')

app = Flask(__name__)

@app.post('/pipeline')
def pipeline():
    name = request.args.get('name', None)

    if not name:
        abort(400, 'Nombre de archivo requerido')

    data = request.get_data()

    if not data:
        abort(400, 'No hay datos')

    (OUTPUT / name).write_bytes(data)

    return '', 204