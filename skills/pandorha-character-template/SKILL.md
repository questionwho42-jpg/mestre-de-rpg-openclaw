# 📋 PANDORHA CHARACTER TEMPLATE - Ficha do Andarilho

**Schema:** JSON Estrito | **Motor:** Python + SQLite | **Versão:** 2.5-PANDORHA

## 1. A ANATOMIA DO ANDARILHO (REGRA 6/6)

### Orçamento Inicial
Cada personagem começa com **6 pontos de Eixos** e **6 pontos de Aplicações**.

#### Eixos (Máximo 3 no Nv 1)
- **Físico:** Força, resistência corporal, movimento
- **Mental:** Inteligência, memória, concentração
- **Social:** Carisma, presença, influência

#### Aplicações (Máximo 3 no Nv 1)
- **Conflito:** Combate, habilidades físicas aplicadas
- **Interação:** Persuasão, enganação, negociação
- **Resistência:** Vigor, resistência a dano, sanidade

### Derivados Iniciais

```
HP Máximo = 10 + Físico + Resistência + Bônus de Classe
CA (Defesa) = 10 + Nível + Físico + Conflito + Armadura
Energia Etérica (EE) = Mental + 1
Slots de Carga = (Físico + Resistência) + 6
```

## 2. HERANÇA E OFÍCIO

### Ancestralidade
- Escolha 1 Capacidade Primordial
- Escolha 3 Traços de um pool de 10
- Armas Naturais escalam com o Tier

### Antecedente
- Concede 1 Habilidade de Origem
- Concede 1 Talento de lista temática

### Equipamento
- Kit Inicial Híbrido
- Ouro por Origem

## 3. ESTRUTURA DA FICHA JSON

### Identificação
```json
{
  "uuid": "string",
  "nome": "string",
  "jogador": "string",
  "ancestralidade": "string",
  "capacidade_primordial": "string",
  "tracos": ["string"],
  "classe": "string",
  "antecedente": "string",
  "conceito": "string"
}
```

### Atributos
```json
{
  "eixos": {
    "fisico": { "base": 0, "mod": 0, "total": 0 },
    "mental": { "base": 0, "mod": 0, "total": 0 },
    "social": { "base": 0, "mod": 0, "total": 0 }
  },
  "aplicacoes": {
    "conflito": { "base": 0, "mod": 0, "total": 0 },
    "interacao": { "base": 0, "mod": 0, "total": 0 },
    "resistencia": { "base": 0, "mod": 0, "total": 0 }
  }
}
```

### Recursos Vitais
```json
{
  "hp": { "atual": 0, "max": 0, "estado": "Estável" },
  "pv": { "atual": 0, "max": 0 },
  "ee": { "atual": 0, "max": 0 },
  "ca": { "base": 10, "mod": 0, "total": 10 },
  "iniciativa_mod": 0,
  "velocidade_m": 9,
  "coesao_pool": 0
}
```

### Logística e Inventário
```json
{
  "slots_max": { "base": 6, "racial_mod": 0, "total": 0 },
  "slots_ocupados": 0,
  "inventario": [
    {
      "item": "string",
      "slots": 0,
      "tags": ["string"],
      "durabilidade": 0
    }
  ],
  "ouro": 0
}
```

### Conhecimento e Habilidades
```json
{
  "manobras": {
    "fisico": ["string"],
    "mental": ["string"],
    "social": ["string"]
  },
  "taticas_sinergia": ["string"],
  "tecnicas_assinatura": ["string"],
  "talentos": ["string"]
}
```

### Social e Influência
```json
{
  "fama": 0,
  "infamia": 0,
  "dividas_sangue": {
    "nome_faccao": { "divida": 0, "limite": 0, "fama_faccao": 0 }
  }
}
```

### Condições Ativas
```json
{
  "lento": false,
  "imobilizado": false,
  "agonia": false,
  "outros": ["string"]
}
```

## 4. LEIS DA SOBREVIVÊNCIA

### Inventário e Carga
- **Slots = (Físico + Resistência) + 6**
- **Excesso:** Condição `Lento` (-3m mov)
- **Excesso +5:** Condição `Imobilizado`

### Morte e Ressurreição
- **Teste de Estabilização:** d20 + Físico + Resistência + Nível
- **3 Falhas:** Soft-Delete para Panteão dos Mortos
- **Ressurreição:**
  - Custo: 300 a 25.000 PO
  - Sem impacto mecânico
  - Arranca pedaço da alma (traumas psicológicos)

### Sucessor
- Herda nível médio do grupo sobrevivente
- Herda Dívidas de Sangue da Companhia

## 5. CICLO DE SINERGIA (GESTOR DE FORJA)

### Fluxo de 3 Etapas
1. **Abertura:** Inicia elo (Gasta Coesão)
2. **Reforço:** Adiciona efeitos/modificadores
3. **Detonação:** Rola ataque final com bônus acumulados

### Selo de Adamante (Tier 4)
- Sinergia torna-se permanente na ficha do monstro
- Condições aplicadas não caem
- Ignoram testes de resistência futuros

## 6. AUTOMATION SCRIPTS

### Calcular Totais
```python
def calcular_totais(ficha_json):
    for eixo in ficha_json['atributos']['eixos']:
        data = ficha_json['atributos']['eixos'][eixo]
        data['total'] = data['base'] + data['mod']
    
    # Automação de Carga
    ficha_json['recursos']['slots_max'] = (
        ficha_json['atributos']['eixos']['fisico']['total'] +
        ficha_json['atributos']['aplicacoes']['resistencia']['total'] + 6
    )
    
    # Condição de Excesso
    if ficha_json['logistica']['slots_ocupados'] > ficha_json['recursos']['slots_max']:
        if "Imobilizado" not in ficha_json['condicoes']['outros']:
            ficha_json['condicoes']['outros'].append("Imobilizado")
    
    return ficha_json
```

### Executar Epitáfio (Morte Definitiva)
```python
def executar_epitafio(db_cursor, character_uuid):
    db_cursor.execute("DELETE FROM personagens WHERE uuid = ?", (character_uuid,))
    return "Ficha pulverizada. Iniciando Elegia do Andarilho."
```

## 7. LIMITAÇÕES

- **NUNCA** permita eixos ou aplicações fora do orçamento 6/6
- **SEMPRE** valide slots de carga antes de permitir ação
- **NUNCA** ignore condições de Lento/Imobilizado
- **SEMPRE** atualizar HP, EE, PV após cada ação
- **NUNCA** permitir ressurreição sem pagamento confirmado

---

**Versão:** 2.5 | **Status:** OPERACIONAL | **Schema:** JSON Strict
