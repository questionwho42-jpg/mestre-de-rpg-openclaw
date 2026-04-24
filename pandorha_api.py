#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MOTOR PANDORHA - API Completa
API RESTful para o sistema Pandorha
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import hashlib
import random
from datetime import datetime
from pathlib import Path

app = Flask(__name__)
CORS(app)

DB_PATH = "/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db"

def get_db():
    """Obter conexão com o banco de dados"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# ============================================
# ROTAS DE PERSONAGEM
# ============================================

@app.route('/api/characters', methods=['POST'])
def create_character():
    """Cria um novo personagem"""
    data = request.json
    
    fisico = data.get('eixos', {}).get('fisico', 1)
    mental = data.get('eixos', {}).get('mental', 1)
    social = data.get('eixos', {}).get('social', 1)
    conflito = data.get('aplicacoes', {}).get('conflito', 1)
    interacao = data.get('aplicacoes', {}).get('interacao', 1)
    resistencia = data.get('aplicacoes', {}).get('resistencia', 1)
    
    hp_max = 10 + fisico + resistencia + data.get('classe_bonus_hp', 0)
    ca = 10 + data.get('nivel', 1) + fisico + conflito
    ee_max = mental + 1
    slots_max = (fisico + resistencia) + 6
    
    uuid = hashlib.sha256(f"{data['nome']}{random.randint(100000, 999999)}".encode()).hexdigest()[:16]
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO personagens (uuid, nome, nivel, fisico, mental, social, conflito, interacao, resistencia,
                                hp_atual, hp_max, ee_atual, ee_max, pv_atual, pv_max, ca, slots_max, slots_ocupados, ouro, fama, infamia, criado_em)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
    ''', (
        uuid, data['nome'], data.get('nivel', 1), fisico, mental, social,
        conflito, interacao, resistencia,
        hp_max, hp_max, ee_max, ee_max, 3, 3, ca, slots_max, 0, 0, 0, 0
    ))
    conn.commit()
    conn.close()
    
    return jsonify({
        "success": True,
        "character": {
            "uuid": uuid,
            "nome": data['nome'],
            "nivel": data.get('nivel', 1),
            "hp_max": hp_max,
            "ca": ca,
            "slots_max": slots_max
        }
    })

@app.route('/api/characters/<uuid>', methods=['GET'])
def get_character(uuid):
    """Obtém dados de um personagem"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM personagens WHERE uuid = ?', (uuid,))
    row = cursor.fetchone()
    
    if not row:
        return jsonify({"error": "Personagem não encontrado"}), 404
    
    conn.close()
    return jsonify(dict(row))

@app.route('/api/characters/<uuid>/damage', methods=['POST'])
def apply_damage(uuid):
    """Aplica dano a um personagem"""
    data = request.json
    dano = data.get('dano', 0)
    tipo_dano = data.get('tipo_dano', 'Cortante')
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM personagens WHERE uuid = ?', (uuid,))
    row = cursor.fetchone()
    
    if not row:
        conn.close()
        return jsonify({"error": "Personagem não encontrado"}), 404
    
    _, _, _, _, _, _, _, _, _, hp_atual, hp_max, _, _, _, _, ca, _, _, _, _, _, _, _ = row
    
    dano_final = dano
    novo_hp = max(0, hp_atual - dano_final)
    
    cursor.execute('UPDATE personagens SET hp_atual = ? WHERE uuid = ?', (novo_hp, uuid))
    conn.commit()
    conn.close()
    
    return jsonify({
        "uuid": uuid,
        "dano_aplicado": dano_final,
        "hp_anterior": hp_atual,
        "hp_atual": novo_hp,
        "estado": "A 0 HP: Aguarda Teste de Morte" if novo_hp == 0 else "Estável"
    })

# ============================================
# ROTAS DE ROLAGEM
# ============================================

@app.route('/api/roll', methods=['POST'])
def roll_test():
    """Realiza uma rolagem"""
    data = request.json
    
    eixo = data.get('eixo_val', 1)
    aplicacao = data.get('aplicacao_val', 1)
    nivel = data.get('nivel', 1)
    mod_extra = data.get('mod_extra', 0)
    vantagem = data.get('vantagem', 'nenhuma')
    cd_alvo = data.get('cd_alvo', 0)
    
    # Rola d20(s)
    if vantagem == "nenhuma":
        d20_1 = random.randint(1, 20)
        d20_2 = None
    elif vantagem == "vantagem":
        d20_1 = max(random.randint(1, 20), random.randint(1, 20))
        d20_2 = min(random.randint(1, 20), random.randint(1, 20))
    else:
        d20_1 = min(random.randint(1, 20), random.randint(1, 20))
        d20_2 = max(random.randint(1, 20), random.randint(1, 20))
    
    total = d20_1 + eixo + aplicacao + nivel + mod_extra
    margem = total - cd_alvo if cd_alvo > 0 else 0
    
    # Determina resultado
    critico = d20_1 == 20 or margem >= 10
    falha_critica = d20_1 == 1 or margem <= -5
    sucesso_com_custo = -4 <= margem <= -1
    
    if critico:
        resultado = "sucesso_critico"
    elif falha_critica:
        resultado = "falha_critica"
    elif sucesso_com_custo:
        resultado = "sucesso_com_custo"
    elif total >= cd_alvo:
        resultado = "sucesso"
    else:
        resultado = "falha"
    
    # Salva no banco
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO rolagens (id, timestamp, eixo, aplicacao, nivel, mod_extra, 
                             vantagem, d20_1, d20_2, total, dc, resultado, margem, critico, falha_critica)
        VALUES (?, datetime('now'), ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        f"roll_{random.randint(100000, 999999)}",
        eixo, aplicacao, nivel, mod_extra, vantagem,
        d20_1, d20_2, total, cd_alvo, resultado, margem,
        1 if critico else 0, 1 if falha_critica else 0
    ))
    conn.commit()
    conn.close()
    
    return jsonify({
        "roll_id": f"roll_{random.randint(100000, 999999)}",
        "d20": d20_1,
        "d20_segundo": d20_2,
        "total": total,
        "dc": cd_alvo,
        "margem": margem,
        "resultado": resultado,
        "critico": critico,
        "falha_critica": falha_critica
    })

# ============================================
# ROTAS DE COMBATE
# ============================================

@app.route('/api/combat/start', methods=['POST'])
def start_combat():
    """Inicia um combate"""
    data = request.json
    pcs = data.get('pcs', [])
    npcs = data.get('npcs', [])
    emboscada = data.get('emboscada', False)
    
    conn = get_db()
    cursor = conn.cursor()
    
    iniciativa_list = []
    
    for uuid in pcs + npcs:
        cursor.execute('SELECT * FROM personagens WHERE uuid = ?', (uuid,))
        row = cursor.fetchone()
        
        if row:
            _, _, nivel, _, mental, _, _, interacao, _, _, _, _, _, _, _, _, _, _, _, _, _, _ = row
            iniciativa = random.randint(1, 20) + mental + interacao + nivel
            is_pc = uuid in pcs
            surpreso = emboscada and is_pc
            
            iniciativa_list.append({
                "uuid": uuid,
                "iniciativa": iniciativa,
                "is_pc": is_pc,
                "surpreso": surpreso
            })
    
    # Ordena por iniciativa
    iniciativa_list.sort(key=lambda x: x["iniciativa"], reverse=True)
    
    conn.close()
    
    return jsonify({
        "ordem_iniciativa": iniciativa_list,
        "emboscada": emboscada,
        "total_participantes": len(iniciativa_list)
    })

# ============================================
# ROTAS DE EXPLORAÇÃO
# ============================================

@app.route('/api/exploration/advance', methods=['POST'])
def advance_exploration():
    """Avança turno de exploração"""
    data = request.json
    hex_x = data.get('hex_x', 0)
    hex_y = data.get('hex_y', 0)
    ritmo = data.get('ritmo', 'normal')
    papeis = data.get('papeis_ativos', {})
    
    # Calcula consumo de ração
    if ritmo == "rapido":
        racoes = 2
        navegacao_dc = 14
        vigilancia_dc = 14
    elif ritmo == "cauteloso":
        racoes = 1
        navegacao_dc = 12
        vigilancia_dc = 12
    else:  # normal
        racoes = 1
        navegacao_dc = 14
        vigilancia_dc = 14
    
    # Rola testes
    navegacao = random.randint(1, 20)
    vigilancia = random.randint(1, 20)
    
    sucesso_navegacao = navegacao + papeis.get('guia_bonus', 0) >= navegacao_dc
    sucesso_vigilancia = vigilancia + papeis.get('batedor_bonus', 0) >= vigilancia_dc
    
    # Verifica encontro
    perigo = random.randint(1, 10)
    encontro = perigo > 7 and not sucesso_vigilancia
    
    return jsonify({
        "hex": [hex_x, hex_y],
        "ritmo": ritmo,
        "racoes_consumidas": racoes,
        "navegacao": {
            "rolagem": navegacao,
            "dc": navegacao_dc,
            "sucesso": sucesso_navegacao
        },
        "vigilancia": {
            "rolagem": vigilancia,
            "dc": vigilancia_dc,
            "sucesso": sucesso_vigilancia
        },
        "encontro": encontro,
        "perigo": perigo
    })

# ============================================
# ROTAS DE DESCANSO
# ============================================

@app.route('/api/rest', methods=['POST'])
def process_rest():
    """Processa descanso"""
    data = request.json
    tipo = data.get('tipo', 'curto')  # curto ou longo
    local_seguro = data.get('local_seguro', True)
    fogueira = data.get('fogueira_ativa', True)
    patrulha = data.get('patrulha_ativa', True)
    
    # Calcula cura
    if tipo == "curto":
        hp_cura = 1
        ee_cura = 0.5
        coesao_cura = 1
    else:
        hp_cura = 0.25  # 25% do HP max
        ee_cura = 1.0
        coesao_cura = 100
    
    # Perigo do descanso
    perigo_base = 1
    if fogueira:
        perigo_base += 2
    if not patrulha:
        perigo_base += 2
    
    perigo_final = min(10, perigo_base)
    encontro = random.randint(1, 10) <= perigo_final and not local_seguro
    
    return jsonify({
        "tipo": tipo,
        "hp_recuperado": hp_cura,
        "ee_recuperado": ee_cura,
        "coesao_recuperada": coesao_cura,
        "perigo": perigo_final,
        "encontro": encontro
    })

# ============================================
# ROTAS DE BESTIÁRIO
# ============================================

@app.route('/api/bestiary', methods=['GET'])
def list_bestiary():
    """Lista criaturas"""
    tier = request.args.get('tier', type=int)
    
    # Retorna lista de criaturas (em produção, viria do ChromaDB)
    bestiary = {
        "tier_1": [
            {"nome": "Bandido Comum", "hp": 13, "ca": 12, "dano": "1d6+2"},
            {"nome": "Lobo", "hp": 11, "ca": 12, "dano": "1d6+1"},
            {"nome": "Goblin", "hp": 7, "ca": 12, "dano": "1d6"}
        ],
        "tier_2": [
            {"nome": "Ogro", "hp": 45, "ca": 14, "dano": "2d6+4"},
            {"nome": "Esqueleto", "hp": 22, "ca": 13, "dano": "1d6+2"},
            {"nome": "Mago Renegado", "hp": 30, "ca": 13, "dano": "1d6+3"}
        ],
        "tier_3": [
            {"nome": "Dragão Adulto", "hp": 150, "ca": 19, "dano": "3d8+6"},
            {"nome": "Liche", "hp": 135, "ca": 16, "dano": "2d6+5"},
            {"nome": "Golem de Pedra", "hp": 160, "ca": 19, "dano": "3d6+7"}
        ]
    }
    
    if tier:
        return jsonify({"criaturas": bestiary.get(f"tier_{tier}", [])})
    
    return jsonify(bestiary)

# ============================================
# ROTAS DE STATUS
# ============================================

@app.route('/api/status', methods=['GET'])
def get_status():
    """Retorna status do sistema"""
    return jsonify({
        "status": "operational",
        "version": "2.5-PANDORHA",
        "database": "connected",
        "skills_loaded": 37
    })

if __name__ == '__main__':
    print("🎲 API PANDORHA - Iniciando...")
    print("   http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
