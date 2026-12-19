# Sondagem (SPT) e o que ela muda

1. Extrair o texto com `pdftotext -layout` e rasterizar as páginas de locação e dos perfis (`pdftoppm -r 150`).
2. Anotar de cada furo:
   - a cota da boca;
   - as camadas (profundidade, tipo e cor);
   - o SPT por metro;
   - o **NA final** (nível d'água estabilizado), além do inicial e do medido, com a data.
3. Localizar os furos no lote pela planta de locação, pelas distâncias às divisas. As coordenadas UTM costumam vir com a nota "conferir em campo".
4. Mostrar no modo Obra: um cilindro por furo, com as camadas coloridas e tocáveis, e um plano azul translúcido no NA.

## Leituras que mudam o projeto
- **NA raso (≤1,5 m):**
  - esgoto e caixas o mais rasos possível, com o caimento mínimo;
  - valas de elétrica e dados acima do NA;
  - casa de máquinas da piscina no nível do chão, sem poço;
  - avisar sobre o empuxo na piscina vazia e o rebaixamento do lençol na escavação.
- **Solo mole (SPT ≤ 4) por vários metros:** avisar que a fundação rasa provavelmente não serve e que o tipo e a profundidade das estacas vêm do projeto estrutural.
- **Aterro no topo:** piso e calçadas precisam de compactação.
- **Época da medição:** em mês seco, o NA na chuva tende a subir.

Separar o fato (o que o relatório mediu) da recomendação (o que o engenheiro decide).
