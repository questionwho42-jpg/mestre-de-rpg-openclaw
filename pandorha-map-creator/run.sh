#!/bin/bash

echo "============================================================"
echo "🗺️  PANDORHA MAP CREATOR - Iniciando..."
echo "============================================================"

# Mudar para diretório do projeto
cd /mnt/data/openclaw/workspace/.openclaw/workspace/pandorha-map-creator

# Instalar dependências
echo "📦 Instalando dependências..."
pip3 install -r requirements.txt --quiet

# Verificar se as dependências foram instaladas
if [ $? -ne 0 ]; then
    echo "❌ Erro ao instalar dependências"
    exit 1
fi

echo "✅ Dependências instaladas"

# Mostrar informações
echo ""
echo "============================================================"
echo "📡 CONFIGURAÇÃO"
echo "============================================================"
echo "🌍 Acesso Local:    http://localhost:5000"
echo "🌐 Acesso Externo:  http://<SEU-IP>:5000"
echo "💾 Database:        pandorha.db"
echo "🤖 LLM:             Gensee API (local)"
echo "============================================================"
echo ""
echo "🚀 Iniciando servidor Flask..."
echo ""

# Iniciar Flask
python3 backend/app.py
