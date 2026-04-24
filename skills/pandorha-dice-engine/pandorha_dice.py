#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SKILL_PANDORHA_DICE - O Código do Destino
Motor matemático, árbitro de física e gestor temporal de recursos.
Regra dos 6/6 - Validação Atômica
"""

import random
import json
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum
import sqlite3
import hashlib

# ============================================================================
# CONFIGURAÇÕES GLOBAIS
# ============================================================================

@dataclass
class Config:
    """Configurações do Motor Pandorha"""
    version: str = "2.5-PANDORHA"
    context_limit: float = 0.85
    max_retries: int = 3
    critical_margin: int = 10
    death_threshold: int = 3
    tier_caps: Dict[int, int] = field(default_factory=lambda: {
        1: 4, 2: 6, 3: 8, 4: 10
    })

CONFIG = Config()

# ============================================================================
# CLASSES DE DADOS
# ============================================================================

class RollResult(Enum):
    """Tipos de resultado de rolagem"""
    CRITICAL_SUCCESS = "sucesso_critico"
    SUCCESS = "sucesso"
    SUCCESS_WITH_COST = "sucesso_com_custo"
    FAILURE = "falha"
    CRITICAL_FAILURE = "falha_critica"

@dataclass
class RollOutcome:
    """Resultado estruturado de rolagem"""
    roll_id: str
    timestamp: str
    eixo: int
    aplicacao: int
    nivel: int
    mod_extra: int
    vantagem: str
    d20_rolado: int
    d20_segundo: Optional[int] = None
    total: int = 0
    dc_alvo: int = 0
    resultado: RollResult = RollResult.SUCCESS
    margem: int = 0
    dano_bruto: Optional[int] = None
    dano_final: Optional[int] = None
    condicoes: List[str] = field(default_factory=list)
    critico: bool = False
    falha_critica: bool = False
    sucesso_com_custo: bool = False
    custo_sugerido: Optional[str] = None
    log: str = ""

# ============================================================================
# MOTOR DE ROLAGEM
# ============================================================================

class DiceEngine:
    """Motor principal de rolagens Pandorha"""
    
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self._init_db()
        self.roll_history: List[RollOutcome] = []
    
    def _init_db(self):
        """Inicializa banco de dados SQLite"""
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS rolls (
                id TEXT PRIMARY KEY,
                timestamp TEXT,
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
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS characters (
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
                infamia INTEGER
            )
        ''')
        self.conn.commit()
    
    def _generate_roll_id(self) -> str:
        """Gera ID único para rolagem"""
        timestamp = datetime.now().isoformat()
        random_seed = random.randint(0, 999999)
        return hashlib.sha256(f"{timestamp}{random_seed}".encode()).hexdigest()[:16]
    
    def rolar_d20(self, vantagem: str = "nenhuma") -> Tuple[int, Optional[int]]:
        """
        Rola d20 com suporte a vantagem/desvantagem
        
        Args:
            vantagem: "nenhuma", "vantagem" ou "desvantagem"
        
        Returns:
            Tuple (d20_principal, d20_secundario ou None)
        """
        if vantagem == "nenhuma":
            return random.randint(1, 20), None
        elif vantagem == "vantagem":
            d1 = random.randint(1, 20)
            d2 = random.randint(1, 20)
            return max(d1, d2), min(d1, d2)
        elif vantagem == "desvantagem":
            d1 = random.randint(1, 20)
            d2 = random.randint(1, 20)
            return min(d1, d2), max(d1, d2)
        else:
            raise ValueError(f"Vantagem inválida: {vantagem}")
    
    def rolar_teste_global(self, 
                          eixo_val: int, 
                          aplicacao_val: int, 
                          nivel: int,
                          mod_extra: int = 0,
                          vantagem: str = "nenhuma",
                          cd_alvo: int = 0) -> RollOutcome:
        """
        Realiza teste global usando Regra 6/6
        
        Fórmula: d20 + Eixo + Aplicação + Nível + ModExtra
        
        Args:
            eixo_val: Valor do Eixo (Físico, Mental ou Social) 1-4+
            aplicacao_val: Valor da Aplicação (Conflito, Interação ou Resistência)
            nivel: Nível Global do personagem
            mod_extra: Modificadores situacionais
            vantagem: "nenhuma", "vantagem" ou "desvantagem"
            cd_alvo: Classe de Dificuldade (0 = apenas retorna valor rolado)
        
        Returns:
            RollOutcome com resultado estruturado
        """
        roll_id = self._generate_roll_id()
        
        # Rola d20(s)
        d20_principal, d20_secundario = self.rolar_d20(vantagem)
        
        # Calcula total
        total = d20_principal + eixo_val + aplicacao_val + nivel + mod_extra
        
        # Determina resultado
        critico = False
        falha_critica = False
        sucesso_com_custo = False
        resultado = RollResult.SUCCESS
        margem = total - cd_alvo if cd_alvo > 0 else 0
        custo_sugerido = None
        
        # Verifica crítico natural ou margem +10
        if d20_principal == 20 or margem >= CONFIG.critical_margin:
            critico = True
            resultado = RollResult.CRITICAL_SUCCESS
            margem = max(margem, 10)
        # Verifica falha crítica (1 natural ou margem -5)
        elif d20_principal == 1 or margem <= -5:
            falha_critica = True
            resultado = RollResult.CRITICAL_FAILURE
            custo_sugerido = "1 ponto de Durabilidade da arma"
        # Sucesso com custo (-1 a -4)
        elif -4 <= margem <= -1:
            sucesso_com_custo = True
            resultado = RollResult.SUCCESS_WITH_COST
            custo_sugerido = "Queima 1 PV para +2 ou perde 1 slot de inventário"
        elif total < cd_alvo:
            resultado = RollResult.FAILURE
            margem = total - cd_alvo
        
        # Cria outcome
        outcome = RollOutcome(
            roll_id=roll_id,
            timestamp=datetime.now().isoformat(),
            eixo=eixo_val,
            aplicacao=aplicacao_val,
            nivel=nivel,
            mod_extra=mod_extra,
            vantagem=vantagem,
            d20_rolado=d20_principal,
            d20_segundo=d20_secundario,
            total=total,
            dc_alvo=cd_alvo,
            resultado=resultado,
            margem=margem,
            critico=critico,
            falha_critica=falha_critica,
            sucesso_com_custo=sucesso_com_custo,
            custo_sugerido=custo_sugerido
        )
        
        # Salva no banco
        self._salvar_rolagem(outcome)
        self.roll_history.append(outcome)
        
        return outcome
    
    def _salvar_rolagem(self, outcome: RollOutcome):
        """Salva rolagem no SQLite"""
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO rolls VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            outcome.roll_id,
            outcome.timestamp,
            outcome.eixo,
            outcome.aplicacao,
            outcome.nivel,
            outcome.mod_extra,
            outcome.vantagem,
            outcome.d20_rolado,
            outcome.d20_segundo,
            outcome.total,
            outcome.dc_alvo,
            outcome.resultado.value,
            outcome.margem,
            1 if outcome.critico else 0,
            1 if outcome.falha_critica else 0
        ))
        self.conn.commit()
    
    def aplicar_dano(self, 
                    target_uuid: str, 
                    dano_bruto: int, 
                    tipo_dano: str,
                    ignora_armadura: bool = False,
                    condicoes: List[str] = None) -> Dict[str, Any]:
        """
        Aplica dano a alvo no banco de dados
        
        Args:
            target_uuid: UUID do alvo
            dano_bruto: Dano total antes de mitigações
            tipo_dano: Tipo de dano (Cortante, Fogo, etc.)
            ignora_armadura: Se True, ignora CA
            condicoes: Condições a aplicar
        
        Returns:
            Dict com resultado da aplicação
        """
        cursor = self.conn.cursor()
        
        # Obtém alvo
        cursor.execute('SELECT * FROM characters WHERE uuid = ?', (target_uuid,))
        row = cursor.fetchone()
        
        if not row:
            return {"error": "Alvo não encontrado", "uuid": target_uuid}
        
        _, nome, nivel, fisico, mental, social, conflito, interacao, resistencia, \
        hp_atual, hp_max, ee_atual, ee_max, pv_atual, pv_max, ca, slots_max, slots_ocupados, \
        ouro, fama, infamia = row
        
        # Calcula CA se não estiver ignorando
        ca_alvo = ca if ignora_armadura else ca
        
        # Verifica resistência/vulnerabilidade (simplificado)
        resistencias = {"Cortante": 0.5, "Perfurante": 0.75, "Trombante": 1.0,
                       "Fogo": 0.8, "Frio": 0.8, "Elétrico": 0.9, "Necrótico": 1.0}
        multiplicador = resistencias.get(tipo_dano, 1.0)
        
        # Aplica dano
        dano_final = int(dano_bruto * multiplicador)
        novo_hp = max(0, hp_atual - dano_final)
        
        # Atualiza banco
        cursor.execute('''
            UPDATE characters SET hp_atual = ?, ca = ? WHERE uuid = ?
        ''', (novo_hp, ca_alvo, target_uuid))
        
        # Verifica estado de morte
        estado = "Estável"
        if novo_hp == 0:
            estado = "A 0 HP: Aguarda Teste de Morte"
        
        self.conn.commit()
        
        return {
            "uuid": target_uuid,
            "nome": nome,
            "dano_bruto": dano_bruto,
            "dano_final": dano_final,
            "tipo_dano": tipo_dano,
            "hp_anterior": hp_atual,
            "hp_atual": novo_hp,
            "hp_max": hp_max,
            "estado": estado,
            "condicoes_aplicadas": condicoes or []
        }
    
    def iniciar_combate(self, 
                       pcs: List[str], 
                       npcs: List[str],
                       emboscada: bool = False) -> Dict[str, Any]:
        """
        Inicia combate e calcula ordem de iniciativa
        
        Args:
            pcs: Lista de UUIDs dos PCs
            npcs: Lista de UUIDs dos NPCs
            emboscada: Se True, aplica condição SURPRESO
        
        Returns:
            Dict com ordem de iniciativa e condições
        """
        cursor = self.conn.cursor()
        iniciativa_list = []
        
        # Rola iniciativa para todos
        for uuid in pcs + npcs:
            cursor.execute('SELECT * FROM characters WHERE uuid = ?', (uuid,))
            row = cursor.fetchone()
            
            if row:
                _, _, nivel, fisico, mental, social, conflito, interacao, resistencia, \
                hp_atual, hp_max, ee_atual, ee_max, pv_atual, pv_max, ca, _, _, _, _, _, _ = row
                
                # Iniciativa = Mental + Interação (simplificado)
                iniciativa = random.randint(1, 20) + mental + interacao + nivel
                
                # Verifica se é PC ou NPC
                is_pc = uuid in pcs
                
                # Aplica surpresa se emboscada
                surpreso = emboscada and is_pc
                
                iniciativa_list.append({
                    "uuid": uuid,
                    "iniciativa": iniciativa,
                    "is_pc": is_pc,
                    "surpreso": surpreso
                })
        
        # Ordena por iniciativa (maior primeiro)
        iniciativa_list.sort(key=lambda x: x["iniciativa"], reverse=True)
        
        return {
            "ordem_iniciativa": iniciativa_list,
            "emboscada": emboscada,
            "total_participantes": len(iniciativa_list)
        }
    
    def resetar_turno(self, grupo_id: str) -> Dict[str, Any]:
        """
        Reseta ações para novo turno
        
        Args:
            grupo_id: ID do grupo
        
        Returns:
            Dict com status do reset
        """
        # Em implementação completa, resetaria ações no banco
        return {
            "grupo_id": grupo_id,
            "acoes_resetadas": True,
            "acoes_restantes": 3,
            "acao_bonus_restante": 1
        }
    
    def calcular_criacao_personagem(self,
                                   nome: str,
                                   nivel: int,
                                   eixos: Dict[str, int],
                                   aplicacoes: Dict[str, int],
                                   classe_bonus_hp: int = 0) -> Dict[str, Any]:
        """
        Calcula ficha de personagem baseada na Regra 6/6
        
        Args:
            nome: Nome do personagem
            nivel: Nível (1-20)
            eixos: Dict com fisico, mental, social
            aplicacoes: Dict com conflito, interacao, resistencia
            classe_bonus_hp: Bônus de HP da classe
        
        Returns:
            Dict com ficha completa
        """
        fisico = eixos.get("fisico", 1)
        mental = eixos.get("mental", 1)
        social = eixos.get("social", 1)
        conflito = aplicacoes.get("conflito", 1)
        interacao = aplicacoes.get("interacao", 1)
        resistencia = aplicacoes.get("resistencia", 1)
        
        # Regras 6/6
        hp_max = 10 + fisico + resistencia + classe_bonus_hp
        ca = 10 + nivel + fisico + conflito
        slots_carga = (fisico + resistencia) + 6
        ee_max = mental + 1
        
        uuid = hashlib.sha256(f"{nome}{datetime.now().isoformat()}".encode()).hexdigest()[:16]
        
        return {
            "uuid": uuid,
            "nome": nome,
            "nivel": nivel,
            "eixos": {
                "fisico": fisico,
                "mental": mental,
                "social": social
            },
            "aplicacoes": {
                "conflito": conflito,
                "interacao": interacao,
                "resistencia": resistencia
            },
            "recursos": {
                "hp": {"atual": hp_max, "max": hp_max},
                "ee": {"atual": ee_max, "max": ee_max},
                "pv": {"atual": 3, "max": 3},
                "ca": ca,
                "slots_max": slots_carga,
                "slots_ocupados": 0,
                "ouro": 0
            },
            "condicoes": {
                "lento": False,
                "imobilizado": False,
                "agonia": False
            }
        }
    
    def verificar_cap_tier(self, 
                          modificador: int, 
                          tier: int,
                          artefato_sintonizado: bool = False) -> Tuple[bool, str]:
        """
        Verifica se modificador excede o cap do Tier
        
        Args:
            modificador: Valor do modificador
            tier: Tier atual (1-4)
            artefato_sintonizado: Se True, ignora cap
        
        Returns:
            Tuple (excedeu_cap, mensagem)
        """
        if artefato_sintonizado:
            return False, "Artefato Sintonizado - Cap ignorado"
        
        cap = CONFIG.tier_caps.get(tier, 4)
        if modificador > cap:
            return True, f"Alerta: Modificador {modificador} excede cap do Tier {tier} ({cap})"
        
        return False, "Dentro do cap"
    
    def fechar_conexao(self):
        """Fecha conexão com banco de dados"""
        self.conn.close()


# ============================================================================
# INTERFACE PRINCIPAL (FUNCTION CALLING)
# ============================================================================

def rolar_teste_global(eixo_val: int, 
                      aplicacao_val: int, 
                      nivel: int,
                      mod_extra: int = 0,
                      vantagem: str = "nenhuma",
                      cd_alvo: int = 0) -> Dict[str, Any]:
    """
    Função principal para rolagens - interface para LLM
    
    Returns:
        Dict serializável com resultado
    """
    engine = DiceEngine()
    try:
        outcome = engine.rolar_teste_global(
            eixo_val=eixo_val,
            aplicacao_val=aplicacao_val,
            nivel=nivel,
            mod_extra=mod_extra,
            vantagem=vantagem,
            cd_alvo=cd_alvo
        )
        
        return {
            "roll_id": outcome.roll_id,
            "timestamp": outcome.timestamp,
            "eixo": outcome.eixo,
            "aplicacao": outcome.aplicacao,
            "nivel": outcome.nivel,
            "mod_extra": outcome.mod_extra,
            "vantagem": outcome.vantagem,
            "d20_rolado": outcome.d20_rolado,
            "d20_segundo": outcome.d20_segundo,
            "total": outcome.total,
            "dc_alvo": outcome.dc_alvo,
            "margem": outcome.margem,
            "resultado": outcome.resultado.value,
            "critico": outcome.critico,
            "falha_critica": outcome.falha_critica,
            "sucesso_com_custo": outcome.sucesso_com_custo,
            "custo_sugerido": outcome.custo_sugerido,
            "log": f"Rolagem {outcome.roll_id}: {outcome.total} vs DC {outcome.dc_alvo} = {outcome.resultado.value}"
        }
    finally:
        engine.fechar_conexao()


def aplicar_dano_e_condicao(target_uuid: str, 
                           dano_bruto: int, 
                           tipo_dano: str,
                           ignora_armadura: bool = False,
                           condicoes: List[str] = None) -> Dict[str, Any]:
    """
    Aplica dano a alvo
    
    Returns:
        Dict com resultado da aplicação
    """
    engine = DiceEngine()
    try:
        resultado = engine.aplicar_dano(
            target_uuid=target_uuid,
            dano_bruto=dano_bruto,
            tipo_dano=tipo_dano,
            ignora_armadura=ignora_armadura,
            condicoes=condicoes or []
        )
        return resultado
    finally:
        engine.fechar_conexao()


def iniciar_combate_api(pcs: List[str], 
                       npcs: List[str],
                       emboscada: bool = False) -> Dict[str, Any]:
    """
    Inicia combate
    
    Returns:
        Dict com ordem de iniciativa
    """
    engine = DiceEngine()
    try:
        resultado = engine.iniciar_combate(pcs, npcs, emboscada)
        return resultado
    finally:
        engine.fechar_conexao()


def calcular_ficha_personagem(nome: str,
                             nivel: int,
                             eixos: Dict[str, int],
                             aplicacoes: Dict[str, int],
                             classe_bonus_hp: int = 0) -> Dict[str, Any]:
    """
    Calcula ficha de personagem
    
    Returns:
        Dict com ficha completa
    """
    engine = DiceEngine()
    try:
        ficha = engine.calcular_criacao_personagem(
            nome=nome,
            nivel=nivel,
            eixos=eixos,
            aplicacoes=aplicacoes,
            classe_bonus_hp=classe_bonus_hp
        )
        return ficha
    finally:
        engine.fechar_conexao()


# ============================================================================
# EXECUÇÃO PRINCIPAL
# ============================================================================

if __name__ == "__main__":
    # Teste básico
    engine = DiceEngine()
    
    # Teste de rolagem
    resultado = engine.rolar_teste_global(
        eixo_val=3,
        aplicacao_val=2,
        nivel=1,
        mod_extra=0,
        vantagem="nenhuma",
        cd_alvo=14
    )
    
    print(f"Rolagem: {resultado.roll_id}")
    print(f"D20: {resultado.d20_rolado}")
    print(f"Total: {resultado.total}")
    print(f"DC: {resultado.dc_alvo}")
    print(f"Margem: {resultado.margem}")
    print(f"Resultado: {resultado.resultado.value}")
    print(f"Crítico: {resultado.critico}")
    
    engine.fechar_conexao()
