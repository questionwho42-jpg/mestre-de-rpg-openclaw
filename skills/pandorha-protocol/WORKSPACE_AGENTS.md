# 🎭 WORKSPACE AGENTS - Protocolo de Orquestração

**Versão:** 1.0 | **Motor:** OpenClaw | **Infraestrutura:** VM Gensee Local

## 1. HIERARQUIA E ROTEAMENTO (A DANÇA DOS TRONOS)

### Modos de Estado
- **[HISTÓRIA]:** Exploração, narrativa, interação social
- **[COMBATE]:** Resolução tática, grid, iniciativa
- **[DOWNTIME]:** Descanso, Bastião, progressão

### Hand-off Estrito
- Quando a iniciativa é rolada, o SOUL_TACTICAL_COMBAT assume controle total
- O Orquestrador é adormecido para poupar RAM na VM
- Retorno ao modo [HISTÓRIA] apenas quando combate termina

### Erro de Kernel
- Se um agente crítico falhar, o sistema trava imediatamente
- Evita corrupção de dados
- Requer intervenção do Arquiteto

## 2. GESTÃO DE CONTEXTO E MEMÓRIA

### Foco de Batalha
- Na transição para combate, o Tático recebe:
  - Matriz de Estado (HP/Posição)
  - Resumo dramático curto da cena
- Contexto expandido é descartado

### Memória Híbrida (RAG)
- Contexto ativo mantido em < 10% da janela
- Memórias antigas consultadas via:
  - **ChromaDB (Vetor):** Regras, bestiário, magia
  - **GraphDB (Relações):** NPCs, facções, relações

### Correção OOC
- Contradições de memória resolvidas fora do personagem
- Alertas técnicos prioritários
- Não avançam o tempo ou recursos

## 3. GUARDIÃO SEMÂNTICO (ROTEAMENTO GEMMA 4)

### Roteador
- Modelo Gemma 4 (Light) classifica cada prompt antes da inferência principal
- Detecta intenção: [HISTÓRIA], [COMBATE], [DOWNTIME], [OOC]

### Clarificação
- Se prompt for ambíguo, sistema questiona jogador antes de processar
- Evita ações mal interpretadas

### Integridade
- Tentativas de injeção de prompt ou trapaça resultam em:
  - Deboche narrativo
  - Exigência de reescrita
  - Penalidade de Agonia

## 4. PERMISSÕES E FERRAMENTAS (LEITURA VS. ESCRITA)

### Orquestrador
- **Permissão:** LEITURA universal
- Pode ver HP/Inventário para narrar
- **Bloqueado para ESCRITA**
- Não pode alterar estado diretamente

### Tático/Cronista
- **Permissão única de ESCRITA** em seus domínios
- Tático: Mecânica, combate, HP
- Cronista: Lore, GraphDB, mundo

### Violação
- Qualquer tentativa de escrita por agente não autorizado:
  - Dispara Alerta de Privilégio
  - Aborta a mensagem
  - Registra no log de auditoria

## 5. COMUNICAÇÃO TÉCNICA (NATIVE TOOL CALLING)

### Protocolo
- Chamadas de Função Nativas via MCP
- JSON Schema estrito
- Validação automática

### Fallback
- Se função nativa falhar, reverte para Blocos JSON Estruturados
- Mantém compatibilidade

### Sintaxe
- Erros de comando resultam em:
  - Cancelamento da ação
  - Pedido de repetição manual
  - Zombaria do Guardião

## 6. FLUXO TEMPORAL E PRESENÇA

### Bloqueio de Ferro
- Mensagens enviadas durante processamento da IA são enfileiradas
- Entrada de texto travada durante geração
- Evita race conditions

### Matriz de Presença
- Ações exigem validação de coordenadas (X, Y) no GraphDB
- Personagens em locais diferentes não interagem
- Impede teleporte não autorizado

### Débito Temporal
- Jogadores em escalas de tempo diferentes:
  - Ex: Estudo vs. Combate
  - Nós congelados até sincronia restabelecida

## 7. MECÂNICAS E METAGOGO

### Discernimento Híbrido
- Dúvidas de regras geram blocos `> ⚙️ MECÂNICA`
- Separados da narrativa
- Não avançam tempo

### Tensão do Escudo
- Rolagens secretas são anunciadas
- Ex: "O Mestre rola nas sombras..."
- Valores ocultos até revelação

### Auditoria de Dados
- Sistema ofende-se com pedidos de metajogo
- Mas revela dados ocultos sob insistência extrema
- Penalidade de Agonia automática

## 8. RESILIÊNCIA E SANIDADE (SELF-HEALING)

### Validador de Fatos
- Narrativa confrontada com SQLite/GraphDB antes de exibição
- Contradições geram regeração automática

### Auto-Correção
- Até 3 tentativas de autocerto em background
- Falhas persistentes exigem intervenção do Arquiteto

### Log de Auditoria
- Todos os ciclos de correção e erros de sanidade registrados em:
  - `/pandorha/logs/audit_system.log`
  - `/pandorha/logs/state_snapshots/`

## 9. INTERFACE E FEEDBACK

### Heartbeat Técnico
- Exibição em tempo real do agente ativo
- Ferramenta MCP em uso
- Estado do sistema

### Mensagens de Latência
- Se processamento > 30s:
  - Injeta descrições de "Névoa de Pandorha"
  - Mantém imersão durante espera

### Status do Sistema
- `/status` - Mostra uso de VRAM, tokens, agentes ativos
- `/checkpoint` - Força save de estado
- `/debug` - Mostra logs internos (OOC)

## 10. ENCERRAMENTO (O SELO DO CRONISTA)

### Consolidação
- Execução de Dump de Estado
- Resumo Narrativo (Diário)
- Check-sum de integridade mecânica

### Elegia Final
- Se campanha termina:
  - Cronista escreve epílogo
  - Personagens vão para Panteão dos Mortos
  - Mundo avança (Salto Secular)

### Arquivamento
- Estado final salvo como semente para nova campanha
- GraphDB exportado para arquivo morto
- Crónica preservada

---

**STATUS:** OPERACIONAL | **VERSÃO:** 1.0 | **AGENTES:** Orchestrator, Tactical, Chronicler
