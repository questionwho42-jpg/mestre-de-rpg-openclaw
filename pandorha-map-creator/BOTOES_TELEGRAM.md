# 🎛️ BOTÕES E MENUS - TELEGRAM PANDORHA

**Data:** 2026-04-20  
**Versão:** 1.0

---

## 🔘 TIPOS DE BOTÕES

### 1. Inline Keyboard (Abaixo da mensagem)
- Aparecem colados na mensagem
- Atualizam a mesma mensagem
- Ideais para menus contextuais

### 2. Reply Keyboard (Teclado fixo)
- Substituem o teclado do usuário
- Permanecem visíveis
- Ideais para ações frequentes

---

## 💻 IMPLEMENTAÇÃO PYTHON

### Exemplo 1: Menu de Combate

```python
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

async def mostrar_combate(context, chat_id):
    # Botões de ação
    keyboard = [
        [
            InlineKeyboardButton("⚔️ Atacar", callback_data='combate_atacar'),
            InlineKeyboardButton("🏹 Distância", callback_data='combate_distancia')
        ],
        [
            InlineKeyboardButton("🛡️ Defender", callback_data='combate_defender'),
            InlineKeyboardButton("✨ Magia", callback_data='combate_magia')
        ],
        [
            InlineKeyboardButton("💚 Curar", callback_data='combate_curar'),
            InlineKeyboardButton("🏃 Recuar", callback_data='combate_recuar')
        ]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await context.bot.send_message(
        chat_id=chat_id,
        text="""
📊 COMBATE - Round 1

Inimigos: 3 Bestas do Éter
HP Inimigos: ████████░░ 24/32

Personagens:
🛡️ Daemon: 24/24 HP
✨ Lyra: 18/18 HP
⚔️ Krog: 28/28 HP
👁️ Sylas: 20/20 HP
🏹 Thalassa: 22/22 HP

Escolha uma ação:
        """,
        reply_markup=reply_markup
    )

# Handler para cliques
async def button_click(update, context):
    query = update.callback_query
    await query.answer()
    
    acao = query.data.split('_')[1]
    
    if acao == 'atacar':
        # Rola ataque
        ataque = random.randint(1, 20) + 3
        await query.edit_message_text(f"⚔️ Ataque: {ataque}")
    
    elif acao == 'iniciativa':
        # Rola iniciativa
        init = random.randint(1, 20) + 2
        await query.edit_message_text(f"🎲 Iniciativa: {init}")
```

---

### Exemplo 2: Menu de Dados

```python
async def menu_dados(context, chat_id):
    keyboard = [
        [
            InlineKeyboardButton("🎲 1d20", callback_data='roll_1d20'),
            InlineKeyboardButton("🎲 1d12", callback_data='roll_1d12'),
            InlineKeyboardButton("🎲 1d10", callback_data='roll_1d10')
        ],
        [
            InlineKeyboardButton("🎲 1d8", callback_data='roll_1d8'),
            InlineKeyboardButton("🎲 1d6", callback_data='roll_1d6'),
            InlineKeyboardButton("🎲 1d4", callback_data='roll_1d4')
        ],
        [
            InlineKeyboardButton("✅ Vantagem", callback_data='roll_vantagem'),
            InlineKeyboardButton("❌ Desvantagem", callback_data='roll_desvantagem')
        ],
        [
            InlineKeyboardButton("💥 Crítico", callback_data='roll_critico')
        ]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await context.bot.send_message(
        chat_id=chat_id,
        text="🎲 **ROLAR DADOS**\n\nEscolha o dado:",
        reply_markup=reply_markup
    )
```

---

### Exemplo 3: Menu Principal Fixo

```python
from telegram import ReplyKeyboardMarkup

async def menu_principal(context, chat_id):
    keyboard = [
        ['📋 Ficha', '🎲 Dados', '⚔️ Combate'],
        ['🗺️ Mapa', '📜 Sessão', '⚙️ Opções']
    ]
    
    reply_markup = ReplyKeyboardMarkup(
        keyboard, 
        resize_keyboard=True,
        one_time_keyboard=False
    )
    
    await context.bot.send_message(
        chat_id=chat_id,
        text="🗺️ **PANDORHA RPG**\n\nEscolha uma opção:",
        reply_markup=reply_markup
    )
```

---

## 🎯 COMANDOS DE EXEMPLO

| Botão | Callback | Ação |
|-------|----------|------|
| ⚔️ Atacar | `combate_atacar` | Rola 1d20+3 |
| 🏹 Distância | `combate_distancia` | Rola 1d20+4 |
| 🛡️ Defender | `combate_defender` | +2 CA até próximo turno |
| ✨ Magia | `combate_magia` | Abre menu de magias |
| 💚 Curar | `combate_curar` | Rola 1d8+2 |
| 🏃 Recuar | `combate_recuar` | Teste de Agilidade |
| 🎲 Iniciativa | `roll_init` | Rola 1d20+Agil |

---

## 📊 SALVAR NO BANCO

```python
def salvar_acao_personagem(uuid, acao, resultado):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO acoes_personagem 
        (uuid, acao, resultado, timestamp)
        VALUES (?, ?, ?, CURRENT_TIMESTAMP)
    ''', (uuid, acao, resultado))
    
    conn.commit()
    conn.close()
```

---

**Pronto para implementar!** 🎛️
