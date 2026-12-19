---
name: maquete-casa
description: Monta uma maquete 3D interativa de uma casa a partir da planta (PDF, foto ou medidas), com troca de pisos, paredes, marcenaria e móveis, passeio em primeira pessoa e vistas por cômodo, publicada como artifact. Usar quando pedirem "faz a maquete da casa", "quero ver a casa em 3D", "maquete interativa do projeto", "testar acabamentos na planta", "montar a casa do cliente em 3D", ou para continuar e ajustar uma maquete já feita.
---

# Maquete 3D interativa de casa

Transformar a planta de uma casa num arquivo HTML único com Three.js. O resultado é publicado como artifact e a pessoa gira a casa, entra nos cômodos, troca acabamentos e móveis e, depois, planeja as instalações. Se a pessoa já tiver uma maquete feita com este método, partir dela. Senão, montar seguindo a anatomia de `references/arquitetura-codigo.md`.

## Fluxo

1. **Reunir a fonte.** Pedir a planta baixa com cotas, cortes, fachadas, quadro de áreas e memorial descritivo. Pedir também o 3D da arquiteta, se houver, e a localização do terreno (lat/long). Ler tudo antes de modelar. Rasterizar o PDF em páginas PNG para olhar cada prancha.
2. **Fixar o sistema de coordenadas.** Metros, origem num canto do lote, x na largura e z na profundidade. Criar `HX`/`HZ` (canto da casa no lote) e as conversões `hx()`/`hz()` da planta da casa para o lote. Criar níveis por bloco (piso da casa, gourmet, edícula, calçadas). Ver `references/arquitetura-codigo.md`.
3. **Modelar paredes como dados.** Usar uma lista `WALLS` com a direção, a linha de centro, o início e o fim, a altura, a espessura, os materiais das duas faces e as aberturas (`[ini, fim, peitoril, topo, 'j'|'d']`). Paredes oblíquas viram segmento inclinado. Tudo, inclusive as instalações, deriva dessa lista.
4. **Auditar contra a planta antes de seguir.** Sobrepor as paredes modeladas na imagem da planta com `scripts/sobrepor_planta.py`. Corrigir até as paredes, portas e janelas baterem com as cotas. Conferir as áreas contra o quadro de áreas. Ver `references/auditoria-planta.md`.
5. **Telhado, forro e estrutura.** Modelar as águas com funções de altura (`yL(x)`, `yR(x)`), o forro inclinado ou reto por zona (`ceilH`) e o pergolado. Essas funções servem depois para o estudo solar e para passar cabos por cima do forro.
6. **Catálogo de acabamentos.** Criar `KEYS`, uma entrada por superfície trocável, com aba, título, área em m² e lista de opções. Criar `PRESETS`, combinações prontas com nome e justificativa. As texturas são procedurais em canvas (madeira, porcelanato, cimentício, pedra), então não dependem de arquivos externos. Marcar a opção que vem do projeto ou do moodboard.
7. **Móveis.** Usar construtores `B.xxx(g)` feitos de caixas e cilindros (`bx`, `cy`). Posicionar com `place(id, nome, x, z, y, rot, build, móvel?)`. Dar a cada peça um `userData.info` para o toque mostrar o que é. Colocar só os móveis que a pessoa citou ou que estão no 3D da arquiteta.
8. **Interface.** Seguir `references/interface.md`:
   - barra de cima com Exibir ▾, o modo Casa | Instalações | Sol e Luz ▾;
   - barra de baixo com Andar pela casa, Casa toda, Planta, Fachada e Cômodos ▾;
   - painel com abas;
   - no celular, gaveta que sobe.
9. **Estado.** Guardar seleção e móveis movidos em `localStorage`, dentro de `try/catch`. Ter desfazer, salvar combinações e um código para copiar e colar. Versionar o estado (`S.v`) e escrever migrações quando um móvel ou opção mudar de lugar.
10. **Testar e publicar.** Rodar os scripts de `scripts/` em Chrome headless com swiftshader:
    - `checar_erros.py`: erros de página;
    - `teste_funcional.py`: todas as opções, presets, desfazer, código e vistas;
    - `fotos.py`: capturas por vista.

    Olhar as capturas antes de publicar. Publicar com a ferramenta de artifacts (arquivo único `index.html`) e republicar no mesmo slug a cada rodada. Ver `references/testes.md`.

## Instalações, sol e obra

Quando a pessoa quiser planejar tomadas, luz, água, esgoto, rede ou câmeras, carregar a skill `instalacoes-caminho-minimo`. Para placas e orientação do telhado, carregar `estudo-solar-terreno`. Para decidir o que entra na obra agora e o que fica para depois (ar, solar, aquecedor, câmeras), e para o modo Obra (blocos cheios, fundação, sondagem), carregar `obra-agora-depois`. Se houver sondagem do solo, ler antes de definir esgoto, valas e piscina. Para os projetos complementares calculados (hidrossanitário, pluvial, elétrico, estrutura da torre e do telhado, piscina) e para levá-los para dentro da maquete, carregar `anteprojetos-complementares`.

## Antes de dizer que está pronta

Rodar a skill `auditoria-obra`. Os 4 auditores (planta, elétrica, hidráulica e solo, construtibilidade) trabalham em paralelo; depois consolidar, corrigir e fazer a segunda rodada (verificação e varredura nova), porque as correções criam problemas novos.

## Regras que vieram de correções reais

Ler `references/licoes.md` antes de começar. As principais:

- Fiel à planta primeiro, bonito depois. Toda medida vem da planta ou é dita como suposição.
- Toda mudança pedida vira teste e captura antes de publicar. Mostrar o resultado e não descrever o esforço.
- No desktop, nada de joystick. No passeio, teclado (WASD, setas, QE) e mouse; o zoom e a velocidade seguem o ponteiro.
- Menus enxutos: nada de 12 botões numa linha. Agrupar em menus suspensos e manter tudo sem rolagem horizontal.
- Cômodos repetidos (banheiros 1/2/3, escritórios) ficam num menu de escolha, não em botões soltos.
- Responder em PT-BR, direto, resultado primeiro.
