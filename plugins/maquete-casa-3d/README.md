# Maquete 3D de casa

Metodologia para transformar a planta de uma casa numa maquete 3D interativa, publicada como artifact, e usá-la para:

- escolher acabamentos e móveis;
- planejar instalações com caminho mínimo;
- estudar o sol no terreno;
- decidir o que entra na obra agora e o que fica para depois;
- orientar quem vai construir (modo Obra).

Nasceu de um projeto real de casa térrea com edícula, piscina e solo mole (2026). As regras deste plugin vêm das correções feitas pelo dono da casa e pelos auditores ao longo dele. O arquivo da maquete original não vem junto, porque tem dados pessoais (localização e sondagem).

## Skills
- **maquete-casa**: da planta à maquete publicada. Cobre coordenadas, paredes como dados, auditoria contra a planta, catálogo de acabamentos, móveis, menus, celular, passeio, testes e publicação.
- **instalacoes-caminho-minimo**: elétrica, rede, câmeras, água, esgoto e gás com o algoritmo de rotas (grafo das paredes, grade de Hanan, árvore de caminhos mínimos, agrupamento de caixas), circuitos e regras práticas de obra, além da leitura da sondagem.
- **estudo-solar-terreno**: caminho do sol no ano, energia por água do telhado com a sombra da própria casa (pvlib + raycast) e o mapa de sol na maquete.
- **auditoria-obra**: dispara os 4 auditores em paralelo, consolida o que bloqueia a obra, corrige na maquete o que for erro e separa as pendências por profissional.
- **anteprojetos-complementares**: hidrossanitário e pluvial, elétrico com quadro e aterramento, estrutura da torre e do telhado do aquecedor e piscina contra o lençol, calculados por norma num documento para o engenheiro assinar, e levados para dentro da maquete como camadas.
- **obra-agora-depois**: esperas que valem a pena na obra, decisões de custo (PoE × Wi-Fi, chuveiro × boiler), camada de itens futuros e modo Obra.

## Agentes
- **auditor-planta**: fidelidade ao projeto da arquiteta.
- **auditor-eletrica**: circuitos, proteções, tomadas, caminhos e rede.
- **auditor-hidraulica-solo**: água, esgoto (ventilação, desconectores), pluviais, gás, piscina e sondagem.
- **auditor-construtibilidade**: conflitos físicos, blocos cheios, telhado, acessos e o modo Obra.
- **projetista-hidrossanitario**: reservação, pressões, diâmetros, esgoto, ventilação e pluvial.
- **projetista-eletrico**: concessionária, demanda, alimentador, quadro, DR/DPS, fases e aterramento.
- **projetista-estrutural** (opus): pré-dimensionamento da torre e do telhado do aquecedor e leitura da fundação.
- **projetista-piscina**: empuxo com a piscina vazia, medidas contra o lençol e instalações.

## O que precisa no ambiente
- Node com `three@0.160.0` e Python com `playwright`, `pillow`, `pvlib`, `pandas` e `numpy` para os scripts de teste e de sol. Também Chrome ou Chromium headless com swiftshader.
- A ferramenta de artifacts para publicar.

## Limites
A maquete ajuda a conversar com a arquiteta, o engenheiro, o eletricista e o pedreiro. Ela não substitui os projetos assinados (estrutural, elétrico, hidráulico) nem a análise da sondagem por um engenheiro.
