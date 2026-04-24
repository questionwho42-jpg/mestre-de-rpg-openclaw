#!/bin/bash
# INICIAR SISTEMA PANDORHA COMPLETO
# Sem dependência do Neo4j - Usa GraphDB JSON

echo "================================================"
echo "🎲 INICIANDO SISTEMA PANDORHA v2.5"
echo "================================================"
echo ""

cd /mnt/data/openclaw/workspace/.openclaw/workspace

echo "[1/4] Iniciando API REST..."
python3 pandorha_api.py &
sleep 2

echo "[2/4] Iniciando MCP SQLite..."
python3 mcp_servers/mcp_sqlite.py &
sleep 1

echo "[3/4] Iniciando MCP ChromaDB..."
python3 mcp_servers/mcp_chromadb.py &
sleep 1

echo "[4/4] Iniciando MCP GraphDB (JSON)..."
python3 mcp_servers/mcp_graphdb_json.py &
sleep 1

echo ""
echo "================================================"
echo "✅ SISTEMA PANDORHA INICIADO!"
echo "================================================"
echo ""
echo "📊 SERVIÇOS ATIVOS:"
echo "   • API REST:        http://localhost:5000"
echo "   • MCP SQLite:      Rodando"
echo "   • MCP ChromaDB:    Rodando"
echo "   • MCP GraphDB:     Rodando (JSON)"
echo ""
echo "🧪 TESTE RÁPIDO:"
echo "   curl http://localhost:5000/api/status"
echo ""
echo "📝 DADOS ARMAZENADOS EM:"
echo "   • SQLite:    pandorha/pandorha.db"
echo "   • ChromaDB:  chroma_pandorha/"
echo "   • GraphDB:   pandorha/graph_world.json"
echo ""
echo "================================================"
