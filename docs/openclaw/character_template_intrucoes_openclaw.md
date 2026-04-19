🛠️ Instruções de Injeção (Python / OpenClaw)
Para que o seu Mestre interaja com esta ficha no SQLite, utilize o seguinte padrão lógico no seu script de automação:

import json
import sqlite3

def calcular_totais(ficha_json): # Regra dos 6/6 e Caps de Tier
for eixo in ficha_json['estatisticas']['eixos']:
data = ficha_json['estatisticas']['eixos'][eixo]
data['total'] = data['base'] + data['racial'] + data['item']

    # Automação de Carga
    ficha_json['logistica']['slots']['max'] = (
        ficha_json['estatisticas']['eixos']['fisico']['total'] +
        ficha_json['estatisticas']['aplicacoes']['resistencia']['total'] + 6
    )

    if ficha_json['logistica']['slots']['ocupados'] > ficha_json['logistica']['slots']['max']:
        # Injeta a condição técnico-narrativa
        if "Imobilizado" not in [c['tipo'] for c in ficha_json['condicoes_e_traumas']['condicoes']]:
             ficha_json['condicoes_e_traumas']['condicoes'].append({"tipo": "Imobilizado", "turnos": -1})

    return ficha_json

# Gatilho de Morte Definitiva (Hard Delete)

def executar_epitafio(db_cursor, character_uuid):
db_cursor.execute("DELETE FROM personagens WHERE uuid = ?", (character_uuid,))
return "Ficha pulverizada. Iniciando Elegia do Andarilho."
