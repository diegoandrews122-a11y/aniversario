# Eu te amo — site do Diego e da Vitória

## Para quem está começando (passo a passo)
1. **Instale o Python** (python.org). No Windows, marque "Add Python to PATH".
2. Abra a pasta do projeto no terminal e rode:
   ```
   python -m venv venv
   venv\Scripts\activate        (Windows)   |   source venv/bin/activate   (Mac/Linux)
   pip install -r requirements.txt
   python app.py
   ```
3. Abra **http://127.0.0.1:5000** no navegador. Pronto! Para ver no celular (mesmo Wi-Fi), use `app.run(host="0.0.0.0")` e o IP do computador.

## O que cada arquivo faz
- `app.py` — o "cérebro": define as páginas (rotas) e a lista do álbum. **Legendas das fotos ficam aqui.**
- `templates/` — o HTML de cada página (`base.html` tem o menu e o player e é reaproveitado).
- `static/css/style.css` — cores e visual. As cores estão no topo (`:root`).
- `static/js/sprites.js` — o desenho do Diego e da Vitória (cores de pele/cabelo/faixa).
- `static/js/game.js` — o jogo. Cada fase é um item da lista `LV` (plataformas `pl`, corações `h`).
- `static/images/` — fotos já otimizadas (foto1..foto10). Troque pelo mesmo nome para mudar uma foto.
- `declaracao.txt` — **escreva aqui a sua declaração**; aparece na página final.

## Música
Coloque um arquivo que você tenha direito de usar em `static/audio/musica.mp3`. O player ativa sozinho e nunca toca sem clique.
Não incluí a música do Luan Santana por causa de direitos autorais.

## Publicar
**GitHub (guardar o código):** instale o Git, depois `git init`, `git add .`, `git commit -m "site"`, crie um repositório vazio no github.com e siga os comandos `git remote add origin ...` e `git push -u origin main` que ele mostra.
**Hospedar o Flask:** GitHub Pages NÃO roda Flask. Use Render.com ou PythonAnywhere: conecte o repositório, comando de build `pip install -r requirements.txt`, comando de start `gunicorn app:app` (adicione `gunicorn` no requirements.txt).
**Versão estática (GitHub Pages):** dá com a biblioteca Frozen-Flask, que gera HTML pronto. Limite: a página final lê `declaracao.txt` na hora de gerar, então regenere o site depois de editar.
