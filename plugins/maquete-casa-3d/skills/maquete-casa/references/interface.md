# Interface que funcionou

## Barra de cima (sem rolagem)
- **Exibir ▾**: abre uma lista com caixas de marcar: Telhado, Paredes baixas, Nomes dos cômodos, Medidas, Carros e "Arrastar move (não gira)". O menu fica aberto enquanto a pessoa marca.
- **Modo: Casa | Instalações | Sol | Obra**: segmentado, um de cada vez. Instalações abre a aba Instalações do painel. Sol mostra o mapa de sol no telhado e os arcos do ano. Casa desliga os dois.
- **Obra** (quarto modo): para quem constrói, mostra blocos cheios (graute) em laranja listrado, fundação indicativa, furos da sondagem e nível d'água, junto com as instalações. Tocar numa faixa mostra a largura e a altura a partir do piso.
- **Luz ▾**: Manhã, Meio-dia, Fim de tarde e "Noite, luzes acesas". O botão mostra a luz atual.
- No celular os rótulos de Exibir e Luz viram só ícone.

## Barra de baixo (sem rolagem)
- Andar pela casa (botão verde), Casa toda, Planta, Fachada e **Cômodos ▾**.
- Cômodos abre uma grade com todos os ambientes. Os repetidos têm subtítulo, por exemplo "Banheiro 1 · Suíte" e "Escritório 1 · Edícula, do meio".
- Quando há um cômodo ativo, o botão mostra o nome dele ("Sala ▾").

## Painel
- Cabeçalho: título, área e um ícone » para esconder (no próprio painel, nunca flutuante). Ações: Desfazer, Tirar foto, Mover móveis e Salvos.
- Abas que cabem sem cortar: Sugestões, Pisos, Paredes, Móveis e Instalações.
- Instalações: as caixas das camadas ficam dentro da aba, nunca por cima da maquete. Embaixo vêm o resumo por cômodo e a lista de circuitos.
- Tocar numa superfície da maquete abre a aba e a seção dela, com um destaque rápido.

## Celular
- A maquete ocupa a tela toda e o painel vira gaveta: fechada (uns 146 px), meia tela e quase cheia. A alça aceita toque e arrasto.
- A gaveta sobe sozinha ao tocar num acabamento. Ao ligar Instalações ela fica baixa, para não tapar a maquete.
- A barra de baixo fica logo acima da gaveta. No passeio, a gaveta some.

## Passeio e câmera
- Desktop: WASD, setas e QE, com Shift para correr. O zoom e a velocidade seguem o ponteiro do mouse (`zoomToCursor` e distância medida por raycast sob o ponteiro).
- Mostrar uma dica das teclas por 5 s ao abrir, só no desktop.
- Nada de joystick no desktop.

## Cartões e etiquetas
- O toque num ponto abre um cartão com título, descrição e o comprimento do caminho, com × para fechar.
- Itens futuros (ar, placas, aquecedor) ficam translúcidos e com a etiqueta FUTURO, numa camada própria que pode ser desligada.

## Erros de interface que a pessoa apontou
- Botão de esconder painel flutuando: ele fica dentro do painel.
- Doze botões numa linha cortando a tela: vira menus suspensos.
- Banheiro 1, 2 e 3 como botões soltos: vira menu de escolha.
- Legenda das camadas cobrindo um terço da maquete no celular: vai para dentro do painel.

## Instalações: camadas e "ver um por um"
- **Camadas na maquete, não no painel.** Ao entrar em Instalações ou Obra, aparece um quadro "Camadas" no canto inferior esquerdo, com um botão de ligar e desligar por sistema e os botões Todas e Nenhuma. Ele pode ser recolhido e no celular começa recolhido. A pessoa achou ruim ter de ir ao painel para esconder coisas.
- **Ver um por um.** Mostrar sem precisar procurar:
  - uma barra fixa no alto, à direita, sempre que Instalações estiver ligado, com o tipo (seletor com a quantidade), "Começar ›" e depois ‹ › e o contador "3/49";
  - atalhos em botões na aba Instalações do painel ("Tomadas de uso geral · 49", "Luzes · 25"…), que já começam a lista;
  - a câmera vai até cada ponto (afastada 2,2 m da face da parede, ou por baixo para luz de teto), com um marcador amarelo e o caminho até o quadro destacado;
  - a barra mostra o nome, o cômodo, a altura do piso, o circuito e os metros;
  - a ordem segue os cômodos; as teclas `,` `.` e PageUp/PageDown navegam e Esc sai.
- **Trechos enterrados mais claros** que os embutidos. Muro nunca é cortado no modo de paredes baixas.
- **Itens futuros:** opacos na vista da casa com telhado (placas, aquecedor, ar), translúcidos com etiqueta FUTURO nas instalações. Os que ficam no telhado só aparecem se o telhado estiver ligado.

## Da segunda rodada (dez/2026)
- **Câmera do "Ver um por um" dentro do cômodo.** Para pontos de parede, ligar as paredes inteiras, lançar um raio a partir do ponto ao longo da normal (a 1,55 m do piso) e pôr a câmera a `min(2,2, distância até a parede oposta − 0,25)`, com FOV entre 55° e 80° em cômodos pequenos. O deslocamento lateral escolhe o lado livre ou fica em zero. Fora da casa, limitar a câmera ao lote; se ficar colada no muro, subir e olhar de cima. Antes, 15 paradas ficavam fora do lote (o lavabo mostrava só terra) e 21 pontos altos apareciam soltos no ar.
- **Modo Obra mostra só o que é da obra.** Ao entrar, desligar as camadas de elétrica, rede, ar, hidráulica, gás e futuros e ligar blocos cheios, fundação, pluvial, estrutura, aterramento e piscina. Paredes inteiras com o telhado desligado, para vergas, cintas e torre não flutuarem.
- **Aviso (toast) acima do cartão do tour** (z-index maior), senão o texto fica escondido.
- **Interruptor com ida e volta em tons diferentes.** No caminho do interruptor, desenhar duas linhas paralelas deslocadas ±3,5 cm: azul claro para a fase que desce até o interruptor (ida) e azul escuro para o retorno. O retorno continua, também escuro, do ponto onde encontra o caminho da luz até cada lâmpada. O resto (alimentação do circuito até o quadro) fica amarelo. O cartão explica as cores.
- **Nomes de cômodo do jeito da planta**, com o apelido entre parênteses: "Dormitório 2 (Estúdio de música)". O pedreiro trabalha com o nome da planta.
- **Caixa enterrada mostra a profundidade**, não "a X m do piso".
