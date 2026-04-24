# Pandorha Expert System - Índice Mestre

Coleção completa de skills para especialização em Pandorha RPG v2.5+

---

## 📚 Visão Geral

Este pacote transforma o agente em um **Especialista Completo em Pandorha**, cobrindo todas as áreas do sistema:

| Skill | Foco | Arquivo Principal |
|-------|------|-------------------|
| 🎯 **pandorha-rules-master** | Regras core, fórmulas, resolução | `00_Mecanicas_Fundamentais.md` |
| 👤 **pandorha-character-builder** | Criação de personagens, otimização | `01_*.md`, `05_*.md` |
| ⚔️ **pandorha-combat-manager** | Combate, manobras, condições | `02a/b/c_Matriz_*.md` |
| 🔮 **pandorha-magic-codex** | Magia, grimórios, EE | `12_00_Codex_de_Magia.md` |
| 🌍 **pandorha-world-lore** | Cenário, facções, história | `10_Antecedentes.md` |

---

## 🚀 Como Usar

### Para Jogadores

**Criação de Personagem:**
```
Use: pandorha-character-builder
- Conceito narrativo → Build mecânica
- Otimização de Eixos/Aplicações
- Seleção de Táticas de Sinergia
- Checklist de validação
```

**Durante o Jogo:**
```
Use: pandorha-combat-manager
- Resolução de ataques
- Cálculo de dano
- Condições e status
- Manobras por Matriz
```

**Conjuradores:**
```
Use: pandorha-magic-codex
- Lista de magias por Círculo
- Cálculo de CD e EE
- Potencializar (Upcast)
- Implementos etéricos
```

### Para Mestres

**Preparação de Sessão:**
```
Use: pandorha-world-lore
- Hooks de aventura por região
- NPCs e facções
- Economia e recompensas
- Integração de backgrounds
```

**Durante o Jogo:**
```
Use: pandorha-rules-master
- Resolução de dúvidas de regras
- Fórmulas de teste e DC
- Hierarquia de regras
- Tags universais
```

---

## 📖 Estrutura de Arquivos

```
pandorha-rules-master/
└── SKILL.md           # Regras core, fórmulas, hierarquia

pandorha-character-builder/
└── SKILL.md           # Criação passo a passo, otimizações

pandorha-combat-manager/
└── SKILL.md           # Manobras, condições, sequência de combate

pandorha-magic-codex/
└── SKILL.md           # Magias por Círculo, EE, implementos

pandorha-world-lore/
└── SKILL.md           # Geografia, facções, história, NPCs
```

---

## 🔑 Fórmulas Essenciais

### Testes
```
Resultado = [d20] + [Nível] + [Eixo] + [Aplicação] + [Item]
DC = 10 + [Nível] + [Eixo Base] + [Aplicação Base]
CA = 10 + [Nível] + [Armadura] + [Eixo Limitado] + [Escudo]
```

### Recursos
```
HP = (HP Base + Físico + Resistência) × Nível
PV = (Físico + Interação) + Nível
EE = (Mental + Resistência) + Nível + Bônus de Classe
```

### Combate
```
Iniciativa = [d20] + [Nível] + [Mental/Social] + [Interação]
Ataque Mágico = [d20] + [Nível] + [Mental] + [Conflito] + [Item]
Dano Físico = [Dado da Arma] + [Eixo] + [Bônus]
```

---

## 📊 Tabelas de Referência Rápida

### Eixos e Aplicações (Nível 1)
| Atributo | Máximo | Mínimo | Pontos |
|----------|--------|--------|--------|
| Eixos | 3 | 1 | 6 totais |
| Aplicações | 3 | 1 | 6 totais |

### Tiers de Poder
| Tier | Níveis | Máx Atributo |
|------|--------|--------------|
| I | 1-5 | 4 |
| II | 6-10 | 5 |
| III | 11-15 | 6 |
| IV | 16-20 | 7 |

### Ações por Turno
| Tipo | Símbolo | Quantidade |
|------|---------|------------|
| Ação | [A] | 3 (base) |
| Rápida | [L] | Ilimitado* |
| Livre | [F] | Ilimitado* |
| Reação | [R] | 1/turno |

*Teto: 4 Ações totais

### Círculos de Magia
| Círculo | Custo EE | Nível Mínimo |
|---------|----------|--------------|
| 0 | 0 | 1 |
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 3 | 3 | 5 |
| 4 | 4 | 7 |
| 5 | 5 | 9 |
| 6+ | +1/nível | +2/nível |

---

## 🎲 Exemplos de Consultas

### Jogador
- "Como crio um Vanguarda tanque?"
- "Qual a melhor ancestralidade para Tecelão?"
- "Quantas Táticas de Sinergia eu escolho com Físico 3?"
- "Posso usar Mental para atacar com rapieira?"

### Mestre
- "Qual a DC de uma magia de Nível 5?"
- "Como funciona o sistema de Fama?"
- "Quais hooks de aventura para Cinar?"
- "Qual recompensa para Nível 3?"

### Durante Combate
- "Quanto de dano um Golpe de Impacto causa?"
- "Como funciona a condição Exposto?"
- "Posso usar Reação e Ação no mesmo turno?"
- "Qual manobra derruba o inimigo?"

---

## ⚠️ Regras de Ouro

1. **Regra Específica Vence** - Texto de habilidade > Regra geral
2. **Bônus Não Acumulam** - Use sempre o maior disponível
3. **Teto de Ações** - 4 ações máximo por turno
4. **Todo Teste = Eixo + Aplicação** - Nunca atributo puro
5. **Crítico = Margem +10** - Sucesso por 10+ = efeito dobrado

---

## 📞 Suporte

Para dúvidas não cobertas pelas skills:
1. Consulte os arquivos Markdown originais em `M01_JOGADOR/`
2. Verifique a hierarquia de regras
3. Em ambiguidade, apresente interpretações possíveis
4. Mestre tem palavra final em decisões narrativas

---

_Versão: 1.0 | Sistema: Pandorha v2.5+ | Skills: 5_
