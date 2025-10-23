from flask import Flask, request, send_file
from PIL import Image
import io
import os

app = Flask(__name__)

@app.route('/')
def index():
    return open('templates/index.html', encoding='utf-8').read()

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    quality = int(request.form.get('quality', 70))
    max_width = int(request.form.get('max_width', 800))

    img = Image.open(file)
    img = img.convert('RGB')

    if img.width > max_width:
        img = img.resize((max_width, int(img.height * max_width / img.width)), Image.LANCZOS)

    output = io.BytesIO()
    img.save(output, format='JPEG', quality=quality, optimize=True)
    output.seek(0)

    return send_file(output, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=True)