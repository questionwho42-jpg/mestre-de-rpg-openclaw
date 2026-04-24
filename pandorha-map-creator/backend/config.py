import os

class Config:
    # SQLite Database
    DATABASE_PATH = os.getenv(
        'DATABASE_PATH', 
        '/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/pandorha.db'
    )
    
    # LLM Configuration (Gensee VM)
    GEMINI_API_URL = os.getenv('GEMINI_API_URL', 'http://localhost:8080/generate')
    GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-1.5-pro')
    
    # Server Configuration
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5001))
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # Map Configuration
    DEFAULT_ROWS = 5
    DEFAULT_COLS = 10
    HEX_SIZE = 25
    
    # Terrain Configuration
    TERRAINS = {
        'savana': {'color': '#D2B48C', 'icon': '🏜️', 'base_perigo': 30},
        'templo': {'color': '#DAA520', 'icon': '🏛️', 'base_perigo': 40},
        'fortaleza': {'color': '#8B4513', 'icon': '🏰', 'base_perigo': 40},
        'campo': {'color': '#9ACD32', 'icon': '⚔️', 'base_perigo': 30},
        'rios': {'color': '#4169E1', 'icon': '🌊', 'base_perigo': 30},
        'cidade': {'color': '#20B2AA', 'icon': '🏛️', 'base_perigo': 40},
        'necropole': {'color': '#696969', 'icon': '💀', 'base_perigo': 40},
        'oasis': {'color': '#32CD32', 'icon': '🌴', 'base_perigo': 30}
    }
    
    FACTIONS = {
        'neutro': {'color': '#808080'},
        'conselho': {'color': '#4169E1'},
        'tribos': {'color': '#8B4513'},
        'irmandade': {'color': '#DAA520'}
    }
