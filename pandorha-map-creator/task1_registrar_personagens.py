#!/usr/bin/env python3
"""
Registrar os 5 personagens na API SQLite
"""

import sqlite3
from datetime import datetime

DB_PATH = '/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db'

PERSONAGENS = [
    {
        'uuid': '052d5c7e929891dc',
        'nome': 'Daemon Morstem',
        'classe': 'Vanguarda',
        'ancestralidade': 'Humano',
        'antecedente': 'Eremita',
        'nivel': 1,
        'hp': 24, 'pv': 12, 'ee': 15,
        'forca': 16, 'agilidade': 12, 'vontade': 14,
        'carisma': 15, 'inteligencia': 12, 'sabedoria': 13,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'uuid': '7bf726732517b7b5',
        'nome': 'Lyra Mãos de Prata',
        'classe': 'Tecelã',
        'ancestralidade': 'Elfa',
        'antecedente': 'Acólito',
        'nivel': 1,
        'hp': 18, 'pv': 14, 'ee': 19,
        'forca': 10, 'agilidade': 14, 'vontade': 13,
        'carisma': 12, 'inteligencia': 14, 'sabedoria': 16,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'uuid': '5ca03f838ab71db5',
        'nome': 'Krog Quebra-Ossos',
        'classe': 'Vanguarda',
        'ancestralidade': 'Anão',
        'antecedente': 'Gladiador',
        'nivel': 1,
        'hp': 28, 'pv': 14, 'ee': 14,
        'forca': 18, 'agilidade': 10, 'vontade': 14,
        'carisma': 11, 'inteligencia': 12, 'sabedoria': 13,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'uuid': '2d5479dba3ae4394',
        'nome': 'Sylas Olho da Tormenta',
        'classe': 'Emissário',
        'ancestralidade': 'Umbral',
        'antecedente': 'Acólito',
        'nivel': 1,
        'hp': 20, 'pv': 16, 'ee': 18,
        'forca': 10, 'agilidade': 12, 'vontade': 16,
        'carisma': 14, 'inteligencia': 14, 'sabedoria': 16,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'uuid': '587c97dae4c7b5c8',
        'nome': 'Thalassa Maré de Sangue',
        'classe': 'Caçador',
        'ancestralidade': 'Feras',
        'antecedente': 'Nômade',
        'nivel': 1,
        'hp': 22, 'pv': 13, 'ee': 15,
        'forca': 14, 'agilidade': 16, 'vontade': 12,
        'carisma': 13, 'inteligencia': 12, 'sabedoria': 14,
        'grupo': 'O Evangelho da Revelação'
    }
]

def main():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Verificar tabelas existentes
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tabelas = cursor.fetchall()
    print("Tabelas existentes:")
    for t in tabelas:
        print(f"  - {t[0]}")
    
    # Criar tabela personagens_secao se personagem já existir
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS personagens_secao (
            uuid TEXT PRIMARY KEY,
            nome TEXT NOT NULL,
            classe TEXT,
            ancestralidade TEXT,
            antecedente TEXT,
            nivel INTEGER DEFAULT 1,
            hp INTEGER,
            pv INTEGER,
            ee INTEGER,
            forca INTEGER,
            agilidade INTEGER,
            vontade INTEGER,
            carisma INTEGER,
            inteligencia INTEGER,
            sabedoria INTEGER,
            grupo TEXT,
            criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Registrar personagens
    for p in PERSONAGENS:
        cursor.execute('''
            INSERT OR REPLACE INTO personagens_secao 
            (uuid, nome, classe, ancestralidade, antecedente, nivel, 
             hp, pv, ee, forca, agilidade, vontade, carisma, 
             inteligencia, sabedoria, grupo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (p['uuid'], p['nome'], p['classe'], p['ancestralidade'], 
              p['antecedente'], p['nivel'], p['hp'], p['pv'], p['ee'],
              p['forca'], p['agilidade'], p['vontade'], p['carisma'],
              p['inteligencia'], p['sabedoria'], p['grupo']))
    
    conn.commit()
    
    # Listar registrados
    cursor.execute('SELECT nome, classe, nivel, grupo FROM personagens_secao')
    personagens = cursor.fetchall()
    
    print("\n" + "=" * 60)
    print("✅ PERSONAGENS REGISTRADOS NA API")
    print("=" * 60)
    for p in personagens:
        print(f"  {p[0]} - {p[1]} (Nível {p[2]}) - {p[3]}")
    print("=" * 60)
    print(f"📊 Total: {len(personagens)} personagens")
    print("=" * 60)
    
    conn.close()

if __name__ == '__main__':
    main()
