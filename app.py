"""Site 'Eu te amo' - Diego e Vitória. Rode com:  python app.py"""
import os
from flask import Flask, render_template
app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))

# ====== EDITE AQUI: legendas e páginas do álbum (foto1.jpg ... foto10.jpg) ======
ALBUM = [
    {"layout": "big",     "fotos": [("foto6.jpg", "Do nosso jeito.")]},
    {"layout": "collage", "fotos": [("foto4.jpg", "Bem antes da gente."), ("foto5.jpg", "Pequenininha.")]},
    {"layout": "big",     "fotos": [("foto9.jpg", "Pertinho de você.")]},
    {"layout": "collage", "fotos": [("foto2.jpg", "Sempre de tirar sorriso."), ("foto8.jpg", "Noite boa.")]},
    {"layout": "big",     "fotos": [("foto10.jpg", "A gente, lado a lado.")]},
    {"layout": "collage", "fotos": [("foto1.jpg", "Princesinha."), ("foto3.jpg", "Eu."), ("foto7.jpg", "Abraço.")]},
]
DATA_INICIO = "2025-11-22"
APELIDOS = ["Princesinha", "meu bem", "meu amor", "minha vida", "minha bebezinha"]

@app.context_processor
def globais():
    return {"tem_musica": os.path.exists(os.path.join(BASE, "static/audio/musica.mp3")), "inicio": DATA_INICIO}

@app.route("/")
def index(): return render_template("index.html")
@app.route("/historia")
def historia(): return render_template("historia.html")
@app.route("/album")
def album(): return render_template("album.html", paginas=ALBUM)
@app.route("/jogo")
def jogo(): return render_template("jogo.html")
@app.route("/final")
def final():
    try: txt = open(os.path.join(BASE, "declaracao.txt"), encoding="utf-8").read().strip()
    except FileNotFoundError: txt = ""
    return render_template("final.html", declaracao=txt)

if __name__ == "__main__":
    app.run(debug=True)
