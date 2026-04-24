#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup Script - Pandorha OpenClaw System
Instala e configura todos os componentes do sistema.
"""

import os
import sys
import json
from pathlib import Path

# Configurações
WORKSPACE = Path("/mnt/data/openclaw/workspace/.openclaw/workspace")
SKILLS_DIR = WORKSPACE / "skills"
PANDORHA_DIR = WORKSPACE / "pandorha"

def create_directory(path: Path):
    """Cria diretório se não existir"""
    path.mkdir(parents=True, exist_ok=True)
    print(f"✓ Criado: {path}")

def copy_file(src: Path, dst: Path):
    """Copia arquivo"""
    if src.exists():
        content = src.read_text(encoding='utf-8')
        dst.write_text(content, encoding='utf-8')
        print(f"✓ Copiado: {src.name} -> {dst.name}")

def create_database_schema():
    """Cria schema inicial do SQLite"""
    db_path = PANDORHA_DIR / "pandorha.db"
    
    import sqlite3
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    # Tabela de Personagens
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS personagens (
            uuid TEXT PRIMARY KEY,
            nome TEXT,
            nivel INTEGER,
            fisico INTEGER,
            mental INTEGER,
            social INTEGER,
            conflito INTEGER,
            interacao INTEGER,
            resistencia INTEGER,
            hp_atual INTEGER,
            hp_max INTEGER,
            ee_atual INTEGER,
            ee_max INTEGER,
            pv_atual INTEGER,
            pv_max INTEGER,
            ca INTEGER,
            slots_max INTEGER,
            slots_ocupados INTEGER,
            ouro INTEGER,
            fama INTEGER,
            infamia INTEGER,
            criado_em TEXT
        )
    ''')
    
    # Tabela de Rolagens
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS rolagens (
            id TEXT PRIMARY KEY,
            timestamp TEXT,
            personagem_uuid TEXT,
            eixo INTEGER,
            aplicacao INTEGER,
            nivel INTEGER,
            mod_extra INTEGER,
            vantagem TEXT,
            d20_1 INTEGER,
            d20_2 INTEGER,
            total INTEGER,
            dc INTEGER,
            resultado TEXT,
            margem INTEGER,
            critico INTEGER,
            falha_critica INTEGER
        )
    ''')
    
    # Tabela de Encontros
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS encontros (
            id TEXT PRIMARY KEY,
            timestamp TEXT,
            hex_x INTEGER,
            hex_y INTEGER,
            tier INTEGER,
            inimigos TEXT,
            resultado TEXT,
            recompensas TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print(f"✓ Database criada: {db_path}")

def main():
    """Executa setup completo"""
    print("=" * 60)
    print("🎲 SETUP PANDORHA OPENCLAW SYSTEM")
    print("=" * 60)
    
    # 1. Cria diretórios
    print("\n[1/5] Criando diretórios...")
    create_directory(PANDORHA_DIR)
    create_directory(PANDORHA_DIR / "logs")
    create_directory(PANDORHA_DIR / "snapshots")
    create_directory(PANDORHA_DIR / "backup")
    
    # 2. Cria database
    print("\n[2/5] Criando database SQLite...")
    create_database_schema()
    
    # 3. Copia configurações
    print("\n[3/5] Configurando arquivos...")
    copy_file(
        WORKSPACE / "pandorha.json",
        PANDORHA_DIR / "config.json"
    )
    
    # 4. Valida skills
    print("\n[4/5] Validando skills...")
    skills_to_check = [
        "pandorha-orchestrator",
        "pandorha-tactical-combat",
        "pandorha-chronicle-lore",
        "pandorha-dice-engine",
        "pandorha-heartbeat",
        "pandorha-character-template",
        "pandorha-protocol"
    ]
    
    for skill in skills_to_check:
        skill_dir = SKILLS_DIR / skill
        if skill_dir.exists():
            print(f"✓ Skill pronta: {skill}")
        else:
            print(f"✗ Skill ausente: {skill}")
    
    # 5. Resumo
    print("\n[5/5] Resumo...")
    print(f"\n📁 Workspace: {WORKSPACE}")
    print(f"📁 Pandorha Dir: {PANDORHA_DIR}")
    print(f"📁 Skills Dir: {SKILLS_DIR}")
    
    # Conta skills
    skill_count = len([d for d in SKILLS_DIR.iterdir() if d.is_dir() and d.name.startswith('pandorha-')])
    print(f"🎲 Skills instaladas: {skill_count}")
    
    print("\n" + "=" * 60)
    print("✅ SETUP COMPLETADO!")
    print("=" * 60)
    print("\nPróximo passo:")
    print("1. Execute: openclaw gateway")
    print("2. Inicie uma nova campanha com: /novacamp")
    print("3. Crie seu personagem: /criarpersonagem")
    print("\nBoa sorte, Andarilho...")
    print("=" * 60)

if __name__ == "__main__":
    main()
