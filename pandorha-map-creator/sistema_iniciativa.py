#!/usr/bin/env python3
"""
Sistema de Iniciativa para Pandorha RPG
"""

import random
import json

class SistemaIniciativa:
    def __init__(self):
        self.turnos = []
    
    def adicionar_participante(self, nome, agilidade, bonus=0):
        """Adiciona participante à ordem de turno"""
        roll = random.randint(1, 20) + agilidade + bonus
        self.turnos.append({
            'nome': nome,
            'agilidade': agilidade,
            'bonus': bonus,
            'roll': roll,
            'total': roll
        })
    
    def ordenar_turnos(self):
        """Ordena turnos do maior para o menor"""
        self.turnos.sort(key=lambda x: x['total'], reverse=True)
    
    def mostrar_ordem(self):
        """Mostra ordem de turno"""
        print("\n" + "=" * 60)
        print("🎲 ORDEM DE INICIATIVA")
        print("=" * 60)
        for i, turno in enumerate(self.turnos, 1):
            print(f"{i}. {turno['nome']} - {turno['total']} (d20: {turno['roll']} + {turno['agilidade']} + {turno['bonus']})")
        print("=" * 60 + "\n")
    
    def resetar(self):
        """Reseta a ordem de turno"""
        self.turnos = []

def main():
    print("=" * 60)
    print("🎲 SISTEMA DE INICIATIVA - PANDORHA RPG")
    print("=" * 60)
    
    sistema = SistemaIniciativa()
    
    # Adicionar participantes
    participantes = [
        ('Daemon Morstem', 12, 0),
        ('Lyra Mãos de Prata', 14, 0),
        ('Krog Quebra-Ossos', 10, 0),
        ('Sylas Olho da Tormenta', 12, 0),
        ('Thalassa Maré de Sangue', 16, 0),
        ('Besta do Éter', 14, 0),
        ('Besta Alfa', 12, 2)
    ]
    
    print("\n📊 Rolando iniciativa para:")
    for nome, agilidade, bonus in participantes:
        sistema.adicionar_participante(nome, agilidade, bonus)
        print(f"  - {nome} (Agilidade: {agilidade})")
    
    sistema.ordenar_turnos()
    sistema.mostrar_ordem()
    
    # Mostrar quem vai primeiro
    print(f"🥇 PRIMEIRO TURNO: {sistema.turnos[0]['nome']}")
    print("=" * 60)

if __name__ == '__main__':
    main()
