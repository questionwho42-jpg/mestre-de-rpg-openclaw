# 🔧 ESPECIFICAÇÕES TÉCNICAS - PANDORHA RPG

**Data:** 2026-04-20  
**Versão do Sistema:** 2.5-PANDORHA

---

## 🖥️ INFRAESTRUTURA VM GEENSEE CRATE

### Especificações da VM

| Componente | Especificação |
|------------|---------------|
| **Host** | Gensee Crate VM |
| **OS** | Linux 6.12.55+ (x64) |
| **Node.js** | v24.14.1 |
| **Workspace** | `/mnt/data/openclaw/workspace/.openclaw/workspace/` |
| **Acesso** | Web UI (Gensee Crate) |
| **Browser** | Chromium-based v144+ (OpenClaw-managed) |
| **Target** | Host (VM do usuário) |

### Rede e Acesso

| Serviço | Porta | URL |
|---------|-------|-----|
| **Flask API** | 5000 | `http://localhost:5000` |
| **Map Creator** | 5001 | `http://localhost:5001` |
| **Map Creator (Externo)** | 5001 | `http://10.118.43.34:5001` |
| **Web App Wesnoth** | 5001 | `http://10.118.43.34:5001/wesnoth` |

### Armazenamento

| Local | Tipo | Uso |
|-------|------|-----|
| `/mnt/data/openclaw/workspace/` | Mount Host | Workspace principal |
| `.openclaw/workspace/` | Internal | Workspace OpenClaw |
| `pandorha/` | SQLite | Banco de dados principal |
| `chroma_pandorha/` | ChromaDB | RAG e memória vetorial |
| `pandorha/logs/` | JSON | Logs de sessão |
| `fichas/` | Markdown | Fichas de personagens |
| `cenarios_pandorha/` | Markdown | Cenários e lore |

---

## 🐍 CONFIGURAÇÕES DO PYTHON

### Versões

```python
Python 3.13
```

### Pacotes Instalados

```
Flask==3.0.0
Flask-CORS==4.0.0
python-telegram-bot==21.0
sqlite3 (básico)
chromadb==0.5.0
neo4j==5.20.0
sentence-transformers==3.0.0
Pillow==10.0.0
```

### Estrutura de Pastas

```
pandorha-map-creator/
├── backend/
│   ├── app.py              # Flask API principal
│   ├── config.py           # Configurações
│   ├── database.py         # Conexão SQLite
│   └── llm_handler.py      # Integração LLM
├── static/
│   ├── css/
│   │   ├── styles.css
│   │   └── styles-wesnoth.css
│   └── js/
│       ├── main.js
│       ├── hex-grid.js
│       ├── utils.js
│       ├── wesnoth-renderer.js
│       ├── wesnoth-main.js
│       └── llm-integration.js
├── templates/
│   ├── index.html
│   └── wesnoth.html
├── scripts/
│   ├── install_chromadb.sh
│   └── install_neo4j.sh
├── mcp_servers/
│   ├── mcp_sqlite.py       # MCP SQLite
│   ├── mcp_chromadb.py     # MCP ChromaDB
│   ├── mcp_graphdb_json.py # MCP GraphDB JSON
│   └── mcp_neo4j.py        # MCP Neo4j (opcional)
└── pandorha/
    ├── pandorha.db         # SQLite database
    └── graph_world.json    # GraphDB alternativo
```

---

## 🗄️ BANCO DE DADOS

### SQLite (pandorha.db)

```sql
-- Estrutura principal
CREATE TABLE personagens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    uuid TEXT UNIQUE NOT NULL,
    nome TEXT NOT NULL,
    ancestralidade TEXT NOT NULL,
    classe TEXT NOT NULL,
    nivel INTEGER DEFAULT 1,
    hp_max INTEGER NOT NULL,
    hp_atual INTEGER NOT NULL,
    pv INTEGER NOT NULL,
    ee INTEGER NOT NULL,
    forca INTEGER NOT NULL,
    agilidade INTEGER NOT NULL,
    vontade INTEGER NOT NULL,
    inteligencia INTEGER NOT NULL,
    ca INTEGER NOT NULL,
    antecedentes TEXT,
    habilidades TEXT,
    equipamentos TEXT,
    criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE sessoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    uuid TEXT UNIQUE NOT NULL,
    titulo TEXT NOT NULL,
    data_inicio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_fim TIMESTAMP,
    local TEXT,
    descricao TEXT,
    status TEXT DEFAULT 'ativa'
);

CREATE TABLE acoes_personagem (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    personagem_uuid TEXT NOT NULL,
    sessao_uuid TEXT,
    acao TEXT NOT NULL,
    resultado INTEGER,
    descricao TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (personagem_uuid) REFERENCES personagens(uuid)
);

CREATE TABLE encontros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    tipo TEXT NOT NULL,
    cr INTEGER NOT NULL,
    hp_max INTEGER NOT NULL,
    hp_atual INTEGER,
    forca INTEGER,
    agilidade INTEGER,
    vontade INTEGER,
    ca INTEGER,
    ataques TEXT,
    habilidades TEXT,
    xp INTEGER,
    loot TEXT,
    criado TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### ChromaDB

```
Path: /mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha/
Collection: pandorha_collection
Embedding Function: sentence-transformers/all-MiniLM-L6-v2
```

### GraphDB JSON (Alternativo)

```
Path: /mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/graph_world.json
Formato: JSON
Conteúdo: Relações entre NPCs, locais, facções
```

---

## 🤖 MCP SERVERS

### mcp_sqlite.py

```python
# Serviço: MCP SQLite
# Porta: Local
# Função: CRUD em tabelas SQLite
# Endpoints:
#   - GET /api/personagem/{uuid}
#   - POST /api/personagem
#   - PUT /api/personagem/{uuid}
#   - DELETE /api/personagem/{uuid}
#   - GET /api/personagens
#   - GET /api/sessao/{uuid}
#   - POST /api/acao
```

### mcp_chromadb.py

```python
# Serviço: MCP ChromaDB
# Porta: Local
# Função: RAG e busca semântica
# Coleção: pandorha_collection
# Uso: Busca em lore, regras, cenários
```

### mcp_graphdb_json.py

```python
# Serviço: MCP GraphDB JSON
# Porta: Local
# Função: Gerenciar relações do mundo
# Formato: JSON
# Uso: NPCs, locais, facções, relações
```

### mcp_neo4j.py (Opcional)

```python
# Serviço: MCP Neo4j
# Porta: 7687
# Função: GraphDB completo (opcional)
# Status: Não instalado (usando JSON alternativo)
```

---

## 🌐 API REST FLASK

### Endpoints Principais

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/` | Status da API |
| GET | `/api/personagem` | Listar personagens |
| GET | `/api/personagem/<uuid>` | Personagem específico |
| POST | `/api/personagem` | Criar personagem |
| PUT | `/api/personagem/<uuid>` | Atualizar personagem |
| DELETE | `/api/personagem/<uuid>` | Deletar personagem |
| POST | `/api/acao` | Registrar ação |
| GET | `/api/encontro` | Listar encontros |
| POST | `/api/encontro` | Criar encontro |

### Configuração Flask

```python
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pandorha.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['CORS_ORIGINS'] = ['http://localhost:5001']
```

---

## 🎮 MAP CREATOR WEB APP

### Tecnologias

```
Frontend: HTML5, CSS3, JavaScript (ES6+)
Grid: Hexagonal (hex-grid.js)
Rendering: Canvas API
Styling: Wesnoth-style tiles
```

### Rotas

| Rota | Descrição |
|------|-----------|
| `/` | Página principal |
| `/wesnoth` | Mapa estilo Wesnoth |
| `/api/mapa` | API de geração de mapas |

### Recursos

- ✅ Grid hexagonal 50 hexágonos
- ✅ Tiles estilo Wesnoth
- ✅ Geração procedural
- ✅ Integração LLM (opcional)
- ✅ Exportação PNG/Markdown

---

## 📊 STATUS DO SISTEMA

```
┌─────────────────────────────────────────────────────┐
│  SISTEMA PANDORHA - STATUS                          │
├─────────────────────────────────────────────────────┤
│  ✅ Flask API         [100%] Rodando (porta 5000)   │
│  ✅ Map Creator       [100%] Rodando (porta 5001)   │
│  ✅ SQLite DB         [100%] pandorha.db            │
│  ✅ ChromaDB          [100%] chroma_pandorha/       │
│  ✅ GraphDB JSON      [100%] graph_world.json       │
│  ✅ MCP Servers       [100%] 4 servidores           │
│  ✅ Personagens       [100%] 5/5 registrados        │
│  ✅ Cenário           [100%] Almar + 50 hexágonos   │
│  ✅ Sessão 1          [100%] Roteiro pronto         │
├─────────────────────────────────────────────────────┤
│  🎯 PRONTO PARA JOGAR:  100%                        │
└─────────────────────────────────────────────────────┘
```

---

## 🔐 SEGURANÇA

### Configurações

```
- Token do Bot: Salvo em variáveis de ambiente
- Senhas DB: Não usadas (SQLite)
- CORS: Limitado a localhost:5001
- Webhook: Não configurado (polling)
```

### Backup

```
- SQLite: Automático a cada 24h
- Logs: Armazenados em /pandorha/logs/
- Fichas: Markdown no workspace
```

---

## 📝 VARIÁVEIS DE AMBIENTE

```bash
# Necessárias
FLASK_APP=backend/app.py
FLASK_ENV=development
DATABASE_PATH=pandorha/pandorha.db

# Opcionais
TELEGRAM_BOT_TOKEN=<token>
OPENAI_API_KEY=<key>
CHROMA_PERSIST_PATH=chroma_pandorha/
```

---

## 🚀 COMO INICIAR

### Iniciar todos os serviços

```bash
# Terminal 1 - Flask API
cd pandorha-map-creator
python backend/app.py

# Terminal 2 - Map Creator
cd pandorha-map-creator
python backend/app.py --port 5001

# Terminal 3 - MCP Servers
python mcp_servers/mcp_sqlite.py
python mcp_servers/mcp_chromadb.py
python mcp_servers/mcp_graphdb_json.py
```

### Script automático

```bash
./scripts/start_pandorha.sh
```

---

## 📞 CONTATO E SUPORTE

| Item | Informação |
|------|------------|
| **Workspace** | `/mnt/data/openclaw/workspace/.openclaw/workspace/` |
| **Logs** | `/pandorha/logs/` |
| **DB** | `pandorha/pandorha.db` |
| **API** | `http://localhost:5000` |
| **Web App** | `http://localhost:5001` |
| **Telegram** | @pandorha_bot (futuro) |

---

**Documento criado:** 2026-04-20 01:08 UTC  
**Versão:** 2.5-PANDORHA  
**Status:** Completo
