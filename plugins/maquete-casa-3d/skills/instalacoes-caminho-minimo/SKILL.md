---
name: instalacoes-caminho-minimo
description: Planeja elétrica, rede, câmeras, água, esgoto e gás de uma casa dentro da maquete 3D, com rotas pelo caminho mínimo nas paredes e no forro, circuitos, quadro e totais em metros. Usar quando pedirem "planejar as tomadas", "onde passa a fiação", "caminho dos canos", "otimizar eletroduto", "circuitos do quadro", "esgoto da casa", "rede e câmeras", "tem fio fora da parede", ou ao revisar instalações de uma maquete feita com a skill maquete-casa.
---

# Instalações com caminho mínimo

As rotas são geradas a partir das paredes da maquete. Os fios correm por dentro das paredes e por cima do forro, sempre em trechos retos. Tocar num ponto mostra o caminho dele até o quadro, com metros e circuito. O algoritmo está descrito em `references/algoritmo.md` (funções `graph(`, `steiner(`, os dados `ELEC` e `AG`). Ao trabalhar numa maquete já feita, procurar esses nomes no próprio arquivo.

## Fluxo

1. **Pontos primeiro.** Listar os pontos em `I` com `hp()` (coordenadas da casa) e `lp()` (coordenadas do lote).
   - Elétrica: `tom`, `tom2` (220 V), `tue` (uso específico), `int`, `luz`.
   - Rede e câmeras: `rede`, `ap`, `cam`, `qdt`, `nvr`.
   - Água e esgoto: `af`, `aq`, `esg`.
   - Gás: `gas`, `gasb`.
   - Quadro: `qdc`.

   Cada ponto leva a face da parede (`'+x'`, `'-z'`...), o cômodo e um rótulo em linguagem de obra. Colocar só o que a pessoa vai usar e perguntar onde fica o padrão, o quadro e o roteador.
2. **Grafo das paredes.** Montar o grafo com as linhas de centro das paredes na altura do forro, projetando junções e cruzamentos. Fazer uma grade de Hanan (linhas pelas coordenadas dos pontos e do quadro), descartar linhas a menos de 15 cm umas das outras e manter as coordenadas obrigatórias. Ver `references/algoritmo.md`.
3. **Árvore por circuito.** Usar Prim–Dijkstra com α=1, que dá a árvore de caminhos mais curtos a partir do quadro. O eletroduto final é a união das árvores, então trechos compartilhados contam uma vez só.
4. **Agrupar caixas vizinhas.** Caixas na mesma parede (nas duas faces) a até 0,6 m, ou tomadas do mesmo circuito a até 3 m, viram um grupo sem porta ou janela no meio. A caixa mais alta sobe ao forro e as outras se ligam a ela na parede. Isso elimina descidas paralelas.
5. **Casos especiais.**
   - Luz em área aberta (gourmet, garagem) segue a estrutura do telhado a partir da parede da casa, nunca sobe do chão.
   - O quintal usa valas retilíneas a partir de uma caixa de passagem externa.
   - Dados correm 7 cm ao lado da energia, nunca no mesmo tubo.
   - Muro de divisa não se fura: usar contraparede.
6. **Água e esgoto.**
   - A água fria sai da caixa e a quente do aquecedor, correndo no entreforro e descendo na parede.
   - Pontos externos podem sair da linha da rua.
   - O esgoto desce sob o piso até um coletor com caimento para a rua: começa raso nos fundos e aprofunda até a frente. Usar 1% para 100 mm (2% para 75 mm ou menos), com caixa de gordura nas pias e caixas de inspeção.
7. **Pluviais e ventilação.** Modelar calhas ao longo dos beirais, condutores de 100 mm nos cantos, caixas de areia, rede pluvial rasa até a rua (separada do esgoto), canaleta na frente da garagem e tubos de ventilação DN50 do esgoto até 30 cm acima do telhado. Ficam numa camada própria, ligada no modo Obra.
8. **Conferir.** Rodar `scripts/checar_paredes.py`, que lista os trechos abaixo do forro a mais de 10 cm de uma parede. Ignorar valas enterradas e o que está sob o piso. Conferir o sentido do caimento do esgoto. Comparar o total de eletroduto antes e depois de cada mudança e dizer os metros economizados.
9. **Mostrar.** Na legenda, uma camada por sistema. Trechos enterrados ficam mais claros. O muro não é cortado no modo paredes baixas, porque é a referência dos pontos externos. No modo Obra entram também os blocos cheios, a fundação indicativa, a sondagem e as pluviais. O "Ver um por um" percorre os pontos de cada tipo com a câmera (ver `maquete-casa/references/interface.md`).

## Regras de obra (resumo, detalhes em `references/regras-obra.md`)

- Ter um circuito para cada equipamento forte: chuveiro 220 V 40 A com cabo de 6 mm² e DR, micro-ondas, air fryer, lava e seca e geladeira. Pôr DR nas áreas molhadas e externas e DPS no quadro.
- Deixar neutro e caixa 4×2 funda em todas as caixas de interruptor, mesmo nas comuns.
- Câmeras PoE recebem um Cat6 do gravador por câmera e não precisam de tomada. Câmeras Wi-Fi tiram energia de um ponto vizinho, com fase direta puxada junto com a da lâmpada.
- O gás de botijão P13 fica num abrigo ventilado encostado na parede, longe de caixa de gordura, ralo e tomada.
- Sempre ler a sondagem quando houver (`references/solo.md`).

Não substituir o projeto elétrico, hidráulico ou estrutural assinado. Dizer isso uma vez, sem repetir a cada resposta.
