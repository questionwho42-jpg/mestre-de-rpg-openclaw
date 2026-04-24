# 📋 IMPLEMENTAÇÕES FUTURAS - PANDORHA RPG

**Data:** 2026-04-20  
**Versão:** 1.0

---

## 🎯 DECISÕES TOMADAS

### Integração Telegram

| Opção | Status | Descrição |
|-------|--------|-----------|
| **A** | ✅ Usar DadinciBot | Bot existente para dados rápidos |
| **B** | ⏳ Implementação Futura | Bot customizado integrado com SQLite |
| **C** | ⏸️ Híbrido | Webhook + Flask (para depois) |

**DECISÃO:** Usar DadinciBot agora, Bot customizado para depois

---

## 🤖 BOT PANDORHA CUSTOMIZADO (OPÇÃO B)

### **Visão Geral**
Criar um bot do Telegram próprio que integra diretamente com o sistema Pandorha:
- SQLite (personagens, dados, logs)
- Flask API (backend existente)
- Web app de mapas (já rodando)

### **Recursos Planejados**

#### 1. **Comandos de Dados**
```
/pandorha_roll 1d20+3  - Rola dados e salva no log
/pandorha_init         - Rola iniciativa automaticamente
/pandorha_crit         - Rola crítico (d20 x2)
/pandorha_save         - Salvaguarda
```

#### 2. **Comandos de Personagem**
```
/pandorha_char         - Mostra ficha do personagem atual
/pandorha_hp           - Atualiza HP
/pandorha_pv           - Atualiza PV
/pandorha_ee           - Atualiza EE
```

#### 3. **Comandos de Sessão**
```
/pandorha_start        - Inicia nova sessão
/pandorha_end          - Finaliza sessão
/pandorha_log          - Últimos eventos da sessão
/pandorha_status       - Status geral da campanha
```

#### 4. **Comandos de Mundo**
```
/pandorha_map          - Link para mapa web
/pandorha_npcs         - Lista NPCs próximos
/pandorha_encounter    - Gerar encontro aleatório
/pandorha_lore         - Informação sobre lore
```

### **Arquitetura**

```
Telegram Bot
    ↓ (Webhook)
Flask API (porta 5000)
    ↓
SQLite (pandorha.db)
    ↓
Web App (portas 5001)
```

### **Tecnologias**
- **Python 3.13**
- **python-telegram-bot** ou **aiogram**
- **Flask** (backend existente)
- **SQLite** (banco existente)
- **Webhook HTTPS** (ngrok para teste, domínio para produção)

### **Roadmap**

#### Fase 1 (MVP - 2 horas)
- [ ] Criar bot no BotFather
- [ ] Implementar `/roll` e `/init`
- [ ] Salvar logs no SQLite
- [ ] Testar localmente

#### Fase 2 (Integração - 3 horas)
- [ ] Comandos de personagem
- [ ] Integração com web app
- [ ] Sistema de sessões
- [ ] Exportar logs para Markdown

#### Fase 3 (Avançado - 5 horas)
- [ ] Automação de combate
- [ ] IA para narração (Gensee API)
- [ ] Mapa interativo no Telegram
- [ ] Notificações automáticas

### **Custos**
- **Telegram Bot:** Gratuito
- **Servidor:** Já temos (VM Gensee)
- **Domínio:** Opcional (ngrok free para testes)
- **Total:** R$ 0,00

### **Benefícios**
- ✅ Controle total
- ✅ Logs automáticos
- ✅ Integração completa
- ✅ Personagens no banco
- ✅ Mapas no web app

### **Desafios**
- ⚠️ HTTPS requer domínio ou ngrok
- ⚠️ Manter bot online 24/7
- ⚠️ Escalar para múltiplas sessões

---

## 📊 STATUS ATUAL DO SISTEMA

```
┌─────────────────────────────────────────────────────┐
│  SISTEMA PANDORHA - STATUS                          │
├─────────────────────────────────────────────────────┤
│  ✅ Personagens         [5/5] Registrados           │
│  ✅ Sistema de Dados    [100%] Funcionando          │
│  ✅ Iniciativa          [100%] Funcionando          │
│  ✅ Bestiário           [4/4] Criado                │
│  ✅ Logs                [100%] Configurado          │
│  ✅ Mapas               [100%] Web App pronto       │
│  ✅ Roteiro Sessão 1    [100%] Completo             │
│  ⏳ Bot Telegram        [0%]  Futuro (Opção B)      │
├─────────────────────────────────────────────────────┤
│  🎯 PRONTO PARA JOGAR:  90%                         │
└─────────────────────────────────────────────────────┘
```

---

## 🚀 PRÓXIMOS PASSOS

### Imediato (Pronto para usar)
1. Acessar web app: `http://10.118.43.34:5001/wesnoth`
2. Ler roteiro: `roteiro_sessao1.md`
3. Começar Sessão 1

### Futuro (Quando quiser)
1. Criar bot customizado (Opção B)
2. Integrar com Telegram
3. Automatizar dados e logs

---

**Documento criado:** 2026-04-20 00:22 UTC  
**Status:** Implementação B marcada como futura
