# Arquitetura do código (arquivo único)

Esta é a anatomia de uma maquete feita com este método, na ordem em que as partes aparecem no arquivo.

## Cabeçalho
- O `importmap` aponta `three` e `three/addons/` para `https://cdn.jsdelivr.net/npm/three@0.160.0/`. Usar OrbitControls, RoomEnvironment e `mergeGeometries` (BufferGeometryUtils).
- A fonte vem do Google Fonts (Barlow). Para testar offline, o teste troca o CDN por `node_modules` (ver testes.md).
- O CSS usa variáveis com `light-dark()` para tema claro e escuro. O layout é em grid: maquete à esquerda e painel de 410 px à direita. No celular a maquete ocupa a tela toda e o painel vira gaveta.

## Coordenadas
- Lote em metros. `L(x,y,z)` converte do lote para o mundo, centralizando o lote na origem: `new THREE.Vector3(x-cx, y, z-cz)`.
- `HX`, `HZ` são o canto da casa no lote; `hx(x)=HX+x` e `hz(z)=HZ+z` convertem da planta da casa para o lote. `H(x,z)` e `H3(x,y,z)` fazem o mesmo com o nível do piso.
- Níveis: `YH` (piso da casa), `YG` (gourmet), `YE` (edícula), `YC` (calçada), `YGR` (grama).
- Linhas oblíquas do lote: `bz(x)` (divisa do fundo) e `fz(x)` (frente). Paredes que seguem a divisa usam `d:'s'`.

## Geometria básica
- `mesh(geo, mat, pai, sombra)`, `bx(pai, mat, w, h, d, x, y0, z, rotY)` (caixa apoiada em y0) e `cy(pai, mat, rTopo, rBase, h, x, y0, z, seg)`.
- `std({...})` cria MeshStandardMaterial com `envMapIntensity` baixo, porque o RoomEnvironment estoura as cores.
- Texturas procedurais em canvas: madeira (veios), porcelanato (juntas), pedra (veios), tecido. Usar `worldUV(geo)` para a escala ficar em metros, igual em todas as paredes.

## Paredes
- `Wh(z, x1, x2, opts)` cria parede ao longo de x e `Wv(x, z1, z2, opts)` ao longo de z.
- `opts`: `{H, t, y0, f:[materialFaceA, materialFaceB], op:[[ini, fim, peitoril, topo, 'j'|'d']]}`.
- `buildWalls()` corta a parede em pedaços em volta das aberturas e respeita o modo "paredes baixas" (corte a 1,15 m).
- Esquadrias (vidro, caixilho, portas de madeira) são geradas a partir de `op`.

## Telhado e forro
- O objeto `RF` guarda beirais, cumeeiras e zonas. `yL(x)` e `yR(x)` dão a altura de cada água, e `yRoof(x,z)` a altura num ponto qualquer.
- `ceilH(x,z)` dá a altura do forro. `FLATZ` lista as zonas de forro reto (quartos e banhos); no resto o forro segue o telhado.
- Grupos separados (`roofG`, `roofIn`) permitem esconder o telhado e mostrar o forro por dentro.

## Catálogo e estado
- `KEYS = [{k, tab, t, a(m²), l:[opções], d}]`. Cada opção é `{id, n, c, k:'tipo de textura', tag:'projeto'|'moodboard'}`.
- `PRESETS = [{id, n, d(justificativa), s:{chave:opção}}]`.
- `S = {v, sel, moved}` vai para o `localStorage` com `try/catch`. Usar a pilha `hist` para desfazer e `snap()` para o código de compartilhar em base64.
- Migrações: `if(!(S.v>=N)){ajustes; S.v=N}`, uma para cada mudança que invalida móveis movidos ou opções salvas. A ordem importa: v3 antes de v4.
- `apply(k)` troca material ou textura e `applyAll()` aplica tudo.

## Móveis
- Construtores `B.nome(g, ...)` feitos de `bx` e `cy`, com `userData.info` em cada malha relevante.
- `place(id, nome, x, z, y, rot, build, movel=true)` guarda a posição base em `userData.base` para "voltar ao lugar".
- Mover móveis: modo próprio com arrastar no plano do piso, girar 90°, voltar ao lugar e Pronto.

## Vistas
- `VIEWS = [{id, n, p:[câmera], t:[alvo], roof, low, lab, fov, g:'grupo', s:'subtítulo'}]`. As vistas com `g` aparecem agrupadas em Cômodos ▾.
- `goView(id, instantâneo)` faz a transição com tween de 950 ms e liga ou desliga telhado, paredes baixas e nomes. A vista Planta liga as medidas.

## Passeio
- `WK = {on, yaw, pitch, h}`, com colisão contra paredes (`collect()`) e altura dos olhos ajustável.
- Teclado: WASD e setas andam e QE sobem e descem. A rodinha ou o trackpad de dois dedos anda e vai para os lados. Arrastar olha. Esc sai.
- O joystick aparece só em tela de toque (`@media (pointer:coarse)`).

## Luz
- `setLight('manha'|'meio'|'tarde'|'noite')` define a posição do sol (DirectionalLight com sombra), o céu de fundo e a intensidade do ambiente.
- Na noite, cada ponto de luz do projeto vira uma PointLight (ou SpotLight para refletor), e a luminária brilha com MeshBasicMaterial. As arandelas do mesmo corredor são agrupadas numa luz só, para não pesar.

## Rótulos e medidas
- `#labels` são rótulos HTML projetados da posição 3D, com nome, área e medidas do cômodo.
- `DIMS` são cotas de paredes, corredores e vãos, posicionadas sem sobrepor os rótulos (`placeDims` com as caixas `LBX`).

## Instalações (resumo)
- Os pontos ficam em `I = [[tipo, x, y, z, face, cômodo, rótulo, extra]]`, criados com `hp()` (coordenadas da casa) e `lp()` (coordenadas do lote).
- As rotas ficam em `ROUTES` (feitas à mão e passadas por `orth()`) e `AUTO` (geradas pelo algoritmo). Ver a skill `instalacoes-caminho-minimo`.
- A camada `instL[k]` tem uma chave por legenda (`LAYN`). Tocar num ponto mostra o caminho até o quadro (`showElec`, `showNet`, `showAgua`).

## Desempenho
- Renderizar sob demanda (`invalidate()`), sem loop contínuo parado.
- Juntar os tubos com `mergeGeometries` por camada e cor, com `depthTest:false` para ver através das paredes.
- Sombras só no sol principal. Usar `castShadow=false` em itens pequenos.
