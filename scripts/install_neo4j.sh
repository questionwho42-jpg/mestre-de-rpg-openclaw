#!/bin/bash
# Instalação do Neo4j (GraphDB) para Pandorha
# Sistema: Linux/Debian/Ubuntu

set -e

echo "================================================"
echo "🕷️  INSTALAÇÃO DO NEO4J - PANDORHA GRAPHDB"
echo "================================================"

# Adicionar repositório do Neo4j
echo "[1/5] Adicionando repositório do Neo4j..."
wget -qO - https://debian.neo4j.com/neotechnology.gpg.key | gpg --dearmor -o /usr/share/keyrings/neo4j-archive-keyring.gpg 2>/dev/null || true
echo 'deb [signed-by=/usr/share/keyrings/neo4j-archive-keyring.gpg] https://debian.neo4j.com stable latest' > /etc/apt/sources.list.d/neo4j.list

# Atualizar pacotes
echo "[2/5] Atualizando pacotes..."
apt-get update -qq

# Instalar Java (dependência do Neo4j)
echo "[2.5/5] Instalando Java..."
apt-get install -y openjdk-17-jdk-headless

# Instalar Neo4j
echo "[3/5] Instalando Neo4j..."
apt-get install -y neo4j

# Configurar Neo4j
echo "[4/5] Configurando Neo4j..."
cp /etc/neo4j/neo4j.conf /etc/neo4j/neo4j.conf.backup 2>/dev/null || true

# Configurações para Pandorha
cat >> /etc/neo4j/neo4j.conf << 'NEO4J_EOF'

# ===========================================
# PANDORHA CONFIGURATION
# ===========================================

# Configurações de memória
dbms.memory.heap.initial_size=512m
dbms.memory.heap.max_size=1g
dbms.memory.pagecache.size=256m

# Configurações de rede
dbms.default_listen_address=0.0.0.0
dbms.connector.bolt.listen_address=:7687
dbms.connector.http.listen_address=:7474

# Logging
dbms.logs.http.enabled=true
dbms.logs.query.enabled=true
dbms.logs.query.rotation.keep_number=5
NEO4J_EOF

# Configurar senha inicial
echo "[5/5] Configurando senha..."
if [ -f /tmp/neo4j_password ]; then
    PASSWORD=$(cat /tmp/neo4j_password)
    NEO4J_PASSWORD="$PASSWORD" neo4j-admin set-initial-password "$PASSWORD" 2>/dev/null || true
fi

# Iniciar Neo4j
systemctl daemon-reload
systemctl enable neo4j
systemctl start neo4j

# Aguardar inicialização
sleep 15

# Verificar status
if systemctl is-active --quiet neo4j; then
    echo ""
    echo "================================================"
    echo "✅ NEO4J INSTALADO COM SUCESSO!"
    echo "================================================"
    echo ""
    echo "📍 Acesso:"
    echo "   - Browser: http://localhost:7474"
    echo "   - Bolt:    bolt://localhost:7687"
    echo ""
    echo "🔐 Login:"
    echo "   - Usuário: neo4j"
    echo "   - Senha:   neo4j (mude no primeiro acesso)"
    echo ""
    echo "📊 Criar database Pandorha:"
    echo "   1. Acesse http://localhost:7474"
    echo "   2. Execute: CREATE DATABASE pandorha_world"
    echo ""
    echo "🛠️  Comandos úteis:"
    echo "   - systemctl status neo4j"
    echo "   - systemctl stop neo4j"
    echo "   - systemctl restart neo4j"
    echo "================================================"
else
    echo ""
    echo "❌ ERRO: Neo4j não iniciou corretamente"
    echo "   Verifique: systemctl status neo4j"
    echo "   Logs: /var/log/neo4j/"
    exit 1
fi
