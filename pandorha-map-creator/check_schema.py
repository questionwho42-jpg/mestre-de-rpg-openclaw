#!/usr/bin/env python3
import sqlite3

DB_PATH = '/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db'

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Listar todas as tabelas
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tabelas = cursor.fetchall()
print("Tabelas existentes:")
for t in tabelas:
    print(f"  - {t[0]}")

# Verificar schema da tabela personagens
try:
    cursor.execute("PRAGMA table_info(personagens)")
    colunas = cursor.fetchall()
    print("\nSchema de personagens:")
    for col in colunas:
        print(f"  {col[1]} ({col[2]})")
except Exception as e:
    print(f"\nTabela personagens não existe: {e}")

conn.close()
