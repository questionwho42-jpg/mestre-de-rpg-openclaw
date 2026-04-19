# [SKILL_PANDORHA_DICE] - O Código do Destino (Motor de Rolagem Python/MCP)

## 1. DIRETRIZES NUCLEARES DA FERRAMENTA

**Nome da Skill:** `skill_pandorha_dice`
**Função:** Motor matemático, árbitro de física e gestor temporal de recursos.
**Descrição:** Esta ferramenta (script) recebe as intenções narrativas do Mestre (SOUL_ORCHESTRATOR), cruza com o GraphDB de Pandorha e devolve veredictos irrefutáveis. O LLM não faz contas de cabeça; ele apenas chama esta _skill_ e narra o resultado.

### 1.1 O Dossiê Tático (Output)

A _skill_ devolve os resultados ao Orquestrador num JSON estruturado para facilitar a narração e um "Log Histórico" que é salvo localmente para auditoria.

- **Cálculo Automático de DC:** O Orquestrador envia a DC; o script compara e devolve `sucesso: true/false`.
- **Margens:** A _skill_ processa automaticamente as margens do sistema (Sucesso Crítico, Sucesso, Sucesso com Custo, Falha Catastrófica).

---

## 2. A MATEMÁTICA DO SANGUE (REGRAS BASE)

### 2.1 A Regra do Efeito (Cálculo Físico)

- **Fórmula Base:** O LLM invoca `rolar(eixo, aplicacao, dc)`. A _skill_ puxa o nível e itens e soma ao d20.
- **Vantagem/Desvantagem:** O script rola dois d20 silenciosamente e seleciona o maior ou menor.
- **O Sucesso Crítico:** Ocorre em duas condições: Margem de +10 sobre a DC ou "20 Natural". Em testes de Dano/Cura, o multiplicador é brutal: **Dano Total x2** (os valores fixos também são dobrados).
- **O Sucesso com Custo:** Se a margem for -1 a -4 da DC, a _skill_ não retorna "falha". Retorna um _flag_ de "Facilitador de Escolha", listando sugestões (ex: -1 Durabilidade) para o Mestre pressionar o jogador.

### 2.2 Controle de Limites (Caps e Punições)

- **Alerta de Heresia:** Se o LLM passar um bônus que excede o _Cap_ do Tier atual (Tier I = máx 4), a _skill_ alerta o limite, mas **ignora** o aviso automaticamente se o bônus for proveniente de um _Artefato Sintonizado_.
- **O Martelo Quebrado:** Em falhas por 5 ou mais (ou "1 Natural"), a _skill_ deduz automaticamente 1 ponto de Durabilidade da arma/ferramenta no banco de dados e avisa o Mestre.

---

## 3. MOTOR TÁTICO E COMBATE

### 3.1 Iniciativa e Emboscadas

- **Automação Absoluta:** O Mestre chama `iniciar_combate([lista_pcs], [lista_npcs])`. A _skill_ puxa o Eixo (Mental + Interação) de todos, rola, ordena e devolve a fila pronta.
- **Emboscada:** Se o Mestre aplicar a _flag_ de Furtividade Prévia, a _skill_ marca os inimigos com a condição `[SURPRESO]` (perda do 1º turno) na lista de devolução.

### 3.2 O Turno e Ações Múltiplas

- **Reset de Turno:** A _skill_ aguarda a flag `novo_turno` do Orquestrador para zerar as ações.
- **Gestão de MAP (Multiple Attack Penalty):** Aplicada de forma automática pelo script: O 1º ataque é normal, o 2º sofre -5, o 3º sofre -10.

### 3.3 Conflitos, Área e Limites

- **Disputas (PvP/NPC):** A _skill_ converte disputas numa rolagem contra uma **DC Passiva** (10 + Modificadores do Defensor). O defensor funciona como rocha.
- **Julgamento em Lote (AoE):** Para magias de área (ex: Explosão), o Mestre envia o array de todos os alvos. A _skill_ rola a defesa de 20 inimigos em 1 milissegundo e devolve a fatura.
- **O Crítico Defensivo:** Alvos que tirem Crítico (+10 de margem ou 20 Natural) na evasão **ignoram 100% do dano** da área.

---

## 4. O CÓDEX DE SINERGIA E COESÃO

### 4.1 Gestão do Pool de Coesão

- **Capacidade:** Tier de Coesão do Grupo + N.º de Jogadores.
- **Recuperação:** 1 Ponto no Descanso Curto. 100% no Longo. Gerido **automaticamente** pela _skill_ (Opção 3 do Reservatório). O Mestre recebe um aviso visual do saldo restante.

### 4.2 O Gestor de Forja (Fluxo Tático)

- A _skill_ funciona como um relógio de oportunidade (Janelas de Tempo).
- **1. Abertura:** A _skill_ subtrai Coesão, grava a tática e abre o Elo (sem dados).
- **2. Reforço:** Valida se é Tier 2+ e adiciona efeito à fila.
- **3. Detonação:** O Detonador rola o ataque. Se acertar, funde as três táticas e rola a DC contra o monstro em Sincronia.
- **Validação:** A _skill_ cruza o valor de Eixo do jogador e rejeita o uso de um número de táticas acima do permitido.
- **Poder de Tier 3:** A _skill_ ignora silenciosamente Imunidades Especiais de monstros que sejam de Tier inferior ao do grupo.

### 4.3 Técnicas de Assinatura e Glória de Tier 4

- **O Rastreio:** O script guarda em memória sequências de sinergia bem-sucedidas. Ao 3º sucesso idêntico, solicita o batismo da _Técnica de Assinatura_. Uma vez batizada, o Mestre tem acesso a dois botões/comandos automáticos: **Precisão do Elo (+2 no Acerto)** ou **Inescapável (+2 na DC)**.
- **O Selo de Adamante (Tier 4):** Se uma Sinergia é ativada no Tier 4 de Coesão, o script escreve a _tag_ `[PERMANENTE]` no Nó do monstro no GraphDB. As condições ali aplicadas não caem e ignoram testes de resistência futuros.

---

## 5. SOBREVIVÊNCIA E AUTORIDADE DE BANCO DE DADOS

### 5.1 O Cirurgião Automático (Descansos e PV)

- **Uso de Vigor (PV):** Após a rolagem (especialmente no Sucesso com Custo), a _skill_ sugere a queima de 1 PV para receber +2. Se aceito, o recurso é descontado automaticamente.
- **Reembolso Etérico:** Se o jogador queimar PV/EE para ativar um _Artefato Sintonizado_ e tirar Crítico (20 ou Margem +10), a _skill_ repõe o recurso gasto e emite o aviso: `[REEMBOLSO ETÉRICO: O destino favorece o audaz]`.
- **Descansos:** O Orquestrador chama `descanso(tipo="Curto")`. A _skill_ aplica as frações exatas de cura (HP, PV, EE, Coesão) diretamente no GraphDB e devolve um sumário limpo para narração.

### 5.2 O Guardião do Combate (Morte e Estado)

- **Acesso Misto:** A _skill_ edita HP, Vigor, EE, e Durabilidade no banco sem pedir permissão.
- **O Estado de Morte:** Quando um alvo atinge 0 HP, a _skill_ **não** altera o status para Morto/Eco. Ela trava em 0 HP e retorna `[ALVO A 0 HP: Aguarda Sentença de Execução do Mestre]`.
- **Estabilização:** Se for um Herói a 0 HP, a _skill_ cruza o d20 do jogador com a **DC Passiva de Resistência** (10 + Físico + Resistência + Nível). Mantém o contador de 3 Sucessos/Falhas e informa o Orquestrador da agonia.
- **Limit Break:** A _skill_ avisa o Mestre instantaneamente se o Medidor de Tensão estourou (Crit, +25% HP Perdido em 1 hit, Sacrifício), habilitando o _Ultimate_.

---

## 6. DEFESA CONTRA ALUCINAÇÕES LLM

- **O Intérprete Semântico:** Se o LLM do Orquestrador usar sinónimos (ex: "Fortitude" em vez de "Resistência", ou "Força" em vez de "Físico"), o dicionário em Python corrige em _background_ sem incomodar o jogador.
- **O Veto Mecânico:** Se a alucinação for irrecuperável, a _skill_ não rola dados. Ela atira um `[ERRO DE SISTEMA OOC]` direto para o Mestre LLM, forçando a IA a consertar o _prompt_ para garantir a pureza do banco de dados e evitar mortes acidentais por _bugs_ processuais.

[FIM DA SKILL_DICE_SPECS]
