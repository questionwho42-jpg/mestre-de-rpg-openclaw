#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP Server - SQLite para Pandorha
Servidor Model Context Protocol para banco de dados SQLite
"""

import json
import sqlite3
import sys
from pathlib import Path

DB_PATH = "/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db"

def get_connection():
    """Obter conexão com o banco de dados"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# ============================================
# TOOLS
# ============================================

def rolar_teste(eixo: int, aplicacao: int, nivel: int, mod_extra: int = 0, 
                vantagem: str = "nenhuma", cd_alvo: int = 0) -> dict:
    """Realiza uma rolagem e salva no banco"""
    import random
    
    conn = get_connection()
    cursor = conn.cursor()
    
    # Rola d20(s)
    if vantagem == "nenhuma":
        d20_1 = random.randint(1, 20)
        d20_2 = None
    elif vantagem == "vantagem":
        d20_1 = max(random.randint(1, 20), random.randint(1, 20))
        d20_2 = min(random.randint(1, 20), random.randint(1, 20))
    else:  # desvantagem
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
    
    return {
        "roll_id": f"roll_{random.randint(100000, 999999)}",
        "d20": d20_1,
        "d20_segundo": d20_2,
        "total": total,
        "dc": cd_alvo,
        "margem": margem,
        "resultado": resultado,
        "critico": critico,
        "falha_critica": falha_critica
    }

def aplicar_dano(target_uuid: str, dano: int, tipo_dano: str, ignora_armadura: bool = False) -> dict:
    """Aplica dano a um personagem"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Obtém personagem
    cursor.execute('SELECT * FROM personagens WHERE uuid = ?', (target_uuid,))
    row = cursor.fetchone()
    
    if not row:
        conn.close()
        return {"error": "Personagem não encontrado", "uuid": target_uuid}
    
    _, _, _, _, _, _, _, _, _, hp_atual, hp_max, _, _, _, _, ca, _, _, _, _, _, _ = row
    
    # Calcula dano
    dano_final = dano
    novo_hp = max(0, hp_atual - dano_final)
    
    # Atualiza
    cursor.execute('UPDATE personagens SET hp_atual = ? WHERE uuid = ?', (novo_hp, target_uuid))
    conn.commit()
    conn.close()
    
    return {
        "uuid": target_uuid,
        "dano_aplicado": dano_final,
        "hp_anterior": hp_atual,
        "hp_atual": novo_hp,
        "hp_max": hp_max,
        "estado": "A 0 HP: Aguarda Teste de Morte" if novo_hp == 0 else "Estável"
    }

def get_personagem(uuid: str) -> dict:
    """Obtém dados de um personagem"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM personagens WHERE uuid = ?', (uuid,))
    row = cursor.fetchone()
    
    if not row:
        conn.close()
        return {"error": "Personagem não encontrado"}
    
    # Converte para dict
    cols = [description[0] for description in cursor.description]
    personagem = dict(zip(cols, row))
    
    conn.close()
    return personagem

def criar_personagem(nome: str, nivel: int, eixos: dict, aplicacoes: dict, classe_bonus_hp: int = 0) -> dict:
    """Cria um novo personagem"""
    import random
    import hashlib
    
    conn = get_connection()
    cursor = conn.cursor()
    
    fisico = eixos.get("fisico", 1)
    mental = eixos.get("mental", 1)
    social = eixos.get("social", 1)
    conflito = aplicacoes.get("conflito", 1)
    interacao = aplicacoes.get("interacao", 1)
    resistencia = aplicacoes.get("resistencia", 1)
    
    hp_max = 10 + fisico + resistencia + classe_bonus_hp
    ca = 10 + nivel + fisico + conflito
    ee_max = mental + 1
    slots_max = (fisico + resistencia) + 6
    
    uuid = hashlib.sha256(f"{nome}{random.randint(100000, 999999)}".encode()).hexdigest()[:16]
    
    cursor.execute('''
        INSERT INTO personagens (uuid, nome, nivel, fisico, mental, social, conflito, interacao, resistencia,
                                hp_atual, hp_max, ee_atual, ee_max, pv_atual, pv_max, ca, slots_max, slots_ocupados, ouro, fama, infamia, criado_em)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
    ''', (
        uuid, nome, nivel, fisico, mental, social, conflito, interacao, resistencia,
        hp_max, hp_max, ee_max, ee_max, 3, 3, ca, slots_max, 0, 0, 0, 0
    ))
    conn.commit()
    conn.close()
    
    return {
        "uuid": uuid,
        "nome": nome,
        "nivel": nivel,
        "hp_max": hp_max,
        "ca": ca,
        "slots_max": slots_max,
        "ee_max": ee_max,
        "sucesso": True
    }

# ============================================
# MCP HANDLER
# ============================================

def handle_request(request: dict) -> dict:
    """Processa um request MCP"""
    method = request.get("method", "")
    params = request.get("params", {})
    
    if method == "tools/call":
        tool_name = params.get("name", "")
        arguments = params.get("arguments", {})
        
        if tool_name == "rolar_teste":
            return {
                "result": rolar_teste(
                    eixo=arguments.get("eixo_val", 1),
                    aplicacao=arguments.get("aplicacao_val", 1),
                    nivel=arguments.get("nivel", 1),
                    mod_extra=arguments.get("mod_extra", 0),
                    vantagem=arguments.get("vantagem", "nenhuma"),
                    cd_alvo=arguments.get("cd_alvo", 0)
                )
            }
        elif tool_name == "aplicar_dano":
            return {
                "result": aplicar_dano(
                    target_uuid=arguments.get("target_uuid", ""),
                    dano=arguments.get("dano_bruto", 0),
                    tipo_dano=arguments.get("tipo_dano", "Cortante"),
                    ignora_armadura=arguments.get("ignora_armadura", False)
                )
            }
        elif tool_name == "get_personagem":
            return {"result": get_personagem(arguments.get("uuid", ""))}
        elif tool_name == "criar_personagem":
            return {"result": criar_personagem(
                nome=arguments.get("nome", "Sem Nome"),
                nivel=arguments.get("nivel", 1),
                eixos=arguments.get("eixos", {}),
                aplicacoes=arguments.get("aplicacoes", {}),
                classe_bonus_hp=arguments.get("classe_bonus_hp", 0)
            )}
        else:
            return {"error": f"Tool não encontrado: {tool_name}"}
    
    return {"error": f"Method não suportado: {method}"}

def main():
    """Main loop do MCP"""
    print("🕷️  MCP Server SQLite - Pandorha")
    print("================================")
    
    # Inicializa banco se não existir
    conn = get_connection()
    conn.close()
    
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            
            request = json.loads(line)
            result = handle_request(request)
            
            response = {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "result": result
            }
            
            print(json.dumps(response))
            sys.stdout.flush()
            
        except json.JSONDecodeError:
            continue
        except Exception as e:
            response = {
                "jsonrpc": "2.0",
                "id": request.get("id") if 'request' in locals() else None,
                "error": {"code": -32000, "message": str(e)}
            }
            print(json.dumps(response))
            sys.stdout.flush()

if __name__ == "__main__":
    main()
