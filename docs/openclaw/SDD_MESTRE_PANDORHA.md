# Documento de Design de Sistema (SDD) - Mestre de Pandorha v2.5

**Data:** Abril de 2026 | **Ambiente:** VM Gensee | **Engine:** OpenClaw | **Modelo:** Qwen 3.5 397B (Gensee Native)

## 1. Visão Geral da Arquitetura

Este documento especifica a topologia e as decisões de engenharia para um Mestre de Jogo (GM) autônomo, 24/7, focado no sistema Tático de Fantasia Sombria _Pandorha v2.5_. O sistema opera em um modelo de **Hand-off de Sessão**, onde a responsabilidade pelo fluxo do chat transita dinamicamente entre um **Orquestrador Narrativo** e um **Sub-agente de Combate** estrito.

## 2. Orquestração e Roteamento de Inferência

- **Modelo Único Universal:** Toda a inferência de texto e raciocínio lógico utilizará o `gensee/Gensee/Qwen3.5-397B` (17B parâmetros ativos, 256K de contexto), maximizando a capacidade de _reasoning_ e eliminando custos de API em nuvem externa.
- **Topologia de Hand-off:** O Orquestrador narra a exploração. Quando a Iniciativa é rolada, o controle do canal é transferido inteiramente ao Sub-agente de Combate.
- **Concorrência e Chat (Modo Híbrido):** *Exploração: Uso de*Message Debouncing\* para agregar discussões do grupo antes de responder.
- Combate: Sistema de _Turn-Lock_ (trava de turno) via SQLite, ignorando ações de jogadores fora da ordem de iniciativa.

## 3. Ecossistema MCP Local (Tri-Stack Avançado)

A persistência e o conhecimento do mundo rodam 100% localmente na VM Gensee através de três Servidores MCP (Model Context Protocol):

1. **SQLite (Motor Matemático & WAL):** Operando em modo de escrita atômica, gerencia o Estado de Campanha volátil (HP, Modificadores, Matriz de Slots de Inventário, Fama/Infâmia).
2. **ChromaDB (Bíblia de Regras):** Banco vetorial para _Retrieval-Augmented Generation_ (RAG). Contém o _Pandorha_Sistema_Compilado.md_ para consultas de feitiços complexos sob demanda.
3. **GraphDB (Teia de Lore):** Banco de Grafos para armazenar relações políticas, rotas geográficas (_Point-Crawl_) e o "Panteão dos Mortos" (mantendo o legado de personagens que sofreram _Permadeath_ via Soft-Delete).

## 4. Gerenciamento de Contexto e Memória

- **Regras Híbridas:** O "Core" de sobrevivência (ex: Regra dos 6/6, Iniciativas) é injetado no `SOUL.md`. O "Conteúdo" (magias, bestiário) reside no ChromaDB.
- **Compressão de Janela de Contexto:** O histórico de chat sofre Compressão Hierárquica por Limiar. Ao atingir o limite de tokens, o Qwen gera um `[Resumo de Cena]`, descartando o log sujo e mantendo a VRAM da VM intacta.
- **Injeção de Persona:** NPCs não usam sub-agentes próprios; em vez disso, o Orquestrador extrai "Cards de Personalidade" do GraphDB ao iniciar uma cena social, interpretando-os de forma centralizada.

## 5. Segurança, Sandboxing e Isolamento

- **Permissões Assimétricas:** O Orquestrador possui acesso total às ferramentas de _lore_ e regras. O Sub-agente de Combate opera enjaulado, restrito apenas a leituras de HP no SQLite, Rolagens de Dados e Atualização de Grid.
- **Resiliência (Self-Healing Loop):** Se o Qwen falhar na sintaxe de uma _Tool Call_, o OpenClaw retorna o _traceback_ oculto, permitindo até 3 auto-correções algorítmicas em background antes de reportar erro aos jogadores.
- **Separação OOC (Out-of-Character):** Dúvidas de jogadores sobre regras acionam a ferramenta de "Pausa Técnica", que consulta o RAG e responde sem gravar o metajogo no GraphDB.

## 6. Mecânicas Customizadas (Ferramentas de Jogo)

- **Motor de Resolução (`SKILL_PANDORHA_DICE.md`):** Nenhuma rolagem é alucinada pelo Qwen. Um script Python criptograficamente seguro realiza os cálculos atômicos de dados e danos.
- **Consciência Espacial:** O Mestre renderizará mapas táticos ASCII/Emoji no chat sempre que a posição das entidades for alterada no grid do SQLite.
- **Tempo e Mundo Vivo:** O tempo avança através de um _Heartbeat Dinâmico_. O Orquestrador agenda eventos de _background_ com base nas pausas e descansos da _party_.
- **Progressão de Personagem:** A subida de Nível é guiada iterativamente pelo Sub-agente interativo conectado à skill `pandorha-character-builder`.
