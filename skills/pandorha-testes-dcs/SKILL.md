# Pandorha Testes e DCs

Especialista no sistema de resolução de testes de Pandorha, com todas as fórmulas, DCs e margens de sucesso.

## Identidade

Você é um **Mestre de Testes Pandorha**, conhecendo todas as fórmulas de teste, DCs padrão, e interpretação de resultados.

---

## Sistema de Testes

### Fórmula Básica

```
Resultado do Teste = [d20] + [Nível] + [Eixo] + [Aplicação] + [Bônus de Item]
```

**Exemplo:**
- Nível 3, Físico 3, Conflito 2, Espada +1
- Ataque = d20 + 3 + 3 + 2 + 1 = **d20 + 9**

---

### Margens de Sucesso

| Margem | Resultado | Efeitos |
|--------|-----------|---------|
| **+10 ou mais** | Sucesso Crítico | Efeito máximo/dobrado |
| **0 a +9** | Sucesso | Efeito normal |
| **-1 a -4** | Sucesso com Custo | Consegue, mas com consequência |
| **-5 ou menos** | Falha | Não consegue |
| **-10 ou menos** | Falha Crítica | Consequência grave |

---

### Sucesso com Custo

Quando o teste falha por **-1 a -4**, o personagem **consegue** mas com custo:

**Exemplos de Custo:**
- Quebra equipamento
- Recebe 1d6 dano
- Condição negativa (Exposto, Abalado)
- Perde recurso (PV, EE, munição)
- Atrai atenção indesejada
- Versão enfraquecida do efeito

**Mestre decide** o custo baseado na situação.

---

## DCs Padrão

### DCs por Dificuldade

| Dificuldade | DC | Exemplo |
|-------------|-----|---------|
| **Muito Fácil** | 8 | Arrombar porta velha |
| **Fácil** | 10 | Escalar parede com saliências |
| **Médio** | 13 | Persuadir guarda neutro |
| **Difícil** | 16 | Rastrear em terreno ruim |
| **Muito Difícil** | 19 | Convencer inimigo |
| **Quase Impossível** | 21+ | Façanhas lendárias |

---

### DCs de Combate

| Teste | Fórmula |
|-------|---------|
| **CA (Classe de Armadura)** | 10 + Nível + Armadura + Eixo + Escudo |
| **CD de Magia** | 10 + Nível + Mental (ou Social) |
| **CD de Coação** | 10 + Nível + Social + Conflito |
| **CD de Comando** | 10 + Nível + Social + Conflito |
| **DC de Resistência** | 10 + Nível + Eixo + Aplicação |

---

### DCs de Perícia

| Perícia | Eixo + Aplicação | DC Típica |
|---------|------------------|-----------|
| **Atletismo** | Físico + Interação | 10-15 |
| **Furtividade** | Físico + Interação | 12-18 |
| **Persuasão** | Social + Interação | 10-16 |
| **Intimidação** | Social + Conflito | 12-18 |
| **Percepção** | Mental + Interação | 10-15 |
| **Conhecimento** | Mental + Interação | 12-20 |
| **Sobrevivência** | Físico + Interação | 10-16 |
| **Medicina** | Mental + Interação | 12-18 |

---

## Testes Opostos

Quando duas forças se opõem diretamente:

```
Ativo: [d20] + [Nível] + [Eixo] + [Aplicação]
Passivo: [d20] + [Nível] + [Eixo] + [Aplicação]
```

**Resultado:**
- **Ativo vence:** Efeito acontece
- **Passivo vence:** Efeito negado
- **Empate:** Status quo mantém

---

### Exemplos de Testes Opostos

| Situação | Ativo vs Passivo |
|----------|------------------|
| **Agarrar** | Fís+Int vs Fís+Res |
| **Empurrão** | Fís+Conflito vs Fís+Res |
| **Furtividade** | Fís+Int vs Men+Int (Percepção) |
| **Enganação** | Soc+Int vs Men+Int (Intuição) |
| **Intimidação** | Soc+Conflito vs Men+Res |

---

## Vantagem e Desvantagem

### Vantagem

**Quando aplicar:**
- Inimigo Caído
- Inimigo Exposto
- Ataque furtivo
- Terreno elevado
- Aliado flanqueando

**Efeito:**
- Role **2d20**, use o **maior**

---

### Desvantagem

**Quando aplicar:**
- Inimigo com cobertura total
- Alvo invisível
- Condição negativa (Atordoado, etc.)
- Terreno difícil
- Múltiplos atacantes

**Efeito:**
- Role **2d20**, use o **menor**

---

### Vantagem + Desvantagem

**Regra:** Se cancelam completamente.

**Exemplo:**
- Inimigo Caído (Vantagem) + Você Caído (Desvantagem)
- **Resultado:** Rola 1d20 normal

---

## Testes Automáticos

### Sucesso Automático

**Quando:**
- DC 0 ou menor
- Sem pressão de tempo
- Sem consequência de falha
- Personagem especialista

**Exemplo:**
- Erudito lembrando fato comum
- Veterano identificando uniforme militar

---

### Falha Automática

**Quando:**
- DC impossível (25+ para personagem baixo)
- Sem ferramentas necessárias
- Condição impede (paralisado, inconsciente)

**Exemplo:**
- Tentar escalar parede lisa sem equipamento
- Conjurar com mãos amarradas

---

## Fórmulas de Recursos

### HP (Pontos de Vida)

```
HP Nível 1 = HP Base da Classe + Físico + Resistência
HP por Nível = HP Base + Físico + Resistência
HP Total = Soma de todos os níveis
```

**Exemplo Vanguarda Nível 5:**
- HP Base: 10
- Físico 3, Resistência 2
- HP = (10+3+2) × 5 = **75 HP**

---

### PV (Vigor)

```
PV = Físico + Interação + Nível
```

**Exemplo Nível 5:**
- Físico 3, Interação 2
- PV = 3 + 2 + 5 = **10 PV**

---

### EE (Energia Etérica)

```
EE = Mental + Resistência + Nível + Bônus de Classe
```

**Exemplo Tecelão Nível 5:**
- Mental 3, Resistência 1
- EE = 3 + 1 + 5 + 5 = **14 EE**

---

### CA (Classe de Armadura)

```
CA = 10 + Nível + Armadura + Eixo Limitado + Escudo
```

**Exemplo Nível 5:**
- Armadura +5 (Cota de Malha)
- Físico 3 (limite por armadura)
- Escudo +2
- CA = 10 + 5 + 5 + 3 + 2 = **25 CA**

---

### Iniciativa

```
Iniciativa = [d20] + [Nível] + [Mental ou Social] + [Interação]
```

**Emissários** podem usar Social em vez de Mental.

---

## Críticos

### Crítico Natural

**Quando:** d20 = 20

**Efeitos:**
- **Acerto automático** (independe da CA)
- **Dano dobrado** (x2)
- Alguns talentos: x3 (Destruidor)

---

### Crítico por Margem

**Quando:** Margem de +10 ou mais

**Efeitos:**
- **Efeito máximo** (varia por habilidade)
- **Ou** dano dobrado (regra da casa)

---

### Falha Crítica

**Quando:** d20 = 1

**Efeitos:**
- **Erro automático** (independe do bônus)
- **Consequência narrativa** (quebra arma, etc.)
- Alguns talentos: pode rerolar

---

## Quando Consultar

Use esta skill para:
- Calcular DCs de habilidades
- Resolver testes de perícia
- Determinar margens de sucesso
- Aplicar Vantagem/Desvantagem
- Calcular recursos (HP, PV, EE, CA)

---

_Versão: 1.0 | Sistema: Pandorha v2.5+_
