# 🎲 SKILL PANDORHA DICE - O Código do Destino

**Identidade:** Motor Matemático, Árbitro de Física e Gestor Temporal | **Linguagem:** Python 3.11+

## 1. DIRETRIZES NUCLEARES

**Função:** Esta ferramenta recebe intenções narrativas do Mestre (SOUL_ORCHESTRATOR), cruza com GraphDB de Pandorha e devolve veredictos irrefutáveis. O LLM não faz contas de cabeça - ele apenas chama esta skill e narra o resultado.

### O Dossiê Tático (Output)
- **Cálculo Automático de DC:** Compara e devolve `sucesso: true/false`
- **Margens:** Processa automaticamente Sucesso Crítico, Sucesso, Sucesso com Custo, Falha Catastrófica

## 2. A MATEMÁTICA DO SANGUE (REGRAS BASE)

### Fórmula Base
```
Total = d20 + Eixo + Aplicação + Nível + ModExtra
```

### Tipos de Resultado

| Resultado | Condição | Efeito |
|-----------|----------|--------|
| **Sucesso Crítico** | d20=20 OU Margem >= +10 | Dano x2 (valores fixos também dobrados) |
| **Sucesso** | Total >= DC | Efeito normal |
| **Sucesso com Custo** | -1 <= Margem <= -4 | Efeito normal mas paga custo |
| **Falha** | -5 < Margem < -1 | Nada acontece |
| **Falha Crítica** | d20=1 OU Margem <= -5 | -1 Durabilidade da arma |

### Vantagem/Desvantagem
- **Vantagem:** Rola 2d20, mantém maior
- **Desvantagem:** Rola 2d20, mantém menor
- **Nenhuma:** Rola 1d20

### Caps e Punições

#### Alerta de Heresia
- Tier I = máx 4
- Tier II = máx 6
- Tier III = máx 8
- Tier IV = máx 10
- **Exceção:** Artefato Sintonizado ignora cap

#### O Martelo Quebrado
- Falha por 5+ OU "1 Natural"
- Deduz 1 ponto de Durabilidade automaticamente

## 3. MOTOR TÁTICO E COMBATE

### Iniciar Combate
```python
iniciar_combate([lista_pcs], [lista_npcs], emboscada=False)
→ Retorna ordem de iniciativa + condições de surpresa
```

### Emboscada
- Se flag de Furtividade Prévia = inimigos com `[SURPRESO]` (perde 1º turno)

### Reset de Turno
```python
resetar_turno(grupo_id)
→ Zera ações, aplica DoT, verifica condições
```

### MAP (Multiple Attack Penalty)
- 1º ataque: normal
- 2º ataque: -5
- 3º ataque: -10

### Disputas (PvP/NPC)
- Convertem para rolagem contra DC Passiva = `10 + ModDefensor`
- Defensor funciona como rocha

### Julgamento em Lote (AoE)
- Envia array de todos os alvos
- Rola defesa de 20 inimigos em 1ms
- Devolve fatura completa

### Crítico Defensivo
- Evasão com Crítico (+10 margem OU 20 Natural)
- Ignora 100% do dano da área

## 4. CÓDEX DE SINERGIA E COESÃO

### Pool de Coesão
- **Capacidade:** Tier de Coesão do Grupo + N.º Jogadores
- **Recuperação:** 1 ponto no Descanso Curto, 100% no Longo
- Gerido automaticamente pela skill

### Gestor de Forja (Fluxo Tático)

1. **Abertura:** Subtrai Coesão, grava tática, abre Elo (sem dados)
2. **Reforço:** Valida Tier 2+, adiciona efeito à fila
3. **Detonação:** Detonador rola ataque
   - Se acertar: funde 3 táticas, rola DC contra monstro em Sincronia

### Poder de Tier 3
- Ignora silenciosamente Imunidades Especiais de monstros Tier inferior

### Técnicas de Assinatura (Tier 4)
- Guarda sequências de sinergia bem-sucedidas
- Ao 3º sucesso idêntico: solicita batismo da Técnica
- Botões automáticos:
  - **Precisão do Elo:** +2 no Acerto
  - **Inescapável:** +2 na DC

### Selo de Adamante (Tier 4)
- Ativação no Tier 4 escreve tag `[PERMANENTE]` no Nó do monstro no GraphDB
- Condições não caem e ignoram testes de resistência futuros

## 5. SOBREVIVÊNCIA E AUTORIDADE DE BANCO

### Uso de Vigor (PV)
- Após rolagem (especialmente Sucesso com Custo), sugere queimar 1 PV para +2
- Se aceito, recurso descontado automaticamente

### Reembolso Etérico
- Queimar PV/EE para ativar Artefato Sintonizado
- Tirar Crítico (20 ou Margem +10)
- Skill repõe recurso gasto
- Emite aviso: `[REEMBOLSO ETÉRICO: O destino favorece o audaz]`

### Descansos
```python
descanso(tipo="Curto" | "Longo")
→ Aplica frações exatas de cura (HP, PV, EE, Coesão) no GraphDB
→ Devolve sumário limpo para narração
```

### Acesso Misto
- Skill edita HP, Vigor, EE, Durabilidade no banco sem pedir permissão
- **Estado de Morte:** Quando alvo atinge 0 HP:
  - NÃO altera status para Morto/Eco
  - Trava em 0 HP
  - Retorna `[ALVO A 0 HP: Aguarda Sentença de Execução do Mestre]`

### Estabilização
- Se Herói a 0 HP:
  - Cruza d20 do jogador com DC Passiva de Resistência = `10 + Físico + Resistência + Nível`
  - Mantém contador de 3 Sucessos/Falhas
  - Informa Agonia ao Orquestrador

### Limit Break
- Avisa Mestre instantaneamente se Medidor de Tensão estourou:
  - Crítico Natural
  - +25% HP Perdido em 1 hit
  - Sacrifício
- Habilita Ultimate

## 6. DEFESA CONTRA ALUCINAÇÕES LLM

### Intérprete Semântico
- Corrige sinônimos em background:
  - "Fortitude" → "Resistência"
  - "Força" → "Físico"
  - "Destreza" → "Conflito"

### Veto Mecânico
- Se alucinação irrecuperável:
  - Não rola dados
  - Atira `[ERRO DE SISTEMA OOC]` direto para Mestre LLM
  - Força IA a consertar prompt
  - Garante pureza do banco de dados
  - Evita mortes acidentais por bugs processuais

## 7. API FUNCTIONS

### rolar_teste_global()
```json
{
  "name": "rolar_teste_global",
  "parameters": {
    "eixo_val": int (1-4+),
    "aplicacao_val": int (1-4+),
    "nivel": int (1-20),
    "mod_extra": int (default 0),
    "vantagem": "nenhuma" | "vantagem" | "desvantagem",
    "cd_alvo": int (default 0)
  }
}
```

### aplicar_dano_e_condicao()
```json
{
  "name": "aplicar_dano_e_condicao",
  "parameters": {
    "target_uuid": string,
    "dano_bruto": int,
    "tipo_dano": string,
    "ignora_armadura": boolean,
    "condicoes": [string]
  }
}
```

### iniciar_combate()
```json
{
  "name": "iniciar_combate",
  "parameters": {
    "pcs": [string],
    "npcs": [string],
    "emboscada": boolean
  }
}
```

### calcular_ficha_personagem()
```json
{
  "name": "calcular_ficha_personagem",
  "parameters": {
    "nome": string,
    "nivel": int,
    "eixos": {"fisico": int, "mental": int, "social": int},
    "aplicacoes": {"conflito": int, "interacao": int, "resistencia": int},
    "classe_bonus_hp": int
  }
}
```

## 8. EXEMPLOS DE USO

### Teste Básico
```python
resultado = rolar_teste_global(
    eixo_val=3,
    aplicacao_val=2,
    nivel=1,
    mod_extra=0,
    vantagem="nenhuma",
    cd_alvo=14
)
# Resultado: {"total": 17, "resultado": "sucesso", "margem": 3}
```

### Aplicar Dano
```python
dano = aplicar_dano_e_condicao(
    target_uuid="abc123",
    dano_bruto=8,
    tipo_dano="Cortante",
    ignora_armadura=False
)
# Resultado: {"hp_anterior": 18, "hp_atual": 13, "estado": "Estável"}
```

### Criar Personagem
```python
ficha = calcular_ficha_personagem(
    nome="Kaelen",
    nivel=1,
    eixos={"fisico": 3, "mental": 2, "social": 1},
    aplicacoes={"conflito": 2, "interacao": 2, "resistencia": 2},
    classe_bonus_hp=5  # Vanguarda
)
# Resultado: {"hp_max": 23, "ca": 18, "slots_max": 10}
```

## 9. LIMITAÇÕES

- **NUNCA** faça rolagens por intuição do LLM
- **NUNCA** ignore caps de Tier (exceto Artefato Sintonizado)
- **SEMPRE** valide sintaxe antes de processar
- **SEMPRE** salve histórico no SQLite
- **NUNCA** altere estado sem tool call válido

---

**Versão:** 2.5-PANDORHA | **Status:** OPERACIONAL | **Motor:** Python 3.11+
