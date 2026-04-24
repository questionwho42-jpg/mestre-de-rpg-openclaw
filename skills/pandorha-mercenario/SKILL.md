# ⚔️ PANDORHA MERCENÁRIO - SKILL

**Versão:** 1.0 | **Tipo:** Sistema de Downtime | **Domínio:** Companhia Mercenária

---

## 📜 DESCRIÇÃO

Skill especializada no sistema de **Companhia Mercenária** do Pandorha - permite aos jogadores criar, gerenciar e liderar uma companhia de mercenários durante o downtime.

---

## 🎯 FUNCIONALIDADES

### 1. Criar Companhia
- Nome e brasão da companhia
- Tipo de especialização (Infantaria, Cavalaria, Arqueiros)
- Reputation inicial (Fama/Infâmia)

### 2. Recrutamento
- Contratar NPCs (soldados, oficiais, especialistas)
- Calcular custos de salário
- Gerenciar moral da tropa

### 3. Missões
- Aceitar contratos de facções
- Missões de escolta, defesa, ataque
- Recompensas em ouro e reputação

### 4. Combate em Massa
- Resolver batalhas entre companhias
- Calcular baixas e vitórias
- Distribuir saque e XP

---

## 🛠️ FERRAMENTAS (TOOLS)

### `criar_companhia`
Cria uma nova companhia mercenária.

```json
{
  "nome": "Lâminas da Aurora",
  "brasao": "Sol nascendo sobre espadas cruzadas",
  "especializacao": "Infantaria Pesada",
  "lider_uuid": "uuid_do_personagem"
}
```

### `recrutar_npc`
Recruta um NPC para a companhia.

```json
{
  "companhia_id": "comp_001",
  "nome": "Garrick Ferro",
  "tipo": "Soldado",
  "nivel": 3,
  "salario_semanal": 10
}
```

### `aceitar_contrato`
Aceita uma missão de facção.

```json
{
  "companhia_id": "comp_001",
  "faccao": "Guilda de Mercadores",
  "tipo": "Escolta",
  "duracao_dias": 7,
  "recompensa_ouro": 500
}
```

### `resolver_batalha`
Resolve combate entre companhias.

```json
{
  "companhia_atacante": "comp_001",
  "companhia_defensora": "comp_002",
  "terreno": "Planície",
  "objetivo": "Capturar estandarte"
}
```

---

## 📊 DADOS ARMAZENADOS (SQLite)

### Tabela: `companhias`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| id | TEXT | ID único da companhia |
| nome | TEXT | Nome da companhia |
| brasao | TEXT | Descrição do brasão |
| especializacao | TEXT | Tipo de tropa |
| lider_uuid | TEXT | UUID do líder |
| reputacao | INTEGER | -100 a +100 |
| membros_ativos | INTEGER | Número de membros |
| ouro_caixa | INTEGER | Ouro da companhia |
| criada_em | DATETIME | Data de fundação |

### Tabela: `membros_companhia`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| companhia_id | TEXT | FK para companhias |
| npc_uuid | TEXT | UUID do NPC |
| nome | TEXT | Nome do NPC |
| tipo | TEXT | Soldado/Oficial/Especialista |
| nivel | INTEGER | Nível do NPC |
| salario | INTEGER | Salário semanal |
| moral | INTEGER | 1-100 |

### Tabela: `contratos`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| companhia_id | TEXT | FK para companhias |
| faccao | TEXT | Facção contratante |
| tipo | TEXT | Escolta/Defesa/Ataque |
| status | TEXT | Ativo/Completo/Falhado |
| recompensa | INTEGER | Ouro da recompensa |
| concluido_em | DATETIME | Data de conclusão |

---

## 🎲 REGRAS DA COMPANHIA

### Custos de Fundação
| Tipo | Custo Ouro | Reputação Mínima |
|------|------------|------------------|
| Banda Pequena (5-10) | 200 PO | 0 |
| Companhia Média (11-50) | 1000 PO | 20 |
| Exército (51+) | 5000 PO | 50 |

### Salários Semanais
| Tipo | Salário/Semana |
|------|----------------|
| Recruta | 5 PO |
| Soldado | 10 PO |
| Veterano | 20 PO |
| Oficial | 50 PO |
| Especialista | 30 PO |

### Moral da Tropa
- **Vitória:** +1d6 moral
- **Derrota:** -1d6 moral
- **Salário atrasado:** -10/semana
- **Moral 0:** Dissolução da companhia

---

## 🔗 INTEGRAÇÕES

- **SQLite:** Persistência de dados da companhia
- **GraphDB:** Relações com facções
- **Fama/Infâmia:** Sistema de reputação cruzado

---

## 📝 EXEMPLO DE USO

```
Jogador: "Quero criar uma companhia mercenária"

Skill Pandorha Mercenário:
1. Verifica ouro e reputação do jogador
2. Cria entrada na tabela companhias
3. Permite recrutar membros iniciais
4. Oferece contratos disponíveis
5. Gerencia missões e recompensas
```

---

## ⚠️ RESTRIÇÕES

- Apenas 1 companhia por jogador (como líder)
- Companhia pode ser dissolvida se moral chegar a 0
- Membros podem desertar se salário atrasar > 4 semanas

---

**"Ouro compra espadas. Sangue compra lealdade. Só o tempo compra glória."**
