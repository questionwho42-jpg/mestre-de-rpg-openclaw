#!/usr/bin/env python3
"""
Mapa Pandorha - 50 Hexágonos VISUAL
Gera um mapa colorido com hexágonos verdadeiros, ícones e legenda clara
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from matplotlib.collections import PatchCollection

# Configurar figura - MAIS GRANDES e VISÍVEIS
fig, ax = plt.subplots(figsize=(24, 14), dpi=100)
fig.patch.set_facecolor('#F5DEB3')  # Pergaminho claro

# Cores VIVAS e DISTINTAS por terreno
CORES_TERRENO = {
    'templo': '#DAA520',      # Dourado brilhante
    'fortaleza': '#8B4513',   # Marrom forte
    'campo': '#9ACD32',       # Verde amarelado
    'rios': '#4169E1',        # Azul royal
    'cidade': '#20B2AA',      # Azul turquesa
    'necropole': '#696969',   # Cinza escuro
    'oasis': '#32CD32',       # Verde limão
}

# Ícones por terreno
ICONES = {
    'templo': '🏛️',
    'fortaleza': '🏰',
    'campo': '⚔️',
    'rios': '🌊',
    'cidade': '🏛️',
    'necropole': '💀',
    'oasis': '🌴',
}

def criar_hexagono(x, y, tamanho=0.38):
    """Cria hexágono regular com pontas laterais (flat-top)"""
    angulos = np.linspace(0, 2*np.pi, 7)[:-1]
    # Rotacionar para flat-top
    offset = np.pi/6
    pontos = []
    for ang in angulos:
        px = x + tamanho * np.cos(ang + offset)
        py = y + tamanho * np.sin(ang + offset)
        pontos.append([px, py])
    return patches.Polygon(pontos, closed=True, linewidth=1.5, edgecolor='#2C2C2C')

def get_terreno(hex_num):
    """Retorna terreno, cor e ícone para cada hexágono (1-50)"""
    if hex_num == 25:
        return 'oasis', CORES_TERRENO['oasis'], '🌴\nOÁSIS'
    elif 1 <= hex_num <= 10:
        return 'templo', CORES_TERRENO['templo'], '🏛️\nTemplo'
    elif 11 <= hex_num <= 20:
        return 'fortaleza', CORES_TERRENO['fortaleza'], '🏰\nFortaleza'
    elif 21 <= hex_num <= 25:
        return 'campo', CORES_TERRENO['campo'], '⚔️\nCampo'
    elif 26 <= hex_num <= 30:
        return 'rios', CORES_TERRENO['rios'], '🌊\nRios'
    elif 31 <= hex_num <= 40:
        return 'cidade', CORES_TERRENO['cidade'], '🏛️\nCidade'
    elif 41 <= hex_num <= 50:
        return 'necropole', CORES_TERRENO['necropole'], '💀\nNecrópole'
    return 'oasis', '#FFFFFF', ''

# Criar grid 5 linhas x 10 colunas
hexagonos = []
cores = []
posicoes = []
numeros = []

# Layout: 5 fileiras, 10 colunas
# Fileira 1: Hex 01-10 (Norte - Templo)
# Fileira 2: Hex 11-20 (NE - Fortaleza)
# Fileira 3: Hex 21-30 (Leste/Centro - Campo + Rios)
# Fileira 4: Hex 31-40 (Sul - Cidade)
# Fileira 5: Hex 41-50 (SO - Necrópole)

for row in range(5):
    for col in range(10):
        hex_num = row * 10 + col + 1
        # Posicionamento em grid RETO (fácil de entender)
        x = col * 1.2 + 0.6
        y = (4 - row) * 1.2 + 0.6  # Inverter: row 0 = topo
        
        terreno, cor, icone = get_terreno(hex_num)
        hexagonos.append(criar_hexagono(x, y))
        cores.append(cor)
        posicoes.append((x, y))
        numeros.append(hex_num)

# Adicionar hexágonos
collection = PatchCollection(hexagonos, linewidth=1.5, edgecolor='#2C2C2C')
collection.set_facecolor(cores)
ax.add_collection(collection)

# Adicionar NÚMEROS grandes e VISÍVEIS
for i, (x, y) in enumerate(posicoes):
    # Número do hexágono (GRANDE)
    ax.text(x, y + 0.15, f'{numeros[i]:02d}', 
            ha='center', va='center', 
            fontsize=14, fontweight='bold', color='#FFFFFF',
            bbox=dict(boxstyle='round', facecolor='#000000', alpha=0.7))

# Configurar limites e aspecto
ax.set_xlim(-0.5, 12.5)
ax.set_ylim(-0.5, 7)
ax.set_aspect('equal')
ax.axis('off')

# Título GRANDE
ax.text(6, 6.5, '🗺️ ALMAR - O EVANGELHO DA REVELAÇÃO', 
        ha='center', va='center', fontsize=20, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#8B4513', alpha=0.9, edgecolor='#000000'))

ax.text(6, 6.0, 'Mapa dos 50 Hexágonos - Pandorha RPG', 
        ha='center', va='center', fontsize=14,
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#DAA520', alpha=0.8))

# Legenda CLARA e VISÍVEL
legenda_y = -0.3
legenda_x = 1.0
espaco = 1.3

itens_legenda = [
    ('🏛️ Templo', '01-10', CORES_TERRENO['templo']),
    ('🏰 Fortaleza', '11-20', CORES_TERRENO['fortaleza']),
    ('⚔️ Campo', '21-25', CORES_TERRENO['campo']),
    ('🌊 Rios', '26-30', CORES_TERRENO['rios']),
    ('🏛️ Cidade', '31-40', CORES_TERRENO['cidade']),
    ('💀 Necrópole', '41-50', CORES_TERRENO['necropole']),
    ('🌴 Oásis', '25', CORES_TERRENO['oasis']),
]

for i, (nome, hex_range, cor) in enumerate(itens_legenda):
    col = i % 4
    row = i // 4
    lx = legenda_x + col * espaco
    ly = legenda_y - row * 0.5
    
    # Caixa colorida
    rect = patches.Rectangle((lx, ly-0.15), 0.3, 0.3, facecolor=cor, edgecolor='#000000', linewidth=1)
    ax.add_patch(rect)
    
    # Texto
    ax.text(lx + 0.4, ly, f'{nome} ({hex_range})', 
            ha='left', va='center', fontsize=11, fontweight='bold', color='#2C2C2C')

# Bússola
ax.text(11.5, 6.0, 'N\n  ↑\nW ← → E\n  ↓\nS', 
        ha='center', va='center', fontsize=12, fontweight='bold', color='#8B4513',
        bbox=dict(boxstyle='circle', facecolor='#F5DEB3', alpha=0.8))

# Salvar imagem
plt.savefig('/mnt/data/openclaw/workspace/.openclaw/workspace/mapa_50_hex_visual.png', 
            dpi=150, bbox_inches='tight', 
            facecolor='#F5DEB3', edgecolor='none')

print("✅ Mapa visual gerado com sucesso!")
print("📁 Arquivo: /mnt/data/openclaw/workspace/.openclaw/workspace/mapa_50_hex_visual.png")
print(f"📊 Total de hexágonos: {len(hexagonos)}")
