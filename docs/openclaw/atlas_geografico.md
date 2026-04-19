---

# 🗺️ ARTEFATO FINAL: ATLAS_GEOGRAFICO.md

**Descrição:** O sistema central de Hexcrawl, sobrevivência e simulação ambiental. Este documento rege como o motor Python interpreta o mapa hexagonal, o clima, a logística e a exploração de masmorras.

## 1. O Cérebro do Mundo (Schema JSON de Hexágono)

Cada coordenada do mapa em Pandorha é um objeto complexo que armazena desde a dureza do solo até a memória do clima.

```json
{
  "hex_id": "COORD_X_Y",
  "bioma_base": "Floresta | Montanha | Pântano | Deserto | Planície",
  "topografia": {
    "elevacao_z": 0,
    "acessibilidade": "Livre | Equipamento_Necessario | Bloqueado",
    "visibilidade_passiva": 12
  },
  "matriz_sobrevivencia": {
    "dc_navegacao": 14,
    "multiplicador_tempo": 1.0,
    "multiplicador_consumo_racao": 1.0,
    "recursos": {
      "capacidade_caca": 20,
      "agua_potavel": "Abundante",
      "lenha": 15,
      "taxa_regeneracao": "0.1/dia"
    }
  },
  "clima_e_estacoes": {
    "historico_termico": "Frio",
    "variacao_sazonal": "Inverno_Rigoroso",
    "efeito_atual": "Nenhum",
    "bloqueio_clima_extremo": false
  },
  "infraestrutura_e_caminhos": {
    "possui_estrada": true,
    "tipo_estrada": "Imperial",
    "status_pontes": "Funcional",
    "seguranca_social": "Alta | Media | Baixa"
  },
  "pontos_interesse_instanciados": [
    {
      "id_dungeon": "string_id",
      "tipo": "Ruína | Caverna | Torre",
      "status": "Não_Visitado | Explorando | Limpo",
      "timestamp_ultima_visita": 0,
      "protocolo_alerta": { "nivel": 0, "barricadas": false }
    }
  ],
  "ecossistema_e_faccoes": {
    "faccao_dominante": "Nenhuma",
    "influencia_ruina": 0.0,
    "predador_ativo": {
      "id_monstro": "string",
      "relogio_tensao": 1,
      "falsa_trilha_ativa": false
    }
  },
  "anomalias_magicas": {
    "tipo": "Nenhuma | Magia_Morta | Caos_Selvagem",
    "regras_locais": { "permitir_magia": true, "caos_chance": 0.0 }
  },
  "registro_de_cicatrizes": {
    "foi_alterado": false,
    "origem_dano": "Nenhum",
    "descricao_historica": ""
  },
  "deck_eventos": ["id_evento_1", "id_evento_2"]
}
```

---

## 2. Regras de Execução do Motor (Lógica Python)

### A. O Ciclo do Acampamento (Contador de Perigo)

O motor Python executará o sistema de repouso baseado no **Contador de Perigo**. Abaixo está o simulador tático para o Mestre da IA.

O sistema de acampamento exige que os jogadores convertam tempo extra em **Ações de Acampamento**. O Contador de Perigo dita a probabilidade de emboscada.

```python
# Lógica simplificada do Contador de Perigo
danger_counter = 1
def update_danger(action_failed, campfire_active, patrol_active):
    global danger_counter
    if campfire_active: danger_counter += 2
    if patrol_active: danger_counter -= 2
    if action_failed: danger_counter += 1
    return max(1, danger_counter)
```

### B. Navegação e Desvio Cego

Se o teste de Navegação falhar, o Python move o grupo para um hexágono adjacente aleatório sem notificar os jogadores.

### C. Protocolo de Naufrágio e Queda

- **Queda:** Se o HP da montaria aérea ou o efeito de voo acabar em Z > 0, o dano é de 1d6 por cada 3m.
- **Naufrágio:** Se o HP Estrutural do barco chegar a 0, o grupo perde 50% dos suprimentos e acorda na costa adjacente com a condição `Exausto`.

---

## 3. Exemplo Prático: Hexágono de Floresta Corrompida

Este é um exemplo de um hexágono de Tier 2 (Nível 6-10) que sofreu uma **Cicatriz Matemática** após uma batalha arcana.

```json
{
  "hex_id": "C5_FLORESTA_OESTE",
  "bioma_base": "Floresta",
  "topografia": {
    "elevacao_z": 5,
    "acessibilidade": "Livre",
    "visibilidade_passiva": 14
  },
  "matriz_sobrevivencia": {
    "dc_navegacao": 18,
    "multiplicador_tempo": 2.5,
    "multiplicador_consumo_racao": 1.5,
    "recursos": {
      "capacidade_caca": 5,
      "agua_potavel": "Contaminada",
      "lenha": 8,
      "taxa_regeneracao": "Lenta"
    }
  },
  "clima_e_estacoes": {
    "historico_termico": "Temperado",
    "efeito_atual": "Nevoeiro_Acido",
    "bloqueio_clima_extremo": false
  },
  "infraestrutura_e_caminhos": {
    "possui_estrada": false,
    "status_pontes": "Destruída",
    "seguranca_social": "Baixa"
  },
  "pontos_interesse_instanciados": [
    {
      "id_dungeon": "Tumba_dos_Esquecidos_V2",
      "status": "Explorando",
      "protocolo_alerta": { "nivel": 3, "barricadas": true }
    }
  ],
  "ecossistema_e_faccoes": {
    "faccao_dominante": "Carniçais",
    "predador_ativo": {
      "id_monstro": "Lobo_do_Vazio",
      "relogio_tensao": 14
    }
  },
  "anomalias_magicas": {
    "tipo": "Caos_Selvagem",
    "regras_locais": { "permitir_magia": true, "caos_chance": 0.25 }
  },
  "registro_de_cicatrizes": {
    "foi_alterado": true,
    "origem_dano": "Explosão Etérica (Tier 3)",
    "descricao_historica": "A floresta foi queimada por fogo azul. O solo agora emite radiação arcana."
  }
}
```

---
