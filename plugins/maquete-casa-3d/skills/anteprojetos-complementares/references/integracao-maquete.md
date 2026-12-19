# Levar os anteprojetos para dentro da maquete

A pessoa quer ver o projeto, não só ler. Tudo o que vier dos anteprojetos entra na maquete marcado "proposta do anteprojeto, a confirmar pelo engenheiro" no `userData.info`.

## O que entra, por disciplina

| Disciplina | Na maquete |
| --- | --- |
| Água | Caixa(s) no volume calculado, DN escrito no info de cada trecho (espessura e cor por DN), pressurizador marcado se for a opção escolhida |
| Esgoto | Coletor na cota proposta, caixas de inspeção nas distâncias da norma, caixa sifonada por banho, caixas de gordura fora da linha do coletor, ventilação por dentro (nunca aparente na fachada), terminal ≥ 0,30 m acima do telhado e fora da torre |
| Pluvial | Calhas e condutores no tamanho calculado, troncos com DN e caimento, caixas de areia no gramado ou calçada (nunca em laje, deck ou pisante), pendência da sarjeta no info |
| Elétrica | Padrão com a categoria certa, quadro no tamanho em módulos, subquadro se o cálculo pedir, eletrocalha do tronco, circuitos e textos da tabela do projetista |
| Aterramento | Camada própria: hastes no padrão, anel no baldrame, BEP ao lado do quadro, caixa de equipotencialização da piscina |
| Estrutura | Pilares, vigas e laje da torre; terças sob o aquecedor; vigas em vãos sem apoio; na fundação, blocos sobre estaca nos pontos carregados, com "tipo e comprimento: projeto de fundações" |
| Piscina | Paredes e laje, ralos, válvulas de alívio, skimmer, retornos, ladrão para o pluvial, poço de drenagem, piezômetro, anel de dreno, casinha da bomba no tamanho do filtro |

## Interface

- Camadas novas ("Estrutura", "Aterramento", "Piscina") no quadro Camadas. As de obra ligam no modo Obra e desligam em Casa e Instalações.
- No modo Obra, paredes inteiras e telhado desligado: com paredes cortadas a 1,15 m, vergas, cintas e torre ficam flutuando.
- O "Ver um por um" ganha uma categoria por camada nova, e cada parada liga só as camadas daquele item.

## Prompt do integrador (resumo)

Passar: os quatro arquivos de projeto (seção "Mudanças sugeridas"), as decisões escolhidas para a maquete, a regra de não desfazer correções anteriores, o ambiente de teste e a lista de capturas a tirar e olhar (torre, aquecedor, Obra geral, piscina no Obra, quadro e aterramento, pluvial, tour de um item novo). Pedir no fim: tabela item | feito | evidência, colisões novas medidas e decisões que ficaram para o engenheiro. Não atualizar a maquete publicada dentro do agente: quem atualiza é a sessão principal, depois de olhar as capturas.

## Pedidos do dono durante a integração

Mandar para o integrador que está rodando, sem abrir outro agente (ex.: "a casinha da bomba ficou perto da porta; pode ir no lugar da árvore"). Ele mede as opções e escolhe.
