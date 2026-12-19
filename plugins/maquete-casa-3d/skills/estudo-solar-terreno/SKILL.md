---
name: estudo-solar-terreno
description: Calcula o caminho do sol no ano para o terreno (latitude e longitude), a energia que cada água do telhado recebe com as sombras da própria casa e a melhor posição para placas solares e aquecedor, e desenha o mapa de sol e os arcos na maquete 3D. Usar quando perguntarem "melhor lado do telhado para as placas", "rota do sol no terreno", "quanto sol bate no telhado", "o telhado X é melhor?", "estudo solar da casa", ou antes de posicionar placas na maquete.
---

# Estudo solar do terreno

Responder com números: quantos kWh/m² por ano cada água recebe, quanto a sombra tira e quanto perde no inverno. O resultado vira o modo "Sol" da maquete: o telhado pintado do roxo (pouco sol) ao amarelo (muito sol) e os arcos do sol em 21/jun, 21/mar–set e 21/dez.

## Fluxo

1. **Dados do terreno.** Pegar latitude, longitude e altitude (pela localização do lote ou perguntando). Pegar o norte da planta, que vira a variável `NORTH0` na maquete, e as águas do telhado com orientação e inclinação (`RF`, `yL`, `yR`).
2. **Irradiância.** Rodar `scripts/irradiancia.py LAT LON ALT "GHI mensal"`:
   - usa o pvlib com céu limpo (Ineichen), escalado mês a mês para a média de radiação global da região;
   - a média vem do Atlas Solarimétrico ou do CRESESB, por exemplo SunData; usar "auto" só para uma ordem de grandeza;
   - gera as amostras de sol a cada 4 dias, de meia em meia hora.
3. **Sombra da própria casa.** Expor na página de teste `window.__solar(suns, passo)`, que lança raios de cada ponto de cada água contra o telhado, a torre, as paredes e os muros (código em `references/metodo.md`). Rodar `scripts/sombras.py`, que leva alguns minutos com swiftshader.
4. **Analisar.** Rodar `scripts/analisar.py`. Ele dá, por água, o azimute, a energia livre, a média com sombra, o % de sombra e o inverno, e grava `map.json` para pintar o telhado (`SUNMAP` embutido no HTML, [x, y, z, valor, normal]).
5. **Decidir e explicar.** Comparar com a melhor orientação teórica (norte, inclinação ≈ latitude). Considerar o clima local: tarde de verão com mais nuvem favorece o lado da manhã. Dizer a perda em %, não só qual é o melhor.
6. **Maquete.**
   - O modo Sol mostra o mapa, os arcos e a legenda.
   - As placas e o aquecedor ficam na água escolhida: opacos na vista da casa com telhado, translúcidos com a etiqueta FUTURO nas instalações se forem comprados depois.
   - Os cabos das placas descem por fora, embaixo do beiral, até o inversor atrás do quadro.

## Resultado de referência (terreno a ~22,7° S, serra do Sudeste)

- A água leste-nordeste a ~17° recebeu ~1.745 kWh/m²/ano sem sombra, 2–3% abaixo do ótimo.
- A oeste-sudoeste ficou ~8% menor.
- A edícula, voltada para norte-noroeste, recebe ~3% mais no total, mas a casa faz sombra nela no inverno.
- Decisão: manter as placas na água leste-nordeste da casa.

Separar o fato (cálculo) da suposição (GHI estimado, sombra de vizinhos e árvores não modelada).
