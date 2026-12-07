import io
import os
import outline
import numpy as np
import requests
from flask import Flask, abort, jsonify, request, send_file
from PIL import Image

NEXT = os.environ.get('NEXT', None)

app = Flask(__name__)

@app.post('/pipeline')
def pipeline():
    data = request.get_data()
    image = Image.open(io.BytesIO(data)).convert('L')
    matrix = np.asarray(image, dtype=np.int16)

    output = Image.fromarray(outline.convolve(matrix).astype(np.uint8), mode='L')
    buffer = io.BytesIO()
    output.save(buffer, format='JPEG')
    buffer.seek(0)

    response = requests.post(
        f'http://{NEXT}/pipeline',
        params=request.args,
        data=buffer,
        headers={'Content-Type': 'image/jpeg'}
    )

    if not response.ok:
        abort(502, f'{NEXT} respondio con {response.status_code}')

    return '', 204

@app.post('/transform')
def transform():
    data = request.get_json()
    matrix = np.asarray(data, dtype=np.int16)

    return jsonify(outline.convolve(matrix).tolist())

@app.post('/transform/image')
def transform_image():
    data = request.get_data()
    image = Image.open(io.BytesIO(data)).convert('L')
    matrix = np.asarray(image, dtype=np.int16)

    output = Image.fromarray(outline.convolve(matrix).astype(np.uint8), mode='L')
    buffer = io.BytesIO()
    output.save(buffer, format='JPEG')
    buffer.seek(0)

    return send_file(buffer, mimetype='image/jpg')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8082)

