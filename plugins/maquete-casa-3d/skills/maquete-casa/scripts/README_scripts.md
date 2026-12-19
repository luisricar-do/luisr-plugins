# Scripts de teste

Preparação (uma vez): `npm i three@0.160.0` e `pip install playwright pillow` (e `playwright install chromium` se não houver Chrome).

Copiar a maquete para a pasta de teste com o three local:
    sed 's#https://cdn.jsdelivr.net/npm/three@0.160.0/#/node_modules/three/#g; s#<link href="https://fonts.googleapis.com[^>]*>##' index.html > teste/index.html
    cd teste && python3 -m http.server 8765 &

Depois: checar_erros.py, teste_funcional.py, fotos.py (todos aceitam a URL como primeiro argumento).
