---
name: anteprojetos-complementares
description: Faz os anteprojetos complementares de uma casa (hidrossanitário e pluvial, elétrico com quadro e aterramento, estrutura da torre e do telhado com aquecedor, piscina contra o lençol) calculados por norma, num documento para o engenheiro conferir e assinar, e leva o resultado para dentro da maquete 3D. Usar quando pedirem "faz o projeto hidráulico/elétrico", "dimensiona a caixa d'água", "calcula o quadro", "a piscina flutua?", "consegue fazer os projetos complementares?", ou depois de uma auditoria que listou o que depende do engenheiro.
---

# Anteprojetos complementares

Entregar cálculo, não opinião: cada disciplina sai com números, norma citada pelo item e o que o engenheiro precisa decidir. Dizer logo na primeira resposta que isso é anteprojeto. Prefeitura, concessionárias e obra exigem projeto com ART (CREA) ou RRT (CAU), e o que se entrega aqui encurta o trabalho do profissional, não o substitui.

## Fluxo

1. **Abrir o documento primeiro.** Criar o documento (tipo Docs, quando houver) com uma seção pendente por disciplina, mais "Como usar" e "Pendências para o engenheiro". Preencher "Como usar" na hora: base usada (memorial, sondagem, maquete), legenda [F] fato e [S] suposição, e o solo em uma linha.
2. **Disparar os 4 projetistas em paralelo, em segundo plano.** São eles:
   - `projetista-hidrossanitario` (sonnet): água fria e quente, reservação, pressão no chuveiro crítico, esgoto e ventilação, caixas, pluvial;
   - `projetista-eletrico` (sonnet): concessionária, categoria, demanda, alimentador, quadro, DR/DPS, fases, aterramento, infraestrutura;
   - `projetista-estrutural` (opus): pré-dimensionamento da torre da caixa d'água e do telhado que recebe aquecedor e placas, e a leitura da fundação contra a sondagem;
   - `projetista-piscina` (sonnet): empuxo com a piscina vazia, medidas contra o lençol, instalações e sequência de obra.

   Passar a cada um: os caminhos (maquete, página de debug com `window.__E`, memorial, sondagem, relatórios da auditoria), as decisões do dono que valem como premissa (ex.: "ar, placas e aquecedor ficam para depois"), o arquivo de saída e a regra de só leitura na maquete. Cada relatório termina com "Mudanças sugeridas na maquete" (coordenadas e valores) e "Para o engenheiro decidir".
3. **Preencher o documento seção a seção, conforme cada um termina.** Não colar o relatório: escrever a seção com a frase de resultado primeiro, uma ou duas tabelas e as fontes abertas. As contas completas ficam no arquivo do projetista.
4. **Fechar "Pendências para o engenheiro"** com as medições de campo que destravam o resto e uma tabela de decisões por disciplina.
5. **Levar para a maquete.** Se a pessoa quiser ver na maquete (quase sempre quer), disparar um agente integrador (opus) com as quatro seções "Mudanças sugeridas" e as decisões já tomadas. Ver `references/integracao-maquete.md`. Escolher uma opção por decisão aberta, marcar tudo como "proposta do anteprojeto, a confirmar pelo engenheiro" e dizer à pessoa quais opções foram escolhidas.
6. **Testar, olhar as capturas e atualizar a maquete.** Responder com o que entrou, as colisões novas que só o projeto estrutural resolve e o veredito: pronta para guiar a conversa, não pronta para construir sem os projetos assinados.

## Conflitos que aparecem sempre

- **Projetos se contradizem entre si.** Hidro pede subir a caixa 0,60 m e o estrutural calculou a torre na altura atual; hidro e piscina movem o coletor para lugares diferentes. Resolver na integração e registrar a escolha.
- **Corredor lateral apertado.** Água, esgoto, pluvial, elétrica, fibra e gás disputam 1 a 1,5 m. Exigir afastamento ≥ 0,20 m entre redes e, onde não couber, pedir corte transversal ao engenheiro.
- **Pilares novos batem em tubos e eletrodutos** que corriam no topo das paredes. Listar para o projeto estrutural prever passagens.
- **Nível d'água da sondagem.** Perguntar ao dono em que condição a sondagem foi feita (depois de chuva ou na seca). Muda a recomendação da piscina e do esgoto. Ver `references/licoes-anteprojetos.md`.

## Limites

- Norma paga (NBR 5410, 5626, 8160, 10844, 6118, 6120, 6123, 7190, 10339) quase nunca está aberta. Os projetistas usam guias e apostilas abertas e marcam "a confirmar na norma".
- Não dar estrutura, fundação ou piscina como resolvidas. O pré-dimensionamento serve para ordem de grandeza e para a conversa.
- Não fechar nada que dependa de medição de campo não feita (cota da sarjeta, profundidade da rede de esgoto, pressão da rede, lençol na chuva).
