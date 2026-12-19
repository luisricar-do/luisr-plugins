# Auditoria contra a planta

Fazer antes de mexer em acabamento ou instalação. Uma parede 20 cm fora contamina tudo o que vem depois.

1. Rasterizar as pranchas do PDF em PNG com `pdftoppm -r 150`, uma por página: planta baixa, layout, cortes, fachadas e cobertura.
2. Calibrar a escala. Escolher duas cotas conhecidas na imagem (por exemplo, as faces externas da casa) e calcular `S` (px por metro) e a origem `X0, Y0` em pixels que corresponde a `(HX, HZ)`.
3. Exportar as paredes modeladas para `walls.json` com direção, linha de centro, início, fim, espessura e aberturas.
4. Rodar `scripts/sobrepor_planta.py` para pintar as paredes em vermelho translúcido, as janelas em azul e as portas em verde sobre a planta. Recortar em faixas para ler com zoom.
5. Corrigir o que não bate: a posição de parede, a largura de vão, o peitoril (ver os cortes) e a altura de forro (ver os cortes e o memorial).
6. Conferir as áreas dos cômodos contra o quadro de áreas, com tolerância de 2%.
7. Comparar capturas da maquete com o 3D da arquiteta nos mesmos ângulos: fachada frontal, lateral e gourmet.
8. Ler o memorial descritivo e anotar os acabamentos do projeto. Eles viram o preset "Projeto original" e a tag `projeto` nas opções.

Registrar as suposições, por exemplo uma cota ilegível ou um peitoril que não aparece no corte, e dizer quais são à pessoa.
