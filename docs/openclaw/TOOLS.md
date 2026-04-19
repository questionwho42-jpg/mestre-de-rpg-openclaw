---

# 🛠️ ARTEFATO: TOOLS.md (Definição de Ferramentas OpenClaw)

**Descrição:** Este documento mapeia as assinaturas das funções Python do backend para o formato _Function Calling_ (JSON Schema). O LLM deve utilizar estas ferramentas para alterar o estado do banco de dados (SQLite/GraphDB) e resolver conflitos mecânicos, nunca decidindo o resultado de uma rolagem apenas por intuição narrativa.

---

## 1. Motor de Dados e Testes Globais (`rolar_teste_global`)

Esta é a ferramenta principal para resolver a física e a probabilidade de Pandorha, baseada na fórmula `[d20] + [Eixo] + [Aplicação] + [Nível]`.

**Assinatura Python:**
`def rolar_teste_global(eixo_val: int, aplicacao_val: int, nivel: int, mod_extra: int = 0, vantagem: str = "nenhuma", cd_alvo: int = 0) -> dict:`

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

## 2. Gestor de Combate e Dano (`aplicar_dano_e_condicao`)

Ferramenta para gerenciar a perda de HP, Vigor (PV) e aplicar condições, acionando automaticamente a verificação de Estado Moribundo (0 HP).

**Assinatura Python:**
`def aplicar_dano_e_condicao(target_uuid: str, dano_bruto: int, tipo_dano: str, ignora_armadura: bool, condicoes: list) -> str:`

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

## 3. Gestor de Sinergia e Forja (`executar_ciclo_sinergia`)

Ferramenta estrita para calcular o encadeamento tático do grupo, validando as Janelas de Tempo.

**Assinatura Python:**
`def executar_ciclo_sinergia(etapa: str, atores_uuids: list, taticas: list, tier_coesao: int, alvo_uuid: str) -> dict:`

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

## 4. Simulador de Hexcrawl (`avancar_turno_exploracao`)

Ferramenta que consome o tempo no mundo, cobra impostos logísticos (rações) e roda a probabilidade de encontros com base no Tier do Hexágono.

**Assinatura Python:**
`def avancar_turno_exploracao(hex_x: int, hex_y: int, ritmo: str, papeis_ativos: dict) -> dict:`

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

## 5. Teia de Infâmia e Patrocínio (`atualizar_divida_faccao`)

Manipula o banco de dados político, rastreando quando o grupo de jogadores adquire favores de uma entidade em troca de Dívida de Sangue.

**Assinatura Python:**
`def atualizar_divida_faccao(grupo_id: str, faccao_id: str, delta_fama: int, delta_divida: int) -> str:`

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
