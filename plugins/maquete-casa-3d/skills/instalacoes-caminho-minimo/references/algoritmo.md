# Algoritmo de rotas (elétrica e rede)

## 1. Grafo `graph(walls, yf)`
- Usar como arestas as linhas de centro das paredes (`d:'x'` e `d:'z'`) do nível em questão. `yf(x,z)` dá a altura de correr naquele ponto: o forro reto, ou logo abaixo do telhado no forro inclinado.
- Projetar as pontas de paredes a menos de 24 cm de outra parede sobre ela (junções em T) e criar os cruzamentos.
- Funções:
  - `node([x,z])` cria ou reaproveita um nó;
  - `attach(seg, p)` projeta um ponto na aresta e a divide;
  - `nearest(p)` acha a aresta mais próxima;
  - `segFor(wall)` acha a aresta de uma parede;
  - `done()` monta a adjacência.

## 2. Grade de Hanan `grid(inside, must, m=1.15)`
- Traçar linhas em x e em z por todas as coordenadas de terminais (pontos, quadro, saídas), só dentro do polígono `inside` (a casa). Isso deixa o forro "atravessar" cômodos em linha reta.
- Descartar linhas a menos de 15 cm umas das outras, mas sem tirar as coordenadas obrigatórias (`must`: luzes de teto e o quadro). Sem isso, luzes ficam isoladas e o caminho dá voltas.
- Dividir as arestas de parede nos cruzamentos com a grade, antes de `done()`.

## 3. Árvore `steiner(root, terms, α)`
- Prim–Dijkstra: o custo de ligar um nó é `α·dist_da_raiz + aresta`. Com α=1 vira a árvore de caminhos mínimos, o melhor quando o comprimento de cada ponto até o quadro importa. Exemplo: o pendente da sala caiu de 11 m para 4,5 m.
- Fazer uma árvore por circuito. O eletroduto total é a união das arestas: chave = par de pontos arredondados a 2 casas, contada uma vez.

## 4. Agrupamento de caixas
- Pontos na mesma parede, em qualquer face, viram um grupo se estiverem a ≤0,6 m, ou a ≤3 m quando são tomadas do mesmo circuito, desde que não haja porta ou janela entre eles.
- O quadro a ≤0,9 m liga direto.
- O ponto mais alto do grupo (ou o quadro) é quem sobe ao forro. Os outros se encadeiam na parede (`chainUp`).

## 5. Áreas abertas e externas
- Luz de gourmet ou garagem e câmera da garagem: a rota sai da parede da frente da casa e segue em z pela estrutura do telhado, na altura de `gy(x)` (por baixo da telha), até o ponto.
- Quintal: árvore gulosa retilínea de valas a partir de uma caixa de passagem junto ao quadro, com um tronco num x fixo. A árvore gulosa economizou 29 m frente a ligar cada ponto à vala mais próxima.
- Itens no muro: subir colado à face interna do muro. O muro não é cortado na vista de paredes baixas.

## 6. Rede
- Usar um grafo separado na altura `cY-0,1`, 7 cm ao lado da energia, com raiz no roteador (`qdt`).
- Fibra: num eletroduto enterrado só dela, do poste até o rack.
- Cat6: do rack ao roteador 2 e, com câmeras PoE, um por câmera. Na saída para fora, encostar na parede ou na estrutura.

## 7. Água
- A fria sai da caixa d'água (torre) e a quente do aquecedor (no telhado), em grafos próprios com a quente 7 cm ao lado e isolada. Descem na parede até o ponto.
- A edícula é alimentada pela parede do fundo, enterrada.
- Torneiras externas e a pia da gourmet saem da linha da rua, que já passa enterrada.

## 8. Esgoto
- Cada ponto desce sob o piso (piso −0,35) e vai até um coletor no corredor.
- O coletor tem caimento para a rua: `yC(z) = topo − i·(z − z_início)`, com i = 1% para 100 mm. Conferir que o fundo é o ponto mais raso.
- Pôr caixa de inspeção nas mudanças e caixa de gordura nas pias.
- Com lençol raso, manter tudo acima do nível d'água (ver `solo.md`).

## 9. Rotas feitas à mão
Passar as rotas à mão por `orth()`, que quebra diagonais em trechos x, y e z. Desenhar tudo junto: cilindros finos unidos por camada e cor (`mergeGeometries`), com `depthTest:false`. Trechos com y < 0,05 vão num grupo próprio, mais claro (enterrado).

## 10. Interação
- `ELEC.paths[pid]` guarda o caminho de cada ponto até o quadro, com o comprimento e o circuito. `showElec`, `showNet` e `showAgua` destacam o caminho e mostram o cartão.
- Tocar num interruptor destaca as luzes que ele comanda (`ELEC.sw`).
