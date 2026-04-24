#!/usr/bin/env python3
"""
Registrar os 5 personagens do grupo "O Evangelho da Revelação" na API SQLite
"""

import sqlite3
import json
from datetime import datetime

DB_PATH = '/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db'

# Personagens criados
PERSONAGENS = [
    {
        'nome': 'Daemon Morstem',
        'uuid': '052d5c7e929891dc',
        'classe': 'Vanguarda',
        'ancestralidade': 'Humano',
        'antecedente': 'Eremita',
        'nivel': 1,
        'hp': 24,
        'pv': 12,
        'ee': 15,
        'forca': 16,
        'agilidade': 12,
        'vontade': 14,
        'carisma': 15,
        'inteligencia': 12,
        'sabedoria': 13,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'nome': 'Lyra Mãos de Prata',
        'uuid': '7bf726732517b7b5',
        'classe': 'Tecelã',
        'ancestralidade': 'Elfa',
        'antecedente': 'Acólito',
        'nivel': 1,
        'hp': 18,
        'pv': 14,
        'ee': 19,
        'forca': 10,
        'agilidade': 14,
        'vontade': 13,
        'carisma': 12,
        'inteligencia': 14,
        'sabedoria': 16,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'nome': 'Krog Quebra-Ossos',
        'uuid': '5ca03f838ab71db5',
        'classe': 'Vanguarda',
        'ancestralidade': 'Anão',
        'antecedente': 'Gladiador',
        'nivel': 1,
        'hp': 28,
        'pv': 14,
        'ee': 14,
        'forca': 18,
        'agilidade': 10,
        'vontade': 14,
        'carisma': 11,
        'inteligencia': 12,
        'sabedoria': 13,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'nome': 'Sylas Olho da Tormenta',
        'uuid': '2d5479dba3ae4394',
        'classe': 'Emissário',
        'ancestralidade': 'Umbral',
        'antecedente': 'Acólito',
        'nivel': 1,
        'hp': 20,
        'pv': 16,
        'ee': 18,
        'forca': 10,
        'agilidade': 12,
        'vontade': 16,
        'carisma': 14,
        'inteligencia': 14,
        'sabedoria': 16,
        'grupo': 'O Evangelho da Revelação'
    },
    {
        'nome': 'Thalassa Maré de Sangue',
        'uuid': '587c97dae4c7b5c8',
        'classe': 'Caçador',
        'ancestralidade': 'Feras',
        'antecedente': 'Nômade',
        'nivel': 1,
        'hp': 22,
        'pv': 13,
        'ee': 15,
        'forca': 14,
        'agilidade': 16,
        'vontade': 12,
        'carisma': 13,
        'inteligencia': 12,
        'sabedoria': 14,
        'grupo': 'O Evangelho da Revelação'
    }
]

def criar_tabela_personagens():
    """Cria tabela de personagens se não existir"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS personagens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            uuid TEXT UNIQUE NOT NULL,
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
    
    conn.commit()
    conn.close()

def registrar_personagem(personagem):
    """Registra um personagem no banco"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT OR REPLACE INTO personagens 
            (uuid, nome, classe, ancestralidade, antecedente, nivel, 
             hp, pv, ee, forca, agilidade, vontade, carisma, 
             inteligencia, sabedoria, grupo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            personagem['uuid'],
            personagem['nome'],
            personagem['classe'],
            personagem['ancestralidade'],
            personagem['antecedente'],
            personagem['nivel'],
            personagem['hp'],
            personagem['pv'],
            personagem['ee'],
            personagem['forca'],
            personagem['agilidade'],
            personagem['vontade'],
            personagem['carisma'],
            personagem['inteligencia'],
            personagem['sabedoria'],
            personagem['grupo']
        ))
        
        conn.commit()
        print(f"✅ {personagem['nome']} registrado com sucesso!")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao registrar {personagem['nome']}: {e}")
        return False
        
    finally:
        conn.close()

def main():
    print("=" * 60)
    print("📝 REGISTRANDO PERSONAGENS NA API")
    print("=" * 60)
    
    # Criar tabela
    criar_tabela_personagens()
    print("✅ Tabela de personagens criada/verificada")
    
    # Registrar cada personagem
    sucesso = 0
    for p in PERSONAGENS:
        if registrar_personagem(p):
            sucesso += 1
    
    print("=" * 60)
    print(f"📊 Total: {sucesso}/{len(PERSONAGENS)} personagens registrados")
    print("=" * 60)

if __name__ == '__main__':
    main()
