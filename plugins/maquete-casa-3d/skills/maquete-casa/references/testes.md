# Testes antes de publicar

## Ambiente
- Instalar uma vez com `npm i three@0.160.0` e `pip install playwright`. Usar o Chrome do sistema ou o Chromium do Playwright com `--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist` (WebGL por software).
- Copiar o HTML para a pasta de teste trocando o CDN pelo `node_modules` local e tirando o Google Fonts:
  `sed 's#https://cdn.jsdelivr.net/npm/three@0.160.0/#/node_modules/three/#g; s#<link href="https://fonts.googleapis.com[^>]*>##' index.html > teste/index.html`
- Servir com `python3 -m http.server 8765`, rodando em segundo plano. O servidor às vezes cai: se aparecer `ERR_CONNECTION_REFUSED`, subir de novo.

## Checagem de sintaxe rápida
Extrair o `<script type="module">` e rodar `node --check`. Isso pega erros como `for(;)` vindo de um replace mal feito.

## Scripts (em `scripts/`)
- `checar_erros.py URL`: abre a página e lista os `pageerror`. Precisa voltar `[]`.
- `teste_funcional.py URL`: clica em todas as opções de pisos, paredes e móveis e confere que a seleção mudou. Também testa os presets, desfazer, código de compartilhar, salvar combinação, todas as vistas e todas as luzes.
- `fotos.py URL saida/ "nome=js" ...`: tira capturas executando JS na página, por exemplo `"sala=c.goView('sala',true)"` ou `"noite=c.setLight('noite');c.goView('geral',true)"`. A página expõe `window.__casa` com `goView`, `setLight`, `cam(pos, alvo)`, `walkStart` e `tab`.
- `checar_paredes.py URL` (na skill de instalações): lista os trechos de fio ou cano abaixo do forro que estão a mais de 10 cm de uma parede.

## Debug das instalações
Criar uma cópia de teste que exponha `window.__E={ELEC,I,WALLS,...}` logo antes de `window.__casa=`. Com isso dá para medir comprimentos, circuitos e conferir agrupamentos sem mexer no arquivo publicado.

## Olhar as capturas
- Montar uma folha com 2 a 5 capturas lado a lado (PIL) e ler a imagem antes de publicar.
- Testar desktop (1440×900) e celular (390×844, `is_mobile`, `has_touch`).
- Para objetos pequenos (boleira, garrafa), aproximar a câmera com `c.cam([...],[...])` em coordenadas do lote.

## Publicar
- Publicar com `publish_files`, mantendo o mesmo slug. Passar `base_version` (de `list_files` ou da última publicação) e `shared_live` se o artifact já estiver compartilhado.
- Guardar uma cópia `/tmp/index_bak_X.html` antes de cada mudança grande, para voltar se quebrar.
