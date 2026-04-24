# Especificação de Mecânicas Determinísticas - Pandorha v2.5

**Data:** Abril de 2026 | **Motor Matemático:** Python (`SKILL_PANDORHA_DICE.md`) | **Persistência:** SQLite & Neo4j

## 1. O Motor de Rolagem e Resolução (Regra dos 6/6)

- **Validação Atômica:** O cálculo de "Eixo + Aplicação + Nível + Item + d20" é feito 100% no script Python. A IA atua apenas como narradora da intenção.
- **Payload Estruturado:** O LLM comunica-se com a tool de dados exclusivamente via Schema JSON Estrito (Eixo, Aplicação, DC, Vantagem). O Python devolve o laudo final inquestionável.
- **O Maior Prevalece:** Auditoria de buffs feita diretamente via query SQL (função `MAX()`) sobre os itens/status ativos, impedindo acúmulo ilegal de bônus.

## 2. Economia de Turnos e Teto de Ações

- **Controle Transacional:** Cada jogador possui 3 Ações (+1 Condicional) rastreadas por turno na base de dados. O Python bloqueia qualquer tentativa de exceder o limite.
- **Iniciativa:** Rolagem manual garantida. Contudo, o sistema possui _Auto-Roll por Timeout_ acionado pelo _Heartbeat_ do OpenClaw para evitar que o jogo 24/7 congele por ausência de jogadores.

## 3. O Fluxo de Dano e Agonia

- **Resolução Atômica Única:** Em um único comando, o Python calcula Acerto, Dano da Arma, mitiga pela CA/Resistência e deduz o HP no SQLite, entregando o resultado final ao LLM para otimizar o chat.
- **Margens Críticas:** "20 Natural" ou "Acerto +10 acima do DC" dobra o dano matematicamente direto no script Python.
- **Sucesso com Custo:** Falhas por até 4 pontos disparam uma interrupção. O Mestre-IA (LLM) usa liberdade narrativa total (contexto da cena) para oferecer uma barganha letal ao jogador.
- **Janela de Agonia:** A zero HP, o herói entra em Agonia. O motor de Ticks do Python gerencia Testes de Morte (3 Sucessos/Falhas) baseados em _d20 + Físico + Resistência + Nível_.

## 4. O Tabuleiro, Geometria e Furtividade

- **Cálculo de Área de Efeito (AoE):** Feito de forma atômica e geométrica pelo Python cruzando o raio da magia com as coordenadas (X,Y) do SQLite. Fogo amigo é implacável.
- **Cobertura:** Híbrida. Baseada num sistema de Tags (Economia de Ação), onde o jogador gasta ações para buscar proteção, que é validada pelo bom senso espacial da IA.
- **Furtividade (Relógio de Tensão):** Regulada pelo "Sistema de Vigilância (Heat)". Ações furtivas falhas não disparam combate instantâneo, mas preenchem fatias de um Relógio de Alerta (tamanho de 8 a 2 fatias dependendo do Heat) até o Lockdown.

## 5. Sobrevivência, Tempo e Peso

- **Condições e DoT:** Gerenciados pelo Motor de Ticks (Python). Sangramentos e venenos são cobrados no início do turno de forma automática antes da ação do jogador.
- **Acampamento (O Contador de Perigo):** Atividades noturnas gastam cargas e avançam o "Relógio de Perigo". O Python roda d20 secreto a cada hora; se menor que a Tensão, aborta o descanso e rola evento aleatório.
- **Slots de Carga:** O Inventário segue a fórmula atômica `[Físico + Resistência] + 6`. Ultrapassar o limite aplica automaticamente `[Condição: Lento]` ou `[Imobilizado]` via SQLite.
- **Energia Etérica:** Auditoria bloqueante. Sem EE, a magia falha. Não há conjuração de sangue nesta iteração.
- **Criação e Economia:** Sistema de "Receitas Estritas" via Python e consumo exato de cargas de Kit e Ouro. Requer Talentos (ex: Ciência Alquímica) para iniciar os testes (DC escalonável).

## 6. O Legado: Fama, Facções e Morte

- **Sistema de Dívida de Sangue:** O GraphDB (Neo4j) rastreia Pactos de Patrocínio e a Dívida de Sangue (Limite: Fama x3). Usar a Relíquia concede "Pontos de Intriga" (Ação Livre).
- **Renascimento Síncrono:** Personagens mortos que não forem ressuscitados viram "Lendas" no GraphDB. O novo personagem do jogador entra com Nível e Ouro iguais à média do grupo sobrevivente, mantendo o equilíbrio mecânico de Pandorha.
