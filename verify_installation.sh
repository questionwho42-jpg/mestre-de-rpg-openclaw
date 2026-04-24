#!/bin/bash
# VERIFICAÇÃO FINAL - SISTEMA PANDORHA
# Verifica se todos os componentes foram instalados corretamente

echo "================================================"
echo "🔍 VERIFICAÇÃO FINAL - SISTEMA PANDORHA v2.5"
echo "================================================"
echo ""

# Contadores
OK=0
WARN=0
FAIL=0

# Função para verificar
check() {
    if [ $? -eq 0 ]; then
        echo -e "   ✓ $1"
        ((OK++))
    else
        echo -e "   ✗ $1"
        ((FAIL++))
    fi
}

# 1. Verificar Python
echo "[1/10] Verificando Python..."
python3 --version | grep -q "Python 3"
check "Python 3 instalado"

# 2. Verificar pip
echo "[2/10] Verificando pip..."
command -v pip3 >/dev/null 2>&1
check "pip3 disponível"

# 3. Verificar Neo4j
echo "[3/10] Verificando Neo4j..."
if systemctl is-active --quiet neo4j 2>/dev/null; then
    echo -e "   ✓ Neo4j rodando"
    ((OK++))
else
    echo -e "   ⚠ Neo4j não iniciado (execute: sudo systemctl start neo4j)"
    ((WARN++))
fi

# 4. Verificar ChromaDB
echo "[4/10] Verificando ChromaDB..."
python3 -c "import chromadb" 2>/dev/null
check "ChromaDB instalado"

# 5. Verificar sentence-transformers
echo "[5/10] Verificando sentence-transformers..."
python3 -c "from sentence_transformers import SentenceTransformer" 2>/dev/null
check "Sentence Transformers instalado"

# 6. Verificar Flask
echo "[6/10] Verificando Flask..."
python3 -c "import flask" 2>/dev/null
check "Flask instalado"

# 7. Verificar Neo4j driver
echo "[7/10] Verificando Neo4j driver..."
python3 -c "from neo4j import GraphDatabase" 2>/dev/null
check "Neo4j driver instalado"

# 8. Verificar arquivos de skills
echo "[8/10] Verificando skills..."
SKILL_COUNT=$(find /mnt/data/openclaw/workspace/.openclaw/workspace/skills/pandorha-*/SKILL.md 2>/dev/null | wc -l)
if [ $SKILL_COUNT -ge 30 ]; then
    echo -e "   ✓ $SKILL_COUNT skills encontradas"
    ((OK++))
else
    echo -e "   ✗ Apenas $SKILL_COUNT skills encontradas"
    ((FAIL++))
fi

# 9. Verificar database
echo "[9/10] Verificando database SQLite..."
test -f /mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db
check "Database existe"

# 10. Verificar diretórios
echo "[10/10] Verificando diretórios..."
test -d /mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha
check "Diretório ChromaDB existe"

echo ""
echo "================================================"
echo "📊 RESULTADO:"
echo "================================================"
echo -e "   ${GREEN}✓ OK: $OK${NC}"
if [ $WARN -gt 0 ]; then
    echo -e "   ${YELLOW}⚠ WARN: $WARN${NC}"
fi
if [ $FAIL -gt 0 ]; then
    echo -e "   ${RED}✗ FAIL: $FAIL${NC}"
fi
echo ""

if [ $FAIL -eq 0 ]; then
    echo -e "${GREEN}✅ SISTEMA PRONTO PARA USO!${NC}"
    echo ""
    echo "🚀 Para iniciar:"
    echo "   1. python3 pandorha_api.py"
    echo "   2. python3 mcp_servers/mcp_sqlite.py"
    echo "   3. python3 mcp_servers/mcp_chromadb.py"
    echo "   4. (Opcional) python3 mcp_servers/mcp_neo4j.py"
    echo ""
    echo "📖 Documentação: cat DOCUMENTACAO_COMPLETA.md"
else
    echo -e "${RED}⚠ SOME COMPONENTES PRECISAM DE ATENÇÃO${NC}"
    echo ""
    echo "Execute: ./install_pandorha_complete.sh para reparar"
fi

echo "================================================"
