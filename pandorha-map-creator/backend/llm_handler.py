import os
import json
import requests
from datetime import datetime
from config import Config

class LLMHandler:
    def __init__(self):
        self.api_url = Config.GEMINI_API_URL
        self.model = Config.GEMINI_MODEL
    
    def generate_map_structure(self, prompt):
        """
        Gera estrutura de mapa baseada em prompt natural
        Usa LLM local da VM (Gensee)
        """
        
        system_prompt = """
        Você é um assistente de criação de mapas hexagonais para RPG Pandorha.
        Analise o prompt do usuário e gere uma estrutura JSON válida.
        
        Regras:
        1. Tamanho padrão: 10 colunas x 5 linhas (50 hexágonos)
        2. Terrenos válidos: savana, templo, fortaleza, campo, rios, cidade, necropole, oasis
        3. Facções válidas: neutro, conselho, tribos, irmandade
        4. Perigo: 0-100%
        
        Retorne APENAS JSON válido, sem markdown ou explicações.
        """
        
        user_prompt = f"""
        Crie um mapa com as seguintes características: {prompt}
        
        Estrutura esperada:
        {{
            "cols": 10,
            "rows": 5,
            "hexagonos": [
                {{
                    "linha": 0,
                    "coluna": 0,
                    "terreno": "savana",
                    "faccao": "neutro",
                    "perigo": 30
                }}
            ]
        }}
        
        Gere 50 hexágonos (5 linhas x 10 colunas). Distribua os terrenos de forma lógica.
        """
        
        try:
            # Chamada para LLM local (Gensee API)
            response = requests.post(
                self.api_url,
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 4096
                },
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data.get('choices', [{}])[0].get('message', {}).get('content', '')
                
                # Limpar resposta (remover markdown code blocks)
                content = content.replace('```json', '').replace('```', '').strip()
                
                return json.loads(content)
            else:
                print(f"LLM API error: {response.status_code}")
                return self.generate_default_structure()
                
        except Exception as e:
            print(f"LLM Error: {e}")
            return self.generate_default_structure()
    
    def generate_default_structure(self):
        """Gera estrutura padrão de 50 hexágonos"""
        hexagonos = []
        
        for row in range(5):
            for col in range(10):
                hex_num = row * 10 + col + 1
                
                # Distribuição baseada na posição (Almar - O Evangelho da Revelação)
                if hex_num == 25:
                    terreno, faccao, perigo = 'oasis', 'neutro', 30
                elif 1 <= hex_num <= 10:
                    terreno, faccao, perigo = 'templo', 'irmandade', 40
                elif 11 <= hex_num <= 20:
                    terreno, faccao, perigo = 'fortaleza', 'neutro', 40
                elif 21 <= hex_num <= 25:
                    terreno, faccao, perigo = 'campo', 'tribos', 30
                elif 26 <= hex_num <= 30:
                    terreno, faccao, perigo = 'rios', 'neutro', 30
                elif 31 <= hex_num <= 40:
                    terreno, faccao, perigo = 'cidade', 'neutro', 40
                elif 41 <= hex_num <= 50:
                    terreno, faccao, perigo = 'necropole', 'irmandade', 40
                else:
                    terreno, faccao, perigo = 'savana', 'neutro', 30
                
                hexagonos.append({
                    'linha': row,
                    'coluna': col,
                    'terreno': terreno,
                    'faccao': faccao,
                    'perigo': perigo
                })
        
        return {
            'cols': 10,
            'rows': 5,
            'hexagonos': hexagonos
        }
    
    def generate_timestamp(self):
        return datetime.now().strftime('%Y%m%d_%H%M%S')
