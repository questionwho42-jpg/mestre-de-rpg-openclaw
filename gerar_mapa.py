#!/usr/bin/env python3
"""
Gerador de Mapa Pandorha - 50 Hexágonos
Cria uma imagem PNG do mapa dos 50 hexágonos de Almar
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from matplotlib.collections import PatchCollection
from matplotlib.colors import LinearSegmentedColormap

# Configurar figura
fig, ax = plt.subplots(figsize=(20, 12), dpi=150)
fig.patch.set_facecolor('#F5E6D3')  # Cor de pergaminho

# Cores dos terrenos
CORES = {
    'oasis': '#5D9B5D',      # Verde oásis
    'templo': '#C9A66B',     # Dourado ruína
    'fortaleza': '#8B7355',  # Marrom fortaleza
    'campo': '#B8B858',      # Amarelo campo batalha
    'cidade': '#6B8E9B',     # Azul cidade submersa
    'necropole': '#4A4A4A',  # Cinza necrópole
    'rios': '#4A90C9',       # Azul rios
    'savana': '#D2B48C',     # Bege savana
}

# Criar grid de hexágonos
def criar_hexagono(x, y, tamanho=0.4):
    """Cria um hexágono regular centrado em (x, y)"""
    angulos = np.linspace(0, 2*np.pi, 7)[:-1]
    pontos = []
    for i, ang in enumerate(angulos):
        # Offset para hexágonos "pontiagudos" no topo
        offset = np.pi/6
        px = x + tamanho * np.cos(ang + offset)
        py = y + tamanho * np.sin(ang + offset)
        pontos.append((px, py))
    return patches.Polygon(pontos, closed=True)

# Mapear hexágonos para zonas
def get_zona(hex_num):
    """Retorna a zona e cor para cada hexágono (1-50)"""
    if hex_num == 25:
        return 'oasis', CORES['oasis'], '★ OÁSIS ★'
    elif 1 <= hex_num <= 10:
        return 'templo', CORES['templo'], 'TEMPLO'
    elif 11 <= hex_num <= 20:
        return 'fortaleza', CORES['fortaleza'], 'FORTALEZA'
    elif 21 <= hex_num <= 30:
        if 26 <= hex_num <= 30:
            return 'rios', CORES['rios'], 'RIOS'
        return 'campo', CORES['campo'], 'CAMPO'
    elif 31 <= hex_num <= 40:
        return 'cidade', CORES['cidade'], 'CIDADE'
    elif 41 <= hex_num <= 50:
        return 'necropole', CORES['necropole'], 'NECRÓPOLE'
    else:
        return 'savana', CORES['savana'], ''

# Criar grid 5x10
hexagonos = []
cores = []
labels = []
posicoes = []

for row in range(5):
    for col in range(10):
        hex_num = row * 10 + col + 1
        # Offset alternado para cada linha (padrão hex)
        x = col * 0.85 + 0.5
        y = row * 0.75 + 0.5
        zona, cor, label = get_zona(hex_num)
        hexagonos.append(criar_hexagono(x, y))
        cores.append(cor)
        labels.append(f'{hex_num:02d}')
        posicoes.append((x, y))

# Adicionar hexágonos ao plot
collection = PatchCollection(hexagonos, edgecolors='#333333', linewidths=0.5)
collection.set_facecolor(cores)
ax.add_collection(collection)

# Adicionar números nos hexágonos
for i, (x, y) in enumerate(posicoes):
    ax.text(x, y, labels[i], ha='center', va='center', 
            fontsize=7, fontweight='bold', color='#222222')

# Adicionar legenda
legenda_texto = """
╔═══════════════════════════════════════════════════════╗
║     🗺️ ALMAR - O EVANGELHO DA REVELAÇÃO 🗺️           ║
║     Mapa dos 50 Hexágonos - Pandorha RPG              ║
╠═══════════════════════════════════════════════════════╣
║  🏛️ TEMPLO (01-10)     Norte - Ruínas do Templo Éter ║
║  🏰 FORTALEZA (11-20)  NE - Fortaleza Antiga          ║
║  ⚔️ CAMPO (21-25)      Leste - Campo de Batalha       ║
║  🌊 RIOS (26-30)       Centro-Sul - Rios do Céu       ║
║  🌊 CIDADE (31-40)     Sul - Cidade Submersa          ║
║  💀 NECRÓPOLE (41-50)  SO - Necrópole e Montanhas     ║
║  ★ OÁSIS (25)          Centro - Ponto de Partida      ║
╚═══════════════════════════════════════════════════════╝
"""

# Adicionar título
ax.text(4.5, 5.5, 'ALMAR - O EVANGELHO DA REVELAÇÃO', 
        ha='center', va='center', fontsize=16, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='#8B7355', alpha=0.8))

ax.text(4.5, 4.8, 'Mapa dos 50 Hexágonos - Pandorha RPG', 
        ha='center', va='center', fontsize=11,
        bbox=dict(boxstyle='round', facecolor='#C9A66B', alpha=0.6))

# Configurar limites
ax.set_xlim(0, 9)
ax.set_ylim(0, 5.5)
ax.set_aspect('equal')
ax.axis('off')

# Salvar imagem
plt.savefig('/mnt/data/openclaw/workspace/.openclaw/workspace/mapa_50_hexagonos.png', 
            dpi=150, bbox_inches='tight', 
            facecolor='#F5E6D3', edgecolor='none')

print("✅ Mapa gerado com sucesso!")
print("📁 Arquivo: /mnt/data/openclaw/workspace/.openclaw/workspace/mapa_50_hexagonos.png")
