#!/bin/bash
# INSTALAÇÃO COMPLETA - SISTEMA PANDORHA
# Instala Neo4j, ChromaDB, APIs e configura tudo

set -e

echo "================================================"
echo "🎲 INSTALAÇÃO COMPLETA - SISTEMA PANDORHA v2.5"
echo "================================================"
echo ""

# Cores
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Função para verificar se comando existe
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# 1. Instalar dependências do sistema
echo -e "${YELLOW}[1/6] Instalando dependências do sistema...${NC}"
apt-get update -qq
apt-get install -y -qq wget curl python3-pip git openjdk-17-jdk-headless

# 2. Instalar Neo4j
echo -e "${YELLOW}[2/6] Instalando Neo4j (GraphDB)...${NC}"
wget -qO - https://debian.neo4j.com/neotechnology.gpg.key | gpg --dearmor -o /usr/share/keyrings/neo4j-archive-keyring.gpg 2>/dev/null || true
echo 'deb [signed-by=/usr/share/keyrings/neo4j-archive-keyring.gpg] https://debian.neo4j.com stable latest' > /etc/apt/sources.list.d/neo4j.list
apt-get update -qq
apt-get install -y -qq neo4j

# Configurar Neo4j
cat >> /etc/neo4j/neo4j.conf << 'NEO4J_EOF'
# PANDORHA CONFIG
dbms.memory.heap.initial_size=512m
dbms.memory.heap.max_size=1g
dbms.memory.pagecache.size=256m
dbms.default_listen_address=0.0.0.0
dbms.connector.bolt.listen_address=:7687
dbms.connector.http.listen_address=:7474
NEO4J_EOF

systemctl daemon-reload
systemctl enable neo4j
systemctl start neo4j

# Aguardar Neo4j
echo "   Aguardando Neo4j iniciar..."
sleep 15

# 3. Instalar ChromaDB
echo -e "${YELLOW}[3/6] Instalando ChromaDB...${NC}"
pip3 install chromadb>=0.5.0 sentence-transformers numpy pydantic

# Criar diretório
mkdir -p /mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha

# 4. Instalar dependências Python do Pandorha
echo -e "${YELLOW}[4/6] Instalando dependências Python...${NC}"
pip3 install flask flask-cors neo4j

# 5. Configurar permissões
echo -e "${YELLOW}[5/6] Configurando permissões...${NC}"
chmod +x /mnt/data/openclaw/workspace/.openclaw/workspace/scripts/*.sh
chmod +x /mnt/data/openclaw/workspace/.openclaw/workspace/setup_pandorha.py

# 6. Executar setup
echo -e "${YELLOW}[6/6] Executando setup...${NC}"
python3 /mnt/data/openclaw/workspace/.openclaw/workspace/setup_pandorha.py

echo ""
echo "================================================"
echo -e "${GREEN}✅ INSTALAÇÃO COMPLETADA COM SUCESSO!${NC}"
echo "================================================"
echo ""
echo "📊 STATUS DO SISTEMA:"
echo ""

# Verificar Neo4j
if systemctl is-active --quiet neo4j; then
    echo -e "   ${GREEN}✓ Neo4j (GraphDB)${NC} - Rodando"
else
    echo -e "   ${RED}✗ Neo4j${NC} - Não iniciado"
fi

# Verificar ChromaDB
if python3 -c "import chromadb" 2>/dev/null; then
    echo -e "   ${GREEN}✓ ChromaDB${NC} - Instalado"
else
    echo -e "   ${RED}✗ ChromaDB${NC} - Não instalado"
fi

# Verificar Python packages
if python3 -c "import flask" 2>/dev/null; then
    echo -e "   ${GREEN}✓ Flask API${NC} - Disponível"
else
    echo -e "   ${RED}✗ Flask API${NC} - Não disponível"
fi

echo ""
echo "🚀 PRÓXIMOS PASSOS:"
echo ""
echo "1. Iniciar API Pandorha:"
echo "   python3 pandorha_api.py"
echo ""
echo "2. Iniciar servidores MCP:"
echo "   # Terminal 1 - SQLite"
echo "   python3 mcp_servers/mcp_sqlite.py"
echo ""
echo "   # Terminal 2 - ChromaDB"
echo "   python3 mcp_servers/mcp_chromadb.py"
echo ""
echo "   # Terminal 3 - Neo4j (se disponível)"
echo "   python3 mcp_servers/mcp_neo4j.py"
echo ""
echo "3. Testar instalação:"
echo "   python3 scripts/test_chromadb.py"
echo ""
echo "4. Acessar Neo4j Browser:"
echo "   http://localhost:7474"
echo "   Usuário: neo4j"
echo "   Senha: neo4j (mude no primeiro acesso)"
echo ""
echo "5. Documentação completa:"
echo "   cat IMPLEMENTACAO_PANDORHA.md"
echo "   cat VERIFICACAO_FINAL.md"
echo ""
echo "================================================"
echo -e "${GREEN}BOA SORTE, ANDARILHO!${NC}"
echo "================================================"
