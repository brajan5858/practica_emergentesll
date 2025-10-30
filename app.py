from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "noticias.json"

# Función para cargar noticias
def cargar_noticias():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# Función para guardar noticias
def guardar_noticias(noticias):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(noticias, f, ensure_ascii=False, indent=4)

@app.route('/')
def index():
    noticias = cargar_noticias()
    noticias.sort(key=lambda n: n['fecha'], reverse=True)
    return render_template('index.html', noticias=noticias)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        titulo = request.form['titulo']
        contenido = request.form['contenido']
        nueva = {
            "titulo": titulo,
            "contenido": contenido,
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        noticias = cargar_noticias()
        noticias.append(nueva)
        guardar_noticias(noticias)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/delete/<int:index>')
def delete(index):
    noticias = cargar_noticias()
    if 0 <= index < len(noticias):
        noticias.pop(index)
        guardar_noticias(noticias)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)