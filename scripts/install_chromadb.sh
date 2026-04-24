#!/bin/bash
# Instalação do ChromaDB para Pandorha
# Sistema: Linux com Python 3.11+

set -e

echo "================================================"
echo "🔵 INSTALAÇÃO DO CHROMADB - PANDORHA RAG"
echo "================================================"

# Verificar Python
echo "[1/4] Verificando Python..."
PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
echo "   Python $PYTHON_VERSION detectado"

# Verificar pip
echo "[2/4] Verificando pip..."
if ! command -v pip3 &> /dev/null; then
    echo "   Instalando pip..."
    apt-get update -qq
    apt-get install -y python3-pip
fi

# Criar diretório para dados do ChromaDB
echo "[3/4] Criando diretório de dados..."
CHROMA_DIR="/mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha"
mkdir -p "$CHROMA_DIR"
chown -R $USER:$USER "$CHROMA_DIR"

# Instalar ChromaDB e dependências
echo "[4/4] Instalando ChromaDB e dependências..."
pip3 install --upgrade pip
pip3 install chromadb>=0.5.0
pip3 install sentence-transformers>=2.2.0
pip3 install numpy>=1.24.0
pip3 install pydantic>=2.0.0

echo ""
echo "================================================"
echo "✅ CHROMADB INSTALADO COM SUCESSO!"
echo "================================================"
echo ""
echo "📁 Dados: $CHROMA_DIR"
echo ""
echo "🧪 Testar instalação:"
echo "   python3 scripts/test_chromadb.py"
echo ""
echo "📊 Coleções que serão criadas:"
echo "   - pandorha_system_rules (regras do sistema)"
echo "   - pandorha_bestiario (criaturas)"
echo "   - pandorha_magias (feitiços)"
echo "   - pandorha_lore (história do mundo)"
echo "================================================"
