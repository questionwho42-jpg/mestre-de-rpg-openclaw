#!/usr/bin/env python3
"""
Gerador de Mapas estilo Battle for Wesnoth
Gera mapas artísticos com tiles de terreno
"""

from PIL import Image, ImageDraw
import random
import os

# Configurações
TILE_SIZE = 64  # Tamanho de cada tile em pixels
MAP_COLS = 10   # 10 colunas
MAP_ROWS = 5    # 5 linhas

# Cores dos terrenos (estilo Wesnoth)
TERRAIN_COLORS = {
    'savana': '#C4D67A',      # Verde-amarelado
    'templo': '#D4AF37',      # Dourado
    'fortaleza': '#8B7355',   # Marrom pedra
    'campo': '#A8C686',       # Verde claro
    'rios': '#5B9BD5',        # Azul água
    'cidade': '#A0A0A0',      # Cinza pedra
    'necropole': '#4A4A4A',   # Cinza escuro
    'oasis': '#7CB342',       # Verde vibrante
    'montanha': '#D3D3D3',    # Cinza claro
    'floresta': '#228B22',    # Verde floresta
    'agua': '#4169E1',        # Azul profundo
}

# Ícones por terreno (emoji para versão simples)
TERRAIN_ICONS = {
    'savana': '🌾',
    'templo': '🏛️',
    'fortaleza': '🏰',
    'campo': '⚔️',
    'rios': '🌊',
    'cidade': '🏘️',
    'necropole': '💀',
    'oasis': '🌴',
    'montanha': '⛰️',
    'floresta': '🌲',
    'agua': '💧',
}

def get_terrain_distribution():
    """Retorna distribuição de terrenos baseada no cenário Almar"""
    distribution = []
    
    for row in range(MAP_ROWS):
        for col in range(MAP_COLS):
            hex_num = row * MAP_COLS + col + 1
            
            # Distribuição baseada no cenário oficial
            if hex_num == 25:
                terreno = 'oasis'
            elif 1 <= hex_num <= 10:
                terreno = 'templo'
            elif 11 <= hex_num <= 20:
                terreno = 'fortaleza'
            elif 21 <= hex_num <= 24:
                terreno = 'campo'
            elif 26 <= hex_num <= 30:
                terreno = 'rios'
            elif 31 <= hex_num <= 40:
                terreno = 'cidade'
            elif 41 <= hex_num <= 50:
                terreno = 'necropole'
            else:
                terreno = 'savana'
            
            distribution.append({
                'row': row,
                'col': col,
                'terreno': terreno,
                'hex_num': hex_num
            })
    
    return distribution

def create_wesnoth_map(distribution, output_path):
    """Cria mapa estilo Wesnoth"""
    
    # Criar imagem base
    width = MAP_COLS * TILE_SIZE
    height = MAP_ROWS * TILE_SIZE
    
    # Fundo (água/oceano)
    img = Image.new('RGB', (width, height), '#1E90FF')
    draw = ImageDraw.Draw(img)
    
    # Desenhar cada tile
    for tile in distribution:
        x = tile['col'] * TILE_SIZE
        y = tile['row'] * TILE_SIZE
        terreno = tile['terreno']
        
        # Cor base do terreno
        cor = TERRAIN_COLORS.get(terreno, '#C4D67A')
        
        # Desenhar tile (hexágono simplificado como retângulo arredondado)
        padding = 2
        draw.rounded_rectangle(
            [(x + padding, y + padding), 
             (x + TILE_SIZE - padding, y + TILE_SIZE - padding)],
            radius=8,
            fill=cor,
            outline='#2C2C2C',
            width=2
        )
        
        # Adicionar textura simples (pontos para variação)
        if terreno in ['savana', 'campo', 'floresta']:
            for _ in range(5):
                px = x + random.randint(5, TILE_SIZE - 5)
                py = y + random.randint(5, TILE_SIZE - 5)
                draw.ellipse([(px, py), (px + 3, py + 3)], 
                           fill=adjust_color(cor, -20))
        
        # Adicionar ícone/emoji (se disponível)
        # Nota: Emoji requer fonte específica, usando texto simples
        # draw.text((x + TILE_SIZE//2, y + TILE_SIZE//2), 
        #          TERRAIN_ICONS.get(terreno, ''),
        #          fill='#FFFFFF',
        #          anchor='mm',
        #          font_size=20)
    
    # Adicionar grade de hexágonos
    draw_hex_grid(draw, width, height)
    
    # Adicionar legenda
    add_legend(img, draw)
    
    # Salvar imagem
    img.save(output_path, 'PNG', dpi=(150, 150))
    print(f"✅ Mapa salvo: {output_path}")
    
    return output_path

def draw_hex_grid(draw, width, height):
    """Desenha grade de hexágonos"""
    for row in range(MAP_ROWS + 1):
        y = row * TILE_SIZE
        draw.line([(0, y), (width, y)], fill='#2C2C2C', width=1)
    
    for col in range(MAP_COLS + 1):
        x = col * TILE_SIZE
        draw.line([(x, 0), (x, height)], fill='#2C2C2C', width=1)

def add_legend(img, draw):
    """Adiciona legenda na parte inferior"""
    legend_y = MAP_ROWS * TILE_SIZE + 20
    
    # Legenda de terrenos
    legend_items = [
        ('🏜️ Savana', TERRAIN_COLORS['savana']),
        ('🏛️ Templo', TERRAIN_COLORS['templo']),
        ('🏰 Fortaleza', TERRAIN_COLORS['fortaleza']),
        ('⚔️ Campo', TERRAIN_COLORS['campo']),
        ('🌊 Rios', TERRAIN_COLORS['rios']),
        ('🏘️ Cidade', TERRAIN_COLORS['cidade']),
        ('💀 Necrópole', TERRAIN_COLORS['necropole']),
        ('🌴 Oásis', TERRAIN_COLORS['oasis']),
    ]
    
    # Desenhar fundo da legenda
    legend_width = len(legend_items) * 120
    legend_height = 60
    draw.rectangle(
        [(10, legend_y - 10), (legend_width + 10, legend_y + legend_height)],
        fill='#1A1A2E',
        outline='#E76F51'
    )
    
    # Desenhar itens da legenda
    for i, (texto, cor) in enumerate(legend_items):
        x = 20 + i * 120
        y = legend_y + 15
        
        # Caixa de cor
        draw.rectangle([(x, y), (x + 25, y + 25)], fill=cor, outline='#2C2C2C')
        
        # Texto
        draw.text((x + 35, y + 5), texto, fill='#EEEEEE')

def adjust_color(hex_color, amount):
    """Ajusta cor (clarear/escurecer)"""
    hex_color = hex_color.lstrip('#')
    r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    r = max(0, min(255, r + amount))
    g = max(0, min(255, g + amount))
    b = max(0, min(255, b + amount))
    return f'#{r:02x}{g:02x}{b:02x}'

def main():
    """Função principal"""
    print("🗺️ Gerando mapa estilo Wesnoth...")
    
    # Obter distribuição de terrenos
    distribution = get_terrain_distribution()
    
    # Caminho de saída
    output_dir = '/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha-map-creator/output'
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'mapa_almar_wesnoth.png')
    
    # Criar mapa
    create_wesnoth_map(distribution, output_path)
    
    print(f"📁 Mapa gerado: {output_path}")

if __name__ == '__main__':
    main()
