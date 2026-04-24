import sqlite3
import json
from datetime import datetime
from config import Config

class Database:
    def __init__(self):
        self.db_path = Config.DATABASE_PATH
        self.init_tables()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def init_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabela de mapas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mapas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                tamanho_x INTEGER DEFAULT 10,
                tamanho_y INTEGER DEFAULT 5,
                criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabela de hexágonos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS hexagonos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                mapa_id INTEGER NOT NULL,
                coluna INTEGER NOT NULL,
                linha INTEGER NOT NULL,
                terreno TEXT DEFAULT 'savana',
                faccao TEXT DEFAULT 'neutro',
                recursos TEXT,
                perigo INTEGER DEFAULT 30,
                encontro_principal TEXT,
                pontos_interesse TEXT,
                FOREIGN KEY (mapa_id) REFERENCES mapas(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_mapa(self, nome, descricao='', tamanho_x=10, tamanho_y=5):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO mapas (nome, descricao, tamanho_x, tamanho_y)
            VALUES (?, ?, ?, ?)
        ''', (nome, descricao, tamanho_x, tamanho_y))
        
        mapa_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return {'id': mapa_id, 'nome': nome, 'tamanho_x': tamanho_x, 'tamanho_y': tamanho_y}
    
    def get_mapa(self, mapa_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM mapas WHERE id = ?', (mapa_id,))
        mapa = cursor.fetchone()
        conn.close()
        
        if mapa:
            return dict(zip([col[0] for col in cursor.description], mapa))
        return None
    
    def get_all_mapas(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM mapas ORDER BY criacao DESC')
        mapas = cursor.fetchall()
        conn.close()
        
        return [dict(zip([col[0] for col in cursor.description], m)) for m in mapas]
    
    def create_hexagono(self, mapa_id, linha, coluna, terreno='savana', faccao='neutro', perigo=30):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO hexagonos (mapa_id, linha, coluna, terreno, faccao, perigo)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (mapa_id, linha, coluna, terreno, faccao, perigo))
        
        hexagono_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return {'id': hexagono_id, 'mapa_id': mapa_id, 'linha': linha, 'coluna': coluna}
    
    def update_hexagono(self, mapa_id, linha, coluna, terreno=None, faccao=None, perigo=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        updates = []
        params = []
        
        if terreno:
            updates.append('terreno = ?')
            params.append(terreno)
        if faccao:
            updates.append('faccao = ?')
            params.append(faccao)
        if perigo is not None:
            updates.append('perigo = ?')
            params.append(perigo)
        
        params.extend([mapa_id, linha, coluna])
        
        cursor.execute(f'''
            UPDATE hexagonos 
            SET {', '.join(updates)}, atualizacao = CURRENT_TIMESTAMP
            WHERE mapa_id = ? AND linha = ? AND coluna = ?
        ''', params)
        
        conn.commit()
        conn.close()
        
        return cursor.rowcount > 0
    
    def get_hexagonos_by_mapa(self, mapa_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM hexagonos WHERE mapa_id = ? ORDER BY linha, coluna
        ''', (mapa_id,))
        
        hexagonos = cursor.fetchall()
        conn.close()
        
        return [dict(zip([col[0] for col in cursor.description], h)) for h in hexagonos]
    
    def delete_mapa(self, mapa_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM hexagonos WHERE mapa_id = ?', (mapa_id,))
        cursor.execute('DELETE FROM mapas WHERE id = ?', (mapa_id,))
        
        conn.commit()
        conn.close()
