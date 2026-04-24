#!/usr/bin/env python3
"""
Sistema de Logs de Sessão para Pandorha RPG
"""

import os
import json
from datetime import datetime

LOGS_DIR = '/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/logs'

def garantir_diretorio():
    """Cria diretório de logs se não existir"""
    os.makedirs(LOGS_DIR, exist_ok=True)

def criar_log_sessao(sessao_data):
    """Cria arquivo de log para uma sessão"""
    garantir_diretorio()
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"sessao_{timestamp}.json"
    filepath = os.path.join(LOGS_DIR, filename)
    
    sessao_data['timestamp'] = datetime.now().isoformat()
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(sessao_data, f, indent=2, ensure_ascii=False)
    
    return filename

def adicionar_evento_log(filename, evento):
    """Adiciona evento ao log existente"""
    filepath = os.path.join(LOGS_DIR, filename)
    
    if not os.path.exists(filepath):
        return False
    
    with open(filepath, 'r', encoding='utf-8') as f:
        sessao_data = json.load(f)
    
    evento['timestamp'] = datetime.now().isoformat()
    sessao_data['eventos'].append(evento)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(sessao_data, f, indent=2, ensure_ascii=False)
    
    return True

def listar_logs():
    """Lista todos os logs de sessão"""
    garantir_diretorio()
    
    logs = []
    for f in os.listdir(LOGS_DIR):
        if f.endswith('.json'):
            logs.append(f)
    
    return sorted(logs, reverse=True)

def main():
    print("=" * 60)
    print("📝 SISTEMA DE LOGS DE SESSÃO - PANDORHA RPG")
    print("=" * 60)
    
    # Criar log de exemplo
    sessao_exemplo = {
        'sessao': 'Sessão 1',
        'titulo': 'O Chamado',
        'data': '2026-04-20',
        'local': 'Oásis da Sombra',
        'personagens': [
            'Daemon Morstem',
            'Lyra Mãos de Prata',
            'Krog Quebra-Ossos',
            'Sylas Olho da Tormenta',
            'Thalassa Maré de Sangue'
        ],
        'eventos': [
            {
                'tipo': 'inicio',
                'descricao': 'Sessão iniciada',
                'tempo': '00:00'
            },
            {
                'tipo': 'cena',
                'descricao': 'Chegada ao Oásis da Sombra',
                'tempo': '00:05'
            },
            {
                'tipo': 'npc',
                'descricao': 'Encontro com Kaelen, o Guardião',
                'tempo': '00:10'
            },
            {
                'tipo': 'visao',
                'descricao': 'Daemon tem visão da Quarta Parede',
                'tempo': '00:15'
            },
            {
                'tipo': 'combate',
                'descricao': 'Ataque de Bestas do Éter',
                'tempo': '00:25'
            }
        ],
        'recompensas': [
            'Reconhecimento das Tribos',
            'Amuleto de Kaelen',
            'Pista sobre o Templo Éter'
        ]
    }
    
    filename = criar_log_sessao(sessao_exemplo)
    print(f"\n✅ Log criado: {filename}")
    
    # Listar logs
    logs = listar_logs()
    print(f"\n📁 Total de logs: {len(logs)}")
    for log in logs[:5]:
        print(f"  - {log}")
    
    print("=" * 60)

if __name__ == '__main__':
    main()
