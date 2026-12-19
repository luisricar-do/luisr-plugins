# Lições do primeiro projeto (casa térrea com edícula e piscina, solo mole, 2026)

As correções abaixo vieram do dono da casa. Cada uma vale como regra para o próximo projeto.

## Modelo
- Janelas de banheiro ficam altas (peitoril ~1,70 m). Conferir no corte, não supor.
- O padrão de luz e o hidrômetro vão onde a pessoa marcar no muro. Perguntar com um print.
- Cômodos mudam de uso no meio do caminho (quarto virou estúdio, escritório virou home office). Manter os nomes em dados (VIEWS, rótulos, cômodo dos pontos) para trocar num lugar só.
- A parede da gourmet era o muro de divisa: não se fura muro. Nesse caso, fazer uma contraparede para passar água e luz.
- A pessoa pediu a cor do sofá ("marrom mais escuro") e quer achar isso no catálogo. Adicionar a opção e deixá-la como padrão.
- Objetos de afeto (boleira com bolo, garrafa lilás na mesa) importam para a pessoa se reconhecer na casa. Fazer com capricho e conferir de perto.

## Instalações
- Não descer cada ponto direto do teto. Tomadas próximas compartilham caminho, e dois eletrodutos paralelos lado a lado viram um só.
- Fio nenhum fora da parede. Toda descida é em parede, e luz da garagem ou gourmet vai pela estrutura do telhado, nunca subindo do chão no espaço livre.
- Dados e energia não dividem tubo. Correm paralelos, 7 cm ao lado.
- Rede simples ("a casa não é tão grande"): roteador principal na sala, onde chega a fibra, e um Cat6 até um segundo roteador mesh. O resto é Wi-Fi.
- Esgoto com caída para a rua: o coletor começa raso nos fundos e desce até a frente. Conferir o sentido do caimento sempre.
- Cada cabo de câmera precisa encostar em parede, muro ou estrutura, nunca atravessando o ar.

## Decisões de custo
- Wallbox, boiler e ar no estúdio saíram: caros ou desnecessários agora.
- Torneira da garagem unida à do deck e sensores sem fio no lugar de fiação longa (depois as luzes inteligentes também foram cortadas).
- "Itens futuros" ficam visíveis e translúcidos com etiqueta, e na obra entra só a espera (ver `obra-agora-depois`).

## Interface
- Ver `interface.md`. Em resumo: menus enxutos, painel com botão de esconder dentro dele, gaveta no celular e passeio com teclado e mouse sem joystick no desktop.

## Processo
- Uma pergunta só quando a decisão é da pessoa: estética, onde fica algo, o que comprar. O resto, decidir e dizer o que decidiu.
- Cada rodada termina publicada, com 2 a 4 linhas do que mudou e números quando houver (metros de eletroduto, custo).
- Quando a pessoa responde um formulário com outra coisa, seguir o que ela escreveu.

## Para quem vai construir (modo Obra)
- A maquete também serve à obra. Ter um modo "Obra" que mostra:
  - blocos cheios (graute) nas paredes onde se pendura peso: TV, aéreos, gabinetes suspensos, prateleiras, suportes de instrumento e de ar;
  - a fundação indicativa (baldrame sob as paredes), deixando claro que o tipo e as estacas são do projeto estrutural;
  - os furos da sondagem com as camadas e o plano do nível d'água;
  - todas as instalações.
- Calcular as faixas de blocos cheios a partir da caixa (bounding box) dos móveis de parede, encaixar cada uma na parede mais próxima e mostrar a largura e a altura a partir do piso.
- Itens futuros (placas, aquecedor, ar) aparecem opacos na vista da casa com telhado, senão "parece que não tem". Nas instalações ficam translúcidos e com etiqueta.

## Sondagem do solo
- Quando houver sondagem SPT, ler o nível d'água (NA final) e a resistência das camadas. NA raso (~1 m) muda o esgoto (mais raso, caimento mínimo), as valas, a casa de máquinas da piscina (no nível do chão, sem poço) e pede alerta sobre fundação e piscina para o engenheiro.
- Localizar os furos no lote pela planta de locação do relatório (distâncias às divisas), não pelas coordenadas UTM, que o próprio relatório pede para conferir.

## Da auditoria (dez/2026)
- Telhado de anexo (garagem e gourmet) tem de encostar na casa. Se a frente da casa é recuada, o telhado continua até a parede recuada, passando por baixo do beiral, com rufo. A pessoa viu o vão pela lateral.
- Aparelho de ar sem espaço acima da porta (telhado baixo): o aparelho vai acima da janela e a condensadora embaixo da janela, num suporte de piso.
- A bomba da piscina não cabe sob o deck maciço. Vai num abrigo acima do chão, a mais de 2 m da borda.
- Sempre modelar águas pluviais (calhas, condutores, caixas de areia, rede rasa separada) e ventilação do esgoto (DN50 até 30 cm acima do telhado). Os auditores acharam a falta das duas.
- Faixas de blocos cheios cortadas nas aberturas. Faixa também para o oratório e as condensadoras.
- Viga baldrame indicativa abaixo do piso, nunca acima do terreno.
- Use auditores em paralelo (skill `auditoria-obra`) antes de chamar a maquete de pronta para a obra.

## Da segunda rodada e dos anteprojetos (dez/2026)
- Correção também quebra coisa. Depois de corrigir, rodar uma verificação item a item e uma varredura nova antes de chamar de pronta (ver `auditoria-obra`).
- A pessoa quer ver os projetos na maquete, não só ler. Os anteprojetos (ver `anteprojetos-complementares`) entram como camadas, marcados como proposta a confirmar.
- Casinha da bomba: não perto da porta de entrada. Cabe na frente do deck, no lugar de uma árvore que a pessoa não ia plantar. Debaixo de deck baixo não dá (teria de enterrar perto do lençol). Tomada e comando fora do volume 2 da piscina.
- A pessoa pode descartar uma opção ("não colocar"): não colocar em lugar nenhum e não reabrir.
- Pergunte em que condição foi feita a sondagem. Medida depois de muita chuva, o nível d'água já é o alto, e a piscina não precisa subir.
- Repositório público: a maquete da casa não vai junto como exemplo (localização e sondagem são dados pessoais).
