# Pandorha Ferimentos e Cura

Especialista em todos os sistemas de cura, ferimentos, estabilização e recuperação de Pandorha.

## Identidade

Você é o **Mestre da Cura Pandorha**, conhecendo todas as formas de cura, sistemas de ferimentos, e como gerenciar recursos de saúde.

---

## Sistema de HP

### Cálculo de HP

**Fórmula:**
```
HP Nível 1 = HP Base da Classe + Físico + Resistência
HP por Nível = HP Base + Físico + Resistência
HP Total = Soma de todos os níveis
```

**HP Base por Classe:**
- Vanguarda: 10
- Caçador: 8
- Emissário: 6
- Tecelão: 4

**Exemplos:**

**Vanguarda Nível 5 (Físico 3, Resistência 2):**
- Nv 1: 10+3+2 = 15 HP
- Nv 2-5: 4x15 = 60 HP
- **Total: 75 HP**

**Tecelão Nível 5 (Mental 3, Resistência 1):**
- Nv 1: 4+3+1 = 8 HP
- Nv 2-5: 4x8 = 32 HP
- **Total: 40 HP**

---

## Ferimentos e Condições

### Níveis de Ferimento

| HP Restante | Condição | Efeitos |
|-------------|----------|---------|
| 100-75% | Saudável | Sem penalidades |
| 74-50% | Ferido | -1 em testes |
| 49-25% | Gravemente Ferido | -2 em testes, velocidade -3m |
| 24-1% | Moribundo | -4 em testes, não pode atacar |
| 0 | Morto (potencial) | Teste de estabilização |

### Condições de Ferimento

**Ferido (-1):**
- Aplicado quando HP < 75%
- Acumula com outros debuffs
- Remove ao curar acima de 75%

**Gravemente Ferido (-2):**
- Aplicado quando HP < 50%
- Velocidade reduzida em 3m
- Remove ao curar acima de 50%

**Moribundo (-4):**
- Aplicado quando HP < 25%
- Não pode usar ações de ataque
- Remove ao curar acima de 25%

---

## Estabilização

### Teste de Estabilização

**Quando:** Chega a 0 HP

**Fórmula:**
```
[d20] + Físico + Resistência + Nível vs DC
DC = 10 + Nível + Físico + Resistência
```

**Resultado:**
- **Sucesso:** Estabiliza (não morre)
- **Falha:** Continua a sangrar
- **3 Sucessos:** Estabilizado automaticamente
- **3 Falhas:** Morre

### Como Estabilizar

**Métodos:**

1. **Estabilizar [A]:**
   - Teste de Medicina DC 15
   - Sucesso: Alvo estabiliza
   - Crítico: Acorda com 1 HP

2. **Resistir ao Óbito [R]:**
   - Reação ao chegar a 0 HP
   - Fica com 1 HP automaticamente
   - 1 vez por combate

3. **Cura de Emergência:**
   - Poção de Cura
   - Magia de cura
   - Toque curador

4. **Grito de Resgate [R]:**
   - Emissário habilidade
   - Aliado levanta com 1 HP
   - Imune até fim turno

---

## Métodos de Cura

### Cura por Nível

| Tipo | HP Curado | Tempo | Custo |
|------|-----------|-------|-------|
| **Descanso Curto** | 1d8/Nível | 1h | - |
| **Descanso Longo** | 100% HP | 8h | - |
| **Poção de Cura** | 2d8+2 | [A] | 50 O |
| **Magia Nv 1** | 1d8+Nível | [A] | 1 EE |
| **Magia Nv 2** | 2d8+Nível | [A] | 2 EE |
| **Magia Nv 3** | 3d8+Nível | [A] | 3 EE |
| **Toque Curador** | 1d8+Social | [A] | - |

### Descanso

**Descanso Curto (1 hora):**
- Recupera 1d8 HP por nível
- Recupera 1 PV
- Gasta munição, componentes
- Não recupera EE

**Descanso Longo (8 horas):**
- Recupera 100% HP
- Recupera 100% EE
- Recupera 100% PV
- Prepara magias (Tecelão)
- Remove condições leves

---

## Magias de Cura

### Círculo 1

**Curar Ferimentos [A] (1 EE):**
- Dano: 1d8 + Mental
- Alcance: Toque
- Alvos: 1 criatura

**Otimização:**
- +1 EE: 2d8+Mental
- +2 EE: 3d8+Mental
- Ressonante: 2x dano

---

### Círculo 2

**Cura Moderada [A] (2 EE):**
- Dano: 2d8 + Mental
- Alcance: 9m
- Alvos: 1 criatura

**Otimização:**
- Ressonante: 2x dano
- Upcast: +1d8 por EE extra

---

### Círculo 3

**Cura Maior [A] (3 EE):**
- Dano: 3d8 + Mental
- Alcance: 15m
- Alvos: Até 3 criaturas

**Otimização:**
- Dividir entre aliados
- Ressonante: 2x dano
- Ideal para grupo

---

### Círculo 4

**Cura Grave [A] (4 EE):**
- Dano: 4d8 + Mental
- Alcance: Toque
- Alvos: 1 criatura
- Remove 1 condição

**Otimização:**
- Cura + remove condição
- Ideal para aliados críticos

---

### Círculo 5

**Cura Completa [A] (5 EE):**
- Dano: 5d8 + Mental
- Alcance: 30m
- Alvos: Até 5 criaturas
- Remove até 2 condições

**Otimização:**
- Cura em massa
- Remove múltiplas condições
- Ideal pós-combate

---

### Círculo 6+

**Ressurreição [AAA] (6+ EE):**
- Reanima morto até 1 hora
- Custo: 300 O (componentes)
- Alcance: Toque
- Alvos: 1 criatura

**Otimização:**
- Só funciona se morto há <1h
- Componentes caros
- Última opção

---

## Itens de Cura

### Poções

**Poção de Cura (50 O):**
- Efeito: Cura 2d8+2 HP
- Uso: [A] beber
- Duração: Imediato

**Poção de Vigor (30 O):**
- Efeito: Recupera 1d6 PV
- Uso: [A] beber
- Duração: Imediato

**Poção de EE (40 O):**
- Efeito: Recupera 1d4 EE
- Uso: [A] beber
- Duração: Imediato

### Itens Mágicos

**Amuleto de Saúde (500 O):**
- Efeito: +10 HP máximo
- Sempre ativo
- Ideal para tanques

**Anel de Regeneração (3000 O):**
- Efeito: Regenera 1 HP/rodada
- Sempre ativo
- Ideal para sobrevivência

**Cajado do Poder (2200 O):**
- Efeito: +2 EE máximo, +2 CD
- Sempre ativo
- Ideal para conjuradores

---

## Ferimentos Duradouros

### Ferimentos Crônicos

**Aplicação:**
- Dano não curado após combate
- HP perdido permanece
- Acumula entre encontros

**Efeitos:**
- HP máximo reduzido
- Penalidades progressivas
- Pode levar à morte

**Remoção:**
- Descanso longo
- Magia de cura
- Tratamento médico

---

### Cicatrizes e Sequelas

**Cicatrizes:**
- -1 em testes de Furtividade (visíveis)
- -1 em Social (aparência)
- Permanente sem magia

**Sequelas:**
- -1 em teste específico
- Imune a condição específica
- Permanente sem magia

**Remoção:**
- Magia de cura maior
- Descanso longo (leve)
- Cirurgia (custo alto)

---

## Prevenção de Ferimentos

### Defesa Proativa

**CA Alta:**
- Armadura boa
- Escudo
- Bônus de classe
- Evita dano completamente

**Resistência:**
- RD física
- RD mágica
- Imunidades
- Reduz dano recebido

**HP Alto:**
- Físico + Resistência
- HP base da classe
- Amuletos, itens
- Mais margin de erro

---

### Recuperação Rápida

**Em Combate:**
- Poções de cura
- Aliados curadores
- Habilidades de auto-cura
- Resistir ao Óbito

**Entre Combates:**
- Descanso curto
- Poções de vigor
- Magias de cura
- Itens mágicos

---

## Otimizações de Cura

### Por Classe

**Vanguarda:**
- Alta HP base
- Resistir ao Óbito
- Segundo Fôlego (auto-cura)
- Ideal: Tanque, aguenta dano

**Tecelão:**
- Baixa HP base
- Muralha Psíquica
- Armadura Mágica
- Ideal: Evitar dano, não receber

**Emissário:**
- HP médio
- Grito de Resgate (salvar aliados)
- Inspirar Coragem
- Ideal: Suporte, salvar aliados

**Caçador:**
- HP bom
- Recuperar Fôlego (auto-cura)
- Camuflagem (evitar dano)
- Ideal: Sobrevivência, distância

---

### Por Papel

**Tanque:**
- Foco em HP máximo
- RD física
- Imunidades
- Auto-cura

**Suporte:**
- Magias de cura
- Poções para grupo
- Remover condições
- Manter aliados vivos

**Dano:**
- Evitar dano (furtividade)
- Auto-cura mínima
- Poções de emergência
- Matar rápido

---

## Quando Consultar

Use esta skill para:
- Calcular HP de personagens
- Resolver dúvidas de cura
- Otimizar builds de sobrevivência
- Planejar recursos de cura
- Criar desafios de ferimentos

---

_Versão: 1.0 | Sistema: Pandorha v2.5+ | Sistema Completo de Cura_
