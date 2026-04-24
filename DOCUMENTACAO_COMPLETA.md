# 🎲 SISTEMA PANDORHA - DOCUMENTAÇÃO COMPLETA

**Versão:** 2.5-PANDORHA | **Status:** ✅ OPERACIONAL | **Data:** 2026-04-19

---

## 📦 INSTALAÇÃO RÁPIDA

```bash
# Opção 1: Instalação completa (recomendado)
chmod +x install_pandorha_complete.sh
sudo ./install_pandorha_complete.sh

# Opção 2: Instalação passo a passo
chmod +x scripts/install_neo4j.sh
sudo ./scripts/install_neo4j.sh

chmod +x scripts/install_chromadb.sh
./scripts/install_chromadb.sh

python3 setup_pandorha.py
```

---

## 🏗️ ARQUITETURA DO SISTEMA

```
┌─────────────────────────────────────────────────────────────┐
│                    OPENCLAW GATEWAY                         │
│                  (Qwen 3.5 397B / Gemma 4)                  │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│ ORCHESTRATOR  │    │  TACTICAL     │    │  CHRONICLER   │
│   (Narrativa) │    │   COMBAT      │    │    (Lore)     │
└───────┬───────┘    └───────┬───────┘    └───────┬───────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │   SKILL_PANDORHA    │
                  │      DICE           │
                  │   (Motor Python)    │
                  └──────────┬──────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
       ┌──────────┐  ┌──────────┐  ┌──────────┐
       │  SQLite  │  │ ChromaDB │  │ GraphDB  │
       │  (Data)  │  │  (RAG)   │  │  (World) │
       └──────────┘  └──────────┘  └──────────┘
```

---

## 🛠️ COMPONENTES INSTALADOS

### 1. Database SQLite
- **Local:** `/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db`
- **Tabelas:** personagens, rolagens, encontros
- **Modo:** WAL (Write-Ahead Logging)

### 2. ChromaDB (Vector Database)
- **Local:** `/mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha`
- **Coleções:**
  - `pandorha_system_rules` - Regras do sistema
  - `pandorha_bestiario` - Criaturas e monstros
  - `pandorha_magias` - Feitiços e magia
  - `pandorha_lore` - História e lore do mundo

### 3. Neo4j (Graph Database)
- **URI:** `bolt://localhost:7687`
- **Browser:** `http://localhost:7474`
- **Database:** `pandorha_world`
- **Usuário:** `neo4j` | **Senha:** `neo4j` (mude!)

### 4. Flask API RESTful
- **Local:** `http://localhost:5000`
- **Arquivo:** `pandorha_api.py`
- **Endpoints:**
  - `/api/characters` - Gerenciamento de personagens
  - `/api/roll` - Rolagens de dados
  - `/api/combat/start` - Iniciar combate
  - `/api/exploration/advance` - Exploração/Hexcrawl
  - `/api/rest` - Processar descanso
  - `/api/bestiary` - Listar criaturas

### 5. MCP Servers (Model Context Protocol)
- **SQLite:** `mcp_servers/mcp_sqlite.py`
- **ChromaDB:** `mcp_servers/mcp_chromadb.py`
- **Neo4j:** `mcp_servers/mcp_neo4j.py`

### 6. Skills Pandorha (37 total)
- `pandorha-orchestrator` - Guardião do Registro
- `pandorha-tactical-combat` - Motor de Combate
- `pandorha-chronicle-lore` - Gestor de GraphDB
- `pandorha-dice-engine` - Motor de Rolagem
- `pandorha-heartbeat` - Sistema de Mundo Vivo
- `pandorha-character-template` - Schema de Ficha
- `pandorha-protocol` - Protocolos e Configurações
- + 30 skills especializadas

---

## 🎮 COMO USAR

### Iniciar a API
```bash
# Terminal único
python3 pandorha_api.py
```

### Iniciar Servidores MCP
```bash
# Terminal 1 - SQLite
python3 mcp_servers/mcp_sqlite.py

# Terminal 2 - ChromaDB
python3 mcp_servers/mcp_chromadb.py

# Terminal 3 - Neo4j (se disponível)
python3 mcp_servers/mcp_neo4j.py
```

### Testar Instalação
```bash
# Testar ChromaDB
python3 scripts/test_chromadb.py

# Verificar setup
python3 setup_pandorha.py
```

### Testar API
```bash
# Criar personagem
curl -X POST http://localhost:5000/api/characters \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Kaelen",
    "nivel": 1,
    "eixos": {"fisico": 3, "mental": 2, "social": 1},
    "aplicacoes": {"conflito": 2, "interacao": 2, "resistencia": 2},
    "classe_bonus_hp": 5
  }'

# Rolar teste
curl -X POST http://localhost:5000/api/roll \
  -H "Content-Type: application/json" \
  -d '{"eixo_val": 3, "aplicacao_val": 2, "nivel": 1, "cd_alvo": 14}'

# Aplicar dano
curl -X POST http://localhost:5000/api/characters/<UUID>/damage \
  -H "Content-Type: application/json" \
  -d '{"dano": 8, "tipo_dano": "Cortante"}'
```

---

## 📖 REGRAS DO SISTEMA

### Regra 6/6
- **Eixos:** 6 pontos totais (Físico, Mental, Social)
- **Aplicações:** 6 pontos totais (Conflito, Interação, Resistência)

### Derivados
```
HP Máximo = 10 + Físico + Resistência + Bônus de Classe
CA = 10 + Nível + Físico + Conflito + Armadura
EE (Energia Etérica) = Mental + 1
Slots de Carga = (Físico + Resistência) + 6
```

### Sistema de Rolagem
```
Total = d20 + Eixo + Aplicação + Nível + ModExtra

Resultado:
- Sucesso Crítico: d20=20 OU Margem >= +10 → Dano x2
- Sucesso: Total >= DC → Efeito normal
- Sucesso com Custo: -1 a -4 → Efeito normal mas paga custo
- Falha: -5 < Margem < -1 → Nada acontece
- Falha Crítica: d20=1 OU Margem <= -5 → -1 Durabilidade
```

---

## 🔧 CONFIGURAÇÃO MCP

### pandorha.json
```json
{
  "mcp": {
    "sqlite": {
      "path": "/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db",
      "mode": "WAL",
      "atomic": true
    },
    "chromadb": {
      "path": "/mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha",
      "collection": "pandorha_system_rules"
    },
    "graphdb": {
      "driver": "neo4j",
      "uri": "bolt://localhost:7687",
      "database": "pandorha_world"
    }
  }
}
```

---

## 📊 STATUS DO SISTEMA

| Componente | Status | Porta |
|------------|--------|-------|
| SQLite | ✅ | - |
| ChromaDB | ✅ | - |
| Neo4j | ✅ | 7474 (HTTP), 7687 (Bolt) |
| Flask API | ✅ | 5000 |
| MCP SQLite | ✅ | - |
| MCP ChromaDB | ✅ | - |
| MCP Neo4j | ✅ | - |
| Skills | ✅ | 37 |

---

## 🚀 PRÓXIMOS PASSOS

1. **Configurar Neo4j** - Acesse `http://localhost:7474` e mude a senha
2. **Criar coleções ChromaDB** - Execute `scripts/setup_chromadb_collections.py`
3. **Configurar OpenClaw** - Aponte para as skills Pandorha
4. **Iniciar campanha** - Use `/novacamp` no chat
5. **Criar personagem** - Use `/criarpersonagem`

---

## 📚 DOCUMENTAÇÃO ADICIONAL

- `IMPLEMENTACAO_PANDORHA.md` - Documentação completa da implementação
- `VERIFICACAO_FINAL.md` - Verificação de status
- `pandorha.json` - Configuração do gateway
- `skills/*/SKILL.md` - Documentação de cada skill

---

**"O Guardião do Registro testemunha: O sistema está pronto. Que comece a campanha."**
