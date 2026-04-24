# 🗺️ Pandorha Map Creator

Criador de mapas hexagonais para Pandorha RPG com integração de IA.

## ✨ Funcionalidades

- 🤖 **Geração com IA**: Crie mapas usando prompts em linguagem natural
- ✏️ **Editor Visual**: Edite hexágonos individualmente
- 💾 **Persistência**: Mapas salvos no SQLite
- 📥 **Exportação**: Exporte para Markdown
- 🌐 **Acesso Externo**: Acessível de qualquer dispositivo na rede
- 💯 **100% Gratuito**: Sem custos, tudo local na VM

## 🚀 Instalação

```bash
# Instalar dependências
pip3 install -r requirements.txt

# Iniciar servidor
chmod +x run.sh
./run.sh
```

## 📖 Uso

### 1. Acessar a aplicação

- **Local:** http://localhost:5000
- **Externo:** http://<SEU-IP>:5000

### 2. Criar mapa com IA

Digite um prompt como:
```
Crie um mapa de savana com templo no norte, fortaleza no nordeste, 
oásis no centro, cidade submersa no sul e necrópole no sudoeste.
```

### 3. Editar hexágonos

- Clique em um hexágono para selecionar
- Altere terreno, facção e perigo
- Clique em "Salvar"

### 4. Exportar

- Clique em "Exportar MD" para baixar em Markdown

## 🎨 Terrenos

| Terreno | Cor | Ícone |
|---------|-----|-------|
| Savana | #D2B48C | 🏜️ |
| Templo | #DAA520 | 🏛️ |
| Fortaleza | #8B4513 | 🏰 |
| Campo | #9ACD32 | ⚔️ |
| Rios | #4169E1 | 🌊 |
| Cidade | #20B2AA | 🏛️ |
| Necrópole | #696969 | 💀 |
| Oásis | #32CD32 | 🌴 |

## ⌨️ Atalhos

- `Ctrl+N`: Novo mapa
- `Ctrl+S`: Salvar hexágono
- `Ctrl+E`: Exportar Markdown

## 🏗️ Arquitetura

```
frontend/ (HTML/CSS/JS)
    ↓
backend/ (Flask API)
    ↓
SQLite (pandorha.db)
    ↓
LLM (Gensee API)
```

## 📁 Estrutura

```
pandorha-map-creator/
├── backend/
│   ├── app.py           # Flask API
│   ├── database.py      # SQLite
│   ├── llm_handler.py   # IA
│   └── config.py        # Configurações
├── static/
│   ├── css/
│   │   └── styles.css
│   └── js/
│       ├── hex-grid.js
│       ├── llm-integration.js
│       ├── utils.js
│       └── main.js
├── templates/
│   └── index.html
├── requirements.txt
├── run.sh
└── README.md
```

## 🔧 Configuração

Edite `backend/config.py` para personalizar:

```python
DATABASE_PATH = '/path/to/pandorha.db'
GEMINI_API_URL = 'http://localhost:8080/generate'
HOST = '0.0.0.0'
PORT = 5000
```

## 🌐 Acesso Externo

Para acessar de fora da VM:

1. Descubra o IP da VM: `hostname -I`
2. Acesse: `http://<IP>:5000`

Opcional: Use Cloudflare Tunnel para HTTPS:
```bash
cloudflared tunnel --url http://localhost:5000
```

## 📝 Licença

Uso livre para campanhas de Pandorha RPG.

---

**Criado com ❤️ para a comunidade Pandorha**
