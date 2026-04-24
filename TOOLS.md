# TOOLS.md - Configurações Pandorha

Skills definem _como_ as ferramentas funcionam. Este arquivo contém as configurações específicas deste ambiente.

---

## 🗄️ Database

### SQLite
- **Path:** `/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db`
- **Modo:** WAL (Write-Ahead Logging)
- **Tabelas:** personagens, rolagens, encontros, inventario

### ChromaDB (Vector)
- **Path:** `/mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha`
- **Coleções:**
  - `pandorha_system_rules` - Regras do sistema
  - `pandorha_bestiario` - Criaturas e monstros
  - `pandorha_magias` - Feitiços (círculos 0-10)
  - `pandorha_lore` - História e lore do mundo

### Neo4j (GraphDB)
- **URI:** `bolt://localhost:7687`
- **HTTP:** `http://localhost:7474`
- **Database:** `pandorha_world`
- **Usuário:** `neo4j`
- **Senha:** `neo4j` (⚠️ mudar no primeiro acesso!)
- **Labels:** NPC, FACCAO, LOCAL, EVENTO, ITEM

---

## 🌐 API REST

### Endpoint Base
- **URL:** `http://localhost:5000`
- **Arquivo:** `/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha_api.py`

### Endpoints Disponíveis
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/characters` | Criar personagem |
| GET | `/api/characters/<uuid>` | Obter personagem |
| POST | `/api/characters/<uuid>/damage` | Aplicar dano |
| POST | `/api/roll` | Realizar rolagem |
| POST | `/api/combat/start` | Iniciar combate |
| POST | `/api/exploration/advance` | Avançar hexcrawl |
| POST | `/api/rest` | Processar descanso |
| GET | `/api/bestiary` | Listar criaturas |
| GET | `/api/status` | Status do sistema |

---

## 🔌 MCP Servers

### SQLite MCP
- **Arquivo:** `/mnt/data/openclaw/workspace/.openclaw/workspace/mcp_servers/mcp_sqlite.py`
- **Tools:** `rolar_teste`, `aplicar_dano`, `get_personagem`, `criar_personagem`

### ChromaDB MCP
- **Arquivo:** `/mnt/data/openclaw/workspace/.openclaw/workspace/mcp_servers/mcp_chromadb.py`
- **Tools:** `query_chromadb`, `add_to_chromadb`, `list_collections`

### Neo4j MCP
- **Arquivo:** `/mnt/data/openclaw/workspace/.openclaw/workspace/mcp_servers/mcp_neo4j.py`
- **Tools:** `query_graph`, `create_npc`, `create_faccao`, `add_relationship`, `search_nodes`

---

## 🎲 Skills Pandorha (37 total)

### Core
- `pandorha-orchestrator` - Guardião do Registro (narrativa principal)
- `pandorha-tactical-combat` - Motor de combate tático
- `pandorha-chronicle-lore` - Gestor de GraphDB e lore
- `pandorha-dice-engine` - Motor de rolagem (Python)
- `pandorha-heartbeat` - Sistema de mundo vivo

### Classes
- `pandorha-vanguarda` - Vanguarda (tanque)
- `pandorha-tecelao` - Tecelão (mago)
- `pandorha-emissario` - Emissário (face)
- `pandorha-cacador` - Caçador (ranger)

### Sistema
- `pandorha-mestre-jogo` - Regras gerais do jogo
- `pandorha-bestiario` - Database de criaturas
- `pandorha-grimorio` - Database de magias
- `pandorha-arsenal` - Equipamentos e itens
- `pandorha-progressao` - Level up e XP
- `pandorha-condicoes` - Condições e status
- `pandorha-ferimentos-cura` - Sistema de cura

### Matrizes
- `pandorha-matriz-fisica` - Eixo Físico
- `pandorha-matriz-mental` - Eixo Mental
- `pandorha-matriz-social` - Eixo Social

### Mundo
- `pandorha-world-lore` - Lore do mundo
- `pandorha-regioes` - Regiões e hexes
- `pandorha-guildas` - Facções e guildas
- `pandorha-deuses-religioes` - Panteão
- `pandorha-ancestralidades` - Raças
- `pandorha-antecedentes` - Origens

### Especializadas
- `pandorha-character-builder` - Criação de personagem
- `pandorha-character-template` - Schema de ficha
- `pandorha-combat-manager` - Gerenciador de combate
- `pandorha-magic-codex` - Codex de magia
- `pandorha-rituais` - Rituais
- `pandorha-fama-infamia` - Sistema de reputação
- `pandorha-rules-master` - Árbitro de regras
- `pandorha-testes-dcs` - Tabela de DCs
- `pandorha-tags` - Sistema de tags
- `pandorha-expert-system` - Sistema especialista
- `pandorha-magias-circulo-0` - Magias de círculo 0
- `pandorha-protocol` - Protocolos e configs
- `pandorha-matriz-mental` - Matriz mental

---

## 📁 Caminhos do Sistema

```
/workspace/.openclaw/workspace/
├── pandorha/
│   └── pandorha.db              # SQLite
├── chroma_pandorha/             # ChromaDB
├── mcp_servers/
│   ├── mcp_sqlite.py
│   ├── mcp_chromadb.py
│   └── mcp_neo4j.py
├── skills/pandorha-*/           # 37 skills
├── pandorha_api.py              # API REST
├── setup_pandorha.py            # Setup script
├── pandorha.json                # Gateway config
└── scripts/
    ├── install_neo4j.sh
    ├── install_chromadb.sh
    └── test_chromadb.py
```

---

## 🔧 Comandos Úteis

```bash
# Iniciar API
python3 pandorha_api.py

# Iniciar MCP Servers (terminais separados)
python3 mcp_servers/mcp_sqlite.py
python3 mcp_servers/mcp_chromadb.py
python3 mcp_servers/mcp_neo4j.py

# Verificar instalação
./verify_installation.sh

# Testar ChromaDB
python3 scripts/test_chromadb.py

# Iniciar Neo4j (requer sudo)
sudo systemctl start neo4j

# Acessar Neo4j Browser
# http://localhost:7474 (neo4j/neo4j)
```

---

## 🎯 Versão do Sistema

- **Gateway:** 2.5-PANDORHA
- **Modelo:** Qwen 3.5 397B (Gensee)
- **Skills:** 37
- **Status:** ✅ OPERACIONAL
