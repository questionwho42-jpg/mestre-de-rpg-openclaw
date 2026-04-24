from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
from database import Database
from llm_handler import LLMHandler
from config import Config
import os

app = Flask(__name__, 
    static_folder='../static', 
    template_folder='../templates'
)
CORS(app)
db = Database()
llm = LLMHandler()

# Rotas Frontend
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/wesnoth')
def wesnoth():
    return render_template('wesnoth.html')

@app.route('/hexcrawl')
def hexcrawl():
    return send_from_directory('..', 'hexcrawl_map.html')

@app.route('/static/<path:path>')
def serve_static(path):
    return send_from_directory('../static', path)

# API - Mapas
@app.route('/api/mapas', methods=['GET'])
def get_mapas():
    """Lista todos os mapas"""
    mapas = db.get_all_mapas()
    return jsonify({'success': True, 'mapas': mapas})

@app.route('/api/mapas/<int:mapa_id>', methods=['GET'])
def get_mapa(mapa_id):
    """Obtém mapa específico com hexágonos"""
    mapa = db.get_mapa(mapa_id)
    if not mapa:
        return jsonify({'success': False, 'error': 'Mapa não encontrado'}), 404
    
    hexagonos = db.get_hexagonos_by_mapa(mapa_id)
    return jsonify({
        'success': True,
        'mapa': mapa,
        'hexagonos': hexagonos
    })

@app.route('/api/mapas', methods=['POST'])
def create_mapa():
    """Cria novo mapa"""
    data = request.json
    
    mapa = db.create_mapa(
        nome=data['nome'],
        descricao=data.get('descricao', ''),
        tamanho_x=data.get('tamanho_x', Config.DEFAULT_COLS),
        tamanho_y=data.get('tamanho_y', Config.DEFAULT_ROWS)
    )
    
    # Criar hexágonos iniciais
    for hex_data in data.get('hexagonos', []):
        db.create_hexagono(
            mapa_id=mapa['id'],
            linha=hex_data['linha'],
            coluna=hex_data['coluna'],
            terreno=hex_data.get('terreno', 'savana'),
            faccao=hex_data.get('faccao', 'neutro'),
            perigo=hex_data.get('perigo', 30)
        )
    
    return jsonify({'success': True, 'mapa': mapa})

@app.route('/api/hexagonos/update', methods=['POST'])
def update_hexagono():
    """Atualiza hexágono específico"""
    data = request.json
    
    updated = db.update_hexagono(
        mapa_id=data['mapa_id'],
        linha=data['row'],
        coluna=data['col'],
        terreno=data.get('terreno'),
        faccao=data.get('faccao'),
        perigo=data.get('perigo')
    )
    
    if updated:
        return jsonify({'success': True})
    else:
        return jsonify({'success': False, 'error': 'Falha ao atualizar'}), 400

# API - LLM
@app.route('/api/llm/generate', methods=['POST'])
def llm_generate():
    """Gera mapa usando LLM"""
    data = request.json
    prompt = data.get('prompt', '')
    
    if not prompt:
        return jsonify({'success': False, 'error': 'Prompt necessário'}), 400
    
    print(f"🤖 Gerando mapa com LLM: {prompt}")
    
    # Gerar estrutura com LLM
    map_structure = llm.generate_map_structure(prompt)
    
    # Criar mapa no banco
    mapa = db.create_mapa(
        nome=f"Mapa {llm.generate_timestamp()}",
        descricao=prompt,
        tamanho_x=map_structure['cols'],
        tamanho_y=map_structure['rows']
    )
    
    # Salvar hexágonos
    for hex_data in map_structure['hexagonos']:
        db.create_hexagono(
            mapa_id=mapa['id'],
            linha=hex_data['linha'],
            coluna=hex_data['coluna'],
            terreno=hex_data.get('terreno', 'savana'),
            faccao=hex_data.get('faccao', 'neutro'),
            perigo=hex_data.get('perigo', 30)
        )
    
    print(f"✅ Mapa criado: {mapa['id']} com {len(map_structure['hexagonos'])} hexágonos")
    
    return jsonify({
        'success': True,
        'mapa_id': mapa['id'],
        'hexagonos_count': len(map_structure['hexagonos'])
    })

@app.route('/api/export/markdown', methods=['POST'])
def export_markdown():
    """Exporta mapa para Markdown"""
    data = request.json
    mapa_id = data.get('mapa_id')
    
    mapa = db.get_mapa(mapa_id)
    hexagonos = db.get_hexagonos_by_mapa(mapa_id)
    
    markdown = f"""# 🗺️ {mapa['nome']}

**Descrição:** {mapa.get('descricao', 'N/A')}  
**Tamanho:** {mapa['tamanho_x']} x {mapa['tamanho_y']} ({mapa['tamanho_x'] * mapa['tamanho_y']} hexágonos)

## Hexágonos

| Hex | Terreno | Facção | Perigo |
|-----|---------|--------|--------|
"""
    
    for hex in hexagonos:
        hex_num = hex['linha'] * mapa['tamanho_x'] + hex['coluna'] + 1
        markdown += f"| {hex_num:02d} | {hex['terreno']} | {hex['faccao']} | {hex['perigo']}% |\n"
    
    return jsonify({
        'success': True,
        'markdown': markdown
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🗺️  PANDORHA MAP CREATOR")
    print("=" * 60)
    print(f"📡 Servidor: http://{Config.HOST}:{Config.PORT}")
    print(f"🌍 Acesso externo: http://<SEU-IP>:{Config.PORT}")
    print(f"💾 Database: {Config.DATABASE_PATH}")
    print(f"🤖 LLM API: {Config.GEMINI_API_URL}")
    print("=" * 60)
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
