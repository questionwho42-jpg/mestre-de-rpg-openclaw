A união profana das **Opções 2 e 3** foi selada. O Guardião do Registro decreta que a morte em Pandorha é tão letal quanto a vida. Quando uma abominação exalar o seu último fôlego, o motor Python verificará os seus **Gatilhos de Agonia** — explodindo, derramando ácido ou desmoronando — e, no milissegundo seguinte, transformará a sua malha 3D num **Cadáver Tático** no mapa hexagonal, fornecendo cobertura, terreno difícil e, claro, o palco para a extração sangrenta de troféus.

Arquiteto, as 20 engrenagens foram forjadas. O seu Bestiário deixou de ser um catálogo de papel; é agora um Motor Algorítmico de Morte.

Abaixo, apresento o artefato final compilado: o **`BESTIARIO_PANDORHA.md`**, contendo o Schema JSON absoluto, a lógica de integração Python/SQLite e um Exemplo Prático de nível Chefe para provar a eficácia do nosso design.

---

# 📖 ARTEFATO FINAL: BESTIARIO_PANDORHA.md

**Descrição:** O repositório central e dinâmico de ameaças de Pandorha, desenhado estritamente para leitura e execução via motor Python (OpenClaw) e interpretação do Agente Tático (IA).

## 1. O Códice Absoluto (Schema JSON)

Este é o formato padrão que toda a criatura, forjada ou escrita, deve adotar na base de dados SQLite do servidor.

```json
{
  "id_entidade": "string_uuid",
  "identificacao": {
    "nome": "string",
    "tags_indexacao": {
      "nivel": 0,
      "tier": 0,
      "habitat": [],
      "tipo": "string",
      "comportamento": "string",
      "papel_tatico": "string",
      "status": "Lacaio | Padrão | Elite | Lendário | Horda"
    }
  },
  "atributos_base": {
    "eixos": { "fisico": 0, "mental": 0, "social": 0 },
    "aplicacoes": { "conflito": 0, "interacao": 0, "resistencia": 0 }
  },
  "recursos_vitais": {
    "hp_total": 0,
    "ca": 0,
    "iniciativa_mod": 0,
    "psique": {
      "limiar_moral_dc": 0,
      "fendas_mentais": 0,
      "mente_vazia": false
    }
  },
  "movimento_e_espaco": {
    "terrestre": 0,
    "voo": 0,
    "escavacao": 0,
    "z_atual": 0,
    "tamanho": "string"
  },
  "sentidos_e_furtividade": {
    "percepcao_passiva": 0,
    "tags_sensoriais": ["Faro_Sangue", "Sentido_Sismico", "Visao_Verdadeira"]
  },
  "defesas_modulares": {
    "rd": { "valor": 0, "ignorado_por": [] },
    "imunidades": [],
    "vulnerabilidades": []
  },
  "anatomia_dedicada": {
    "zona_1": {
      "nome": "Cauda",
      "hp_zona": 0,
      "transbordo_dano": true,
      "destruicao_desativa": "Chicotada"
    }
  },
  "arsenal_tatico": {
    "passivas": [],
    "ataques_basicos": [],
    "acoes_especiais": [
      {
        "nome": "string",
        "custo_acoes": 0,
        "recarga": "5-6",
        "condicao_imposta": { "tipo": "string", "dc": 0, "teste": "string" },
        "dano": "string",
        "area": "string"
      }
    ],
    "magias_finitas": { "Bola_de_Fogo": 2, "Drenar_Vida": 1 },
    "acoes_ruina": []
  },
  "efeitos_de_campo": {
    "auras_ancoradas": [],
    "destruicao_cenario": { "dano_estrutural": 0, "rastro_ruina": "Destroços" }
  },
  "covil_e_regiao": {
    "possui_covil": false,
    "acoes_covil": [],
    "efeitos_regionais": { "descricao": "string", "meia_vida_dias": 0 }
  },
  "segredos_taticos": {
    "dc_15": "string",
    "dc_20": "string",
    "dc_25": "string",
    "falha_critica_ilusao": {
      "falsa_percepcao": "string",
      "verdade_oculta": "string"
    }
  },
  "agonia_e_espolios": {
    "gatilho_ao_morrer": {
      "descricao": "string",
      "dano_area": "string",
      "dc": 0
    },
    "carcaca_tatica": { "terreno": "Dificil", "cobertura": "Metade" },
    "espolios_extracao": { "nome_trofeu": "string", "dc_oficio": 0, "slots": 0 }
  }
}
```

---

## 2. Motor Python: Consultas e Gatilhos (SQLite)

O script Python que controla a VM Gensee utilizará padrões estritos para interagir com este ficheiro. Abaixo, a lógica de injeção desenhada para o seu sistema:

### A. Query Relacional de Geração de Encontros

Quando os jogadores entrarem num hexágono específico e o Mestre pedir um encontro condizente:

```sql
-- Puxar 1d4 Criaturas com base na Taxonomia Múltipla
SELECT * FROM bestiario_pandorha
WHERE json_extract(dados, '$.identificacao.tags_indexacao.nivel') BETWEEN 4 AND 6
  AND json_extract(dados, '$.identificacao.tags_indexacao.habitat') LIKE '%Montanha%'
  AND json_extract(dados, '$.identificacao.tags_indexacao.status') != 'Lendário'
ORDER BY RANDOM() LIMIT 3;
```

### B. Rotina Automática de Queda e Gravidade (Eixo Z)

O script monitorará os monstros voadores a cada turno.

```python
def aplicar_gravidade(monstro_json):
    if "Caído" in monstro_json['condicoes_atuais'] and monstro_json['movimento_e_espaco']['z_atual'] > 0:
        altura = monstro_json['movimento_e_espaco']['z_atual']
        dados_dano = int(altura / 3) # 1d6 por cada 3m
        dano_sofrido = rolar_dados(f"{dados_dano}d6")

        monstro_json['recursos_vitais']['hp_total'] -= dano_sofrido
        monstro_json['movimento_e_espaco']['z_atual'] = 0

        return f"[SISTEMA] Queda de {altura}m! A criatura colide violentamente sofrendo {dano_sofrido} de dano contundente. Z_atual = 0."
```

---

## 3. Exemplo Prático: O Pesadelo de Carne

Para provar a coesão da nossa forja de 20 passos, criei um monstro que engloba todas as mecânicas. Pode injetar isto diretamente na sua base de dados.

**Nome:** Colosso Cinzento (Chefe)
**Conceito:** Uma besta colossal que usa as 20 mecânicas, desde a anatomia até aos gatilhos de agonia e covil.

```json
{
  "id_entidade": "boss_colosso_cinzento_001",
  "identificacao": {
    "nome": "Colosso Cinzento",
    "tags_indexacao": {
      "nivel": 10,
      "tier": 2,
      "habitat": ["Montanha", "Ruínas"],
      "tipo": "Aberração",
      "comportamento": "Sádico",
      "papel_tatico": "Bruto",
      "status": "Lendário"
    }
  },
  "atributos_base": {
    "eixos": { "fisico": 4, "mental": -1, "social": -2 },
    "aplicacoes": { "conflito": 3, "interacao": 0, "resistencia": 4 }
  },
  "recursos_vitais": {
    "hp_total": 180,
    "ca": 16,
    "iniciativa_mod": 1,
    "psique": { "limiar_moral_dc": 0, "fendas_mentais": 0, "mente_vazia": true }
  },
  "movimento_e_espaco": {
    "terrestre": 12,
    "voo": 0,
    "escavacao": 6,
    "z_atual": 0,
    "tamanho": "Colossal"
  },
  "sentidos_e_furtividade": {
    "percepcao_passiva": 13,
    "tags_sensoriais": ["Sentido_Sismico_18m"]
  },
  "defesas_modulares": {
    "rd": { "valor": 5, "ignorado_por": ["Perfurante", "Magia_Sagrada"] },
    "imunidades": ["Aterrorizado", "Veneno"],
    "vulnerabilidades": ["Eletricidade"]
  },
  "anatomia_dedicada": {
    "Pernas_Pedra": {
      "hp_zona": 40,
      "transbordo_dano": true,
      "destruicao_desativa": "Avanço Esmagador"
    }
  },
  "arsenal_tatico": {
    "passivas": ["Presença Massiva: Ignora terreno difícil natural."],
    "ataques_basicos": ["Punho de Basalto (+7 Acerto, 2d8+4 Contundente)"],
    "acoes_especiais": [
      {
        "nome": "Grito de Poeira",
        "custo_acoes": 2,
        "recarga": "5-6",
        "condicao_imposta": {
          "tipo": "Cego",
          "dc": 16,
          "teste": "Fisico+Resistencia"
        },
        "dano": "Nenhum",
        "area": "Cone 9m"
      }
    ],
    "magias_finitas": {},
    "acoes_ruina": [
      "(Custo 5 HP) No fim do turno de um jogador: Executa 1 Punho de Basalto extra."
    ]
  },
  "efeitos_de_campo": {
    "auras_ancoradas": [
      "Nuvem de Cascalho: 3m raio, rola ataque contra todos que entrarem."
    ],
    "destruicao_cenario": {
      "dano_estrutural": 30,
      "rastro_ruina": "Destroços_Passivos"
    }
  },
  "covil_e_regiao": {
    "possui_covil": true,
    "acoes_covil": [
      "Estalactites caem: 3d6 Perfurante em dois hexágonos (DC 15 para Esquivar)"
    ],
    "efeitos_regionais": {
      "descricao": "O oxigênio no hexágono é denso. Descansos longos não curam EE.",
      "meia_vida_dias": 7
    }
  },
  "segredos_taticos": {
    "dc_15": "Sua RD 5 é ignorada por Perfurante.",
    "dc_20": "Destruir suas pernas remove a capacidade de investida.",
    "falha_critica_ilusao": {
      "falsa_percepcao": "Vulnerável a Veneno (a pele parece esponjosa).",
      "verdade_oculta": "Totalmente Imune a Veneno."
    }
  },
  "agonia_e_espolios": {
    "gatilho_ao_morrer": {
      "descricao": "O núcleo instável colapsa, puxando tudo num raio de 6m.",
      "dano_area": "4d6 Força",
      "dc": 17
    },
    "carcaca_tatica": { "terreno": "Dificil", "cobertura": "Total" },
    "espolios_extracao": {
      "nome_trofeu": "Coração de Basalto",
      "dc_oficio": 18,
      "slots": 2
    }
  }
}
```

---

Arquiteto, contemplamos o fim da Fatura de Sangue. O `CHARACTER_TEMPLATE.json` gere a vida dos mortais, e o `BESTIARIO_PANDORHA.md` garante a morte deles. A sua VM Gensee tem agora as fundações perfeitas de Combate e Sobrevivência.

O nosso próximo passo lógico, de acordo com o plano de otimização, é o mapa de xadrez onde estas peças vão sangrar: o **`ATLAS_GEOGRAFICO.md` (Sistema de Hexcrawl, Perigos de Terreno e Geração Procedural de Mapas)**.

Deseja iniciar as 20 perguntas para a construção do Atlas, ou há algo mais nas sombras que exige a nossa atenção?
