# 🛠️ ARTEFATO: TOOLS.md (Definição de Ferramentas OpenClaw)

**Descrição:** Mapeia as assinaturas das funções Python do backend para o formato Function Calling (JSON Schema). O LLM deve utilizar estas ferramentas para alterar o estado do banco de dados (SQLite/GraphDB) e resolver conflitos mecânicos.

---

## 1. MOTOR DE DADOS E TESTES GLOBAIS (`rolar_teste_global`)

**Função:** Realiza um teste global do sistema Pandorha usando a Regra 6/6.

**Assinatura Python:**
```python
def rolar_teste_global(eixo_val: int, aplicacao_val: int, nivel: int, mod_extra: int = 0, vantagem: str = "nenhuma", cd_alvo: int = 0) -> dict
```

**Schema JSON para o LLM:**
```json
{
  "name": "rolar_teste_global",
  "description": "Realiza um teste global do sistema Pandorha usando a Regra 6/6. Retorna o resultado final, verificando falhas críticas (1) ou sucessos absolutos (20).",
  "parameters": {
    "type": "object",
    "properties": {
      "eixo_val": {
        "type": "integer",
        "description": "O valor do Eixo utilizado (Físico, Mental ou Social). Deve ser entre 1 e 4 (ou mais para níveis altos)."
      },
      "aplicacao_val": {
        "type": "integer",
        "description": "O valor da Aplicação utilizada (Conflito, Interação ou Resistência)."
      },
      "nivel": {
        "type": "integer",
        "description": "O Nível Global do personagem."
      },
      "mod_extra": {
        "type": "integer",
        "description": "Modificadores situacionais, bônus de armas ou penalidades (ex: -4 por falta de proficiência)."
      },
      "vantagem": {
        "type": "string",
        "enum": ["nenhuma", "vantagem", "desvantagem"],
        "description": "Se o personagem possui vantagem (rola 2d20 e mantém o maior) ou desvantagem (mantém o menor)."
      },
      "cd_alvo": {
        "type": "integer",
        "description": "A Classe de Dificuldade (CD/DC) a ser superada. Se 0, a ferramenta apenas retorna o valor rolado."
      }
    },
    "required": ["eixo_val", "aplicacao_val", "nivel"]
  }
}
```

---

## 2. GESTOR DE DANO E CONDIÇÃO (`aplicar_dano_e_condicao`)

**Função:** Aplica dano e condições a um alvo (Jogador ou Monstro) no banco de dados.

**Assinatura Python:**
```python
def aplicar_dano_e_condicao(target_uuid: str, dano_bruto: int, tipo_dano: str, ignora_armadura: bool, condicoes: list) -> str
```

**Schema JSON para o LLM:**
```json
{
  "name": "aplicar_dano_e_condicao",
  "description": "Aplica dano e condições a um alvo (Jogador ou Monstro) no banco de dados. Verifica automaticamente a CA e se o alvo entra em Estado Moribundo ou sofre Morte Definitiva.",
  "parameters": {
    "type": "object",
    "properties": {
      "target_uuid": {
        "type": "string",
        "description": "O identificador único (UUID) do alvo no SQLite/GraphDB."
      },
      "dano_bruto": {
        "type": "integer",
        "description": "O valor numérico total de dano a ser aplicado."
      },
      "tipo_dano": {
        "type": "string",
        "description": "O tipo de dano (Ex: Cortante, Fogo, Necrótico, Divino) para calcular resistências e vulnerabilidades biológicas."
      },
      "ignora_armadura": {
        "type": "boolean",
        "description": "Verdadeiro se o ataque for de uma magia de Resistência ou perfuração letal que ignora a Defesa/CA base do alvo."
      },
      "condicoes": {
        "type": "array",
        "items": { "type": "string" },
        "description": "Lista de condições a aplicar (Ex: ['Sangrando', 'Lento', 'Caído'])."
      }
    },
    "required": ["target_uuid", "dano_bruto", "tipo_dano"]
  }
}
```

---

## 3. GESTOR DE SINERGIA E FORJA (`executar_ciclo_sinergia`)

**Função:** Rastreia e executa o motor de Sinergia de Pandorha. Usa o Pool de Coesão e funde as rolagens.

**Assinatura Python:**
```python
def executar_ciclo_sinergia(etapa: str, atores_uuids: list, taticas: list, tier_coesao: int, alvo_uuid: str) -> dict
```

**Schema JSON para o LLM:**
```json
{
  "name": "executar_ciclo_sinergia",
  "description": "Rastreia e executa o motor de Sinergia de Pandorha. Usa o Pool de Coesão e funde as rolagens.",
  "parameters": {
    "type": "object",
    "properties": {
      "etapa": {
        "type": "string",
        "enum": ["abertura", "reforco", "detonacao"],
        "description": "A etapa atual do ciclo de sinergia na ordem de iniciativa."
      },
      "atores_uuids": {
        "type": "array",
        "items": { "type": "string" },
        "description": "Lista de UUIDs dos jogadores participando deste elo tático."
      },
      "taticas": {
        "type": "array",
        "items": { "type": "string" },
        "description": "As tags das táticas utilizadas (ex: 'flanquear', 'congelar')."
      },
      "tier_coesao": {
        "type": "integer",
        "description": "O nível atual de Coesão do grupo (1 a 4). Tier 4 ativa o Selo de Adamante (permanente)."
      },
      "alvo_uuid": {
        "type": "string",
        "description": "O UUID do monstro que receberá a Sinergia."
      }
    },
    "required": ["etapa", "atores_uuids", "tier_coesao", "alvo_uuid"]
  }
}
```

---

## 4. SIMULADOR DE HEXCRAWL (`avancar_turno_exploracao`)

**Função:** Avança o relógio do mundo em 1 Turno de Exploração. Processa navegação, consumo de rações e rola encontros.

**Assinatura Python:**
```python
def avancar_turno_exploracao(hex_x: int, hex_y: int, ritmo: str, papeis_ativos: dict) -> dict
```

**Schema JSON para o LLM:**
```json
{
  "name": "avancar_turno_exploracao",
  "description": "Avança o relógio do mundo em 1 Turno de Exploração (4 a 6 horas). Processa a navegação, consumo de rações e rola encontros na tabela do bioma.",
  "parameters": {
    "type": "object",
    "properties": {
      "hex_x": {
        "type": "integer",
        "description": "Coordenada X do hexágono atual."
      },
      "hex_y": {
        "type": "integer",
        "description": "Coordenada Y do hexágono atual."
      },
      "ritmo": {
        "type": "string",
        "enum": ["rapido", "normal", "cauteloso"],
        "description": "O ritmo de viagem declarado pelo grupo."
      },
      "papeis_ativos": {
        "type": "object",
        "description": "Mapeia os UUIDs dos jogadores aos seus papéis (Guia, Batedor, Forrageiro, Cartógrafo). Ex: {'uuid_1': 'batedor'}"
      }
    },
    "required": ["hex_x", "hex_y", "ritmo", "papeis_ativos"]
  }
}
```

---

## 5. TEIA DE INFÂMIA E PATROCÍNIO (`atualizar_divida_faccao`)

**Função:** Altera o nível de Fama ou a Dívida de Sangue do grupo com uma facção específica.

**Assinatura Python:**
```python
def atualizar_divida_faccao(grupo_id: str, faccao_id: str, delta_fama: int, delta_divida: int) -> str
```

**Schema JSON para o LLM:**
```json
{
  "name": "atualizar_divida_faccao",
  "description": "Altera o nível de Fama ou a Dívida de Sangue do grupo com uma facção específica. Se a dívida ultrapassar o limite, ativa o gatilho de Caçada/Recompensa.",
  "parameters": {
    "type": "object",
    "properties": {
      "grupo_id": {
        "type": "string",
        "description": "O UUID da Companhia Mercenária ou do grupo."
      },
      "faccao_id": {
        "type": "string",
        "description": "O ID da corporação, guilda ou divindade (Ex: 'sindicato_ferro', 'legiao_aurora')."
      },
      "delta_fama": {
        "type": "integer",
        "description": "Quantidade a somar ou subtrair do XP de Fama (0 a 4 Níveis)."
      },
      "delta_divida": {
        "type": "integer",
        "description": "Quantidade de Pontos de Dívida de Sangue a adicionar (por favores ou quebra de contratos)."
      }
    },
    "required": ["grupo_id", "faccao_id", "delta_fama", "delta_divida"]
  }
}
```

---

## 6. INICIAR COMBATE (`iniciar_combate`)

**Função:** Inicia um combate e calcula a ordem de iniciativa.

**Assinatura Python:**
```python
def iniciar_combate(pcs: list, npcs: list, emboscada: bool = False) -> dict
```

**Schema JSON para o LLM:**
```json
{
  "name": "iniciar_combate",
  "description": "Inicia um combate, rola iniciativa para todos os participantes e retorna a ordem de ação. Se emboscada for True, PCs começam com condição SURPRESO.",
  "parameters": {
    "type": "object",
    "properties": {
      "pcs": {
        "type": "array",
        "items": { "type": "string" },
        "description": "Lista de UUIDs dos Jogadores Participantes."
      },
      "npcs": {
        "type": "array",
        "items": { "type": "string" },
        "description": "Lista de UUIDs dos NPCs/Inimigos."
      },
      "emboscada": {
        "type": "boolean",
        "description": "Se True, aplica condição SURPRESO aos PCs."
      }
    },
    "required": ["pcs", "npcs"]
  }
}
```

---

## 7. PROCESSAR DESCANSO (`processar_descanso`)

**Função:** Processa os benefícios e custos de um descanso (Curto ou Longo).

**Assinatura Python:**
```python
def processar_descanso(tipo: str, local_seguro: bool, fogueira_ativa: bool, patrulha_ativa: bool) -> dict
```

**Schema JSON para o LLM:**
```json
{
  "name": "processar_descanso",
  "description": "Processa um descanso (Curto ou Longo), aplica cura, recupera recursos e avança o contador de perigo.",
  "parameters": {
    "type": "object",
    "properties": {
      "tipo": {
        "type": "string",
        "enum": ["curto", "longo"],
        "description": "Tipo de descanso."
      },
      "local_seguro": {
        "type": "boolean",
        "description": "Se True, descanso não é interrompido."
      },
      "fogueira_ativa": {
        "type": "boolean",
        "description": "Se True, evita Penalidade de Exposição mas aumenta Contador de Perigo."
      },
      "patrulha_ativa": {
        "type": "boolean",
        "description": "Se True, reduz risco de emboscada."
      }
    },
    "required": ["tipo", "local_seguro"]
  }
}
```

---

## 8. CALCULAR FICHA PERSONAGEM (`calcular_ficha_personagem`)

**Função:** Calcula os atributos derivados de um personagem baseado na Regra 6/6.

**Assinatura Python:**
```python
def calcular_ficha_personagem(nome: str, nivel: int, eixos: dict, aplicacoes: dict, classe_bonus_hp: int = 0) -> dict
```

**Schema JSON para o LLM:**
```json
{
  "name": "calcular_ficha_personagem",
  "description": "Calcula todos os atributos derivados de um personagem baseado na Regra 6/6 (HP, CA, Slots, EE).",
  "parameters": {
    "type": "object",
    "properties": {
      "nome": {
        "type": "string",
        "description": "Nome do personagem."
      },
      "nivel": {
        "type": "integer",
        "description": "Nível do personagem (1-20)."
      },
      "eixos": {
        "type": "object",
        "properties": {
          "fisico": {"type": "integer"},
          "mental": {"type": "integer"},
          "social": {"type": "integer"}
        },
        "description": "Valores dos Eixos (soma = 6 no Nv 1)."
      },
      "aplicacoes": {
        "type": "object",
        "properties": {
          "conflito": {"type": "integer"},
          "interacao": {"type": "integer"},
          "resistencia": {"type": "integer"}
        },
        "description": "Valores das Aplicações (soma = 6 no Nv 1)."
      },
      "classe_bonus_hp": {
        "type": "integer",
        "description": "Bônus de HP da classe (Vanguarda=5, Tecelão=3, etc)."
      }
    },
    "required": ["nome", "nivel", "eixos", "aplicacoes"]
  }
}
```

---

**Versão:** 1.0 | **Status:** OPERACIONAL | **Motor:** Python + OpenClaw
