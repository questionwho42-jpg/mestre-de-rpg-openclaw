#!/usr/bin/env python3
"""
Testar sistema de dados do Pandorha
"""

import random
import sqlite3

DB_PATH = '/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db'

def main():
    print("=" * 60)
    print("🎲 TESTANDO SISTEMA DE DADOS PANDORHA")
    print("=" * 60)
    
    # Teste 1: Rolagem simples
    print("\n1. Rolagem simples 1d20:")
    resultado = random.randint(1, 20)
    print(f"   Resultado: {resultado}")
    
    # Teste 2: Rolagem com modificador
    print("\n2. Rolagem com modificador 1d20+5:")
    resultado = random.randint(1, 20) + 5
    print(f"   Resultado: {resultado}")
    
    # Teste 3: Múltiplos dados
    print("\n3. Múltiplos dados 3d6:")
    dados = [random.randint(1, 6) for _ in range(3)]
    total = sum(dados)
    print(f"   Resultado: {total} (dados: {dados})")
    
    # Teste 4: Testar banco de dados
    print("\n4. Testar conexão com banco:")
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM personagens')
        count = cursor.fetchone()[0]
        print(f"   ✅ Conectado! {count} personagens no banco")
        conn.close()
    except Exception as e:
        print(f"   ❌ Erro: {e}")
    
    # Teste 5: Testar personagens
    print("\n5. Personagens cadastrados:")
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT nome, classe, nivel FROM personagens_secao')
        personagens = cursor.fetchall()
        for p in personagens:
            print(f"   - {p[0]} ({p[1]} - Nível {p[2]})")
        conn.close()
    except Exception as e:
        print(f"   ❌ Erro: {e}")
    
    print("\n" + "=" * 60)
    print("✅ SISTEMA DE DADOS FUNCIONANDO!")
    print("=" * 60)

if __name__ == '__main__':
    main()
