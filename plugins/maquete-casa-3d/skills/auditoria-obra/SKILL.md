---
name: auditoria-obra
description: Audita a maquete 3D da casa antes da obra com 4 auditores em paralelo (fidelidade à planta, elétrica e rede, hidráulica e solo, construtibilidade), consolida o que bloqueia a obra, corrige na maquete o que for erro de modelagem e separa o que vai para arquiteta, engenheiro, eletricista e encanador. Usar quando pedirem "faz uma auditoria", "está tudo ok para construir?", "valida a maquete", "revisa antes da obra", "o que falta para começar a obra".
---

# Auditoria antes da obra

Diga a verdade sobre o estado do projeto. "Ainda não dá para construir, faltam estas 5 decisões" é um resultado bom quando é o caso.

## Fluxo

1. **Preparar o ambiente.** Gerar a página de teste com o three local e uma cópia de debug que exponha `window.__E={ELEC,I,WALLS,HX,HZ,YH,VIEWS,LAYN,ROUTES}` logo antes de `window.__casa=`. Subir o servidor (`python3 -m http.server 8765`). Extrair o texto do memorial e da sondagem (`pdftotext -layout`) e rasterizar as pranchas. Criar uma pasta `auditoria/`.
2. **Disparar os 4 agentes em paralelo, em segundo plano.** São eles `auditor-planta`, `auditor-eletrica`, `auditor-hidraulica-solo` e `auditor-construtibilidade` (modelo sonnet, para equilibrar custo e qualidade). Passar a cada um:
   - os caminhos dos arquivos e as convenções de coordenadas;
   - o que já foi decisão do dono, para não virar "erro" (por exemplo, janela de banheiro mais alta);
   - o arquivo de saída (`auditoria/1_planta.md` a `4_construtibilidade.md`);
   - a regra de só leitura.
3. **Enquanto rodam**, avisar a pessoa em 4 linhas o que cada um verifica. Se algo grave já for evidente (por exemplo, sapata no memorial contra solo mole na sondagem), dizer logo.
4. **Consolidar.** Ler as linhas BLOQUEIA e CORRIGIR dos 4 relatórios e separar em três grupos:
   - **Bloqueia a obra:** decisões que precisam vir antes. Típicos: fundação contra a sondagem, piscina abaixo do lençol, águas pluviais sem projeto, cota da rede de esgoto da rua, padrão e demanda de energia, estrutura da torre da caixa d'água.
   - **Erro da maquete:** corrigir na hora (ver abaixo).
   - **Para cada profissional:** arquiteta, engenheiro estrutural, eletricista e encanador ou projeto hidrossanitário.
5. **Corrigir na maquete** o que for erro de modelagem. Testar (erros, teste funcional, checagem de paredes, capturas) e publicar.
6. **Segunda rodada antes de dizer "pronta".** Correções criam problemas novos (na rodada real, 15 deles). Disparar dois agentes em paralelo:
   - **verificador** (sonnet): item a item da rodada 1, marca RESOLVIDO, PARCIAL, NÃO RESOLVIDO ou NOVO PROBLEMA, com a medida;
   - **varredura de mestre de obras** (sonnet): olhar novo de quem executa (sequência de obra, vergas e contravergas, níveis e caimentos de pisos molhados, soleiras, portão, encontros de telhado, usabilidade do modo Obra e do "Ver um por um" para a equipe).

   Depois, um **corretor** (opus) aplica só o que for modelagem, com tabela item | feito | evidência e as regressões que achou. Revisar as capturas e atualizar a maquete.
7. **Responder** com o veredito, a lista do que corrigiu, a lista por profissional e a oferta de transformar tudo num documento para mandar à arquiteta e ao engenheiro.

## Achados que se repetem (checar sempre)

- Condensadora ou aparelho dentro do telhado. Ponto dentro de vão de janela ou porta, ou colado no batente. Interruptor atrás da cabeceira.
- Riser de cabo subindo pelo vão de uma janela.
- Regex de circuito que não casa com o rótulo (por exemplo, "lava e seca" contra `/lavar/`).
- Paredes internas com espessura diferente do memorial.
- DR faltando em circuitos de cozinha, serviço, garagem, banheiro e área externa. Chuveiro sem eletroduto próprio. Quadro pequeno demais. Tronco com muitos circuitos.
- Esgoto sem ventilação e sem desconectores; caixa de gordura na linha do coletor ou sob laje; água passando abaixo do esgoto ou dentro de caixa.
- Nenhuma água pluvial modelada.
- Bomba da piscina sem espaço sob o deck.
- Faixas de blocos cheios sobre janelas.
- Fundação desenhada acima do terreno.
- Telhado de anexo que não encosta na casa (vão, falta de rufo).
- Regex de circuito largo demais (`/lava/` pegou "lavabo").
- Tomada movida para fora de um vão caindo sobre o fogão ou atrás de armário.
- Dreno do ar atravessando janela; ramal hidráulico correndo dentro da viga baldrame (cruzar sempre na perpendicular, por baixo ou por cima).
- Pontos 1,5 cm dentro da face depois de mudar a espessura das paredes.
- Ventilação do esgoto colada no tronco elétrico ou aparente na fachada.
- Cabo de câmera atravessando um telhado novo.
- Tour com a câmera fora do lote ou atrás de parede, e pontos altos "flutuando" porque o tour corta as paredes.
- Estrutura ausente na maquete: vergas, contravergas e cintas (camada "Estrutura" no modo Obra). Pilares só com o projeto estrutural.

## Limites

Não dimensionar estrutura, fundação nem piscina na auditoria. Apontar o risco com os dados medidos e encaminhar ao engenheiro. Se a pessoa pedir os projetos, passar para a skill `anteprojetos-complementares`. Citar norma de memória só com a marca "confirmar o texto".
