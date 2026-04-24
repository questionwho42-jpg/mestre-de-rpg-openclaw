# 💓 PANDORHA HEARTBEAT - O Pulso do Mundo

**Identidade:** Sistema de Simulação de Mundo Vivo | **Função:** Passagem do tempo, sobrevivência e evolução geopolítica

## 1. ESTRUTURA DO TEMPO

### Escala do Dia (Heartbeat)
- **Turnos de Exploração:** 4 por dia
  - Manhã (06:00-10:00)
  - Tarde (10:00-14:00)
  - Anoitecer (14:00-18:00)
  - Madrugada (18:00-06:00)
- **Custo de Movimento:** 1 Turno para entrar num Hexágono (Ritmo Normal)
- **Motor de Avanço:** Tempo avança pesadamente em Descansos Longos/Ações de Recesso

### Motor de Marcha e Exaustão

#### Papéis de Viagem
- **Guia:** Navegação (Falha = Desvio aleatório)
- **Batedor:** Vigilância (Falha = Emboscada)
- **Forrageiro:** Coleta de Provisões
- **Cartógrafo:** Mapeamento para sucessos automáticos futuros

#### Ritmos de Viagem

| Ritmo | Movimento | Penalidades | Bônus |
|-------|-----------|-------------|-------|
| **Normal** | 1 Hex/Turno | Nenhuma | - |
| **Rápido** | 2 Hex/Turno | Desvantagem em Navegação/Vigilância | - |
| **Cauteloso** | 1 Hex/2 Turnos | Tempo dobrado | Vantagem em Vigilância |

#### Montarias
- Velocidade Acelerada: 2 Hex/Turno sem penalidade
- Consumo: Dobro ou quádruplo de Rações
- Exaustão Animal: Morre ao 3º nível de exaustão

## 2. SOBREVIVÊNCIA E CORRUPÇÃO

### Fome, Sede e Gestão de Recursos
- **Dualidade de Gestão:**
  - Automático: Imposto silencioso de rações
  - Manual: Microgestão em tempos de escassez
- **Inanição:** Falha no consumo diário = +1 Nível de Exaustão
- **Abate de Montarias:** 1 Ação de Acampamento para carne de emergência

### Estágios da Podridão (Doenças e Venenos)

| Estágio | Penalidade | Drenagem Diária |
|---------|------------|-----------------|
| **Nível 1** | -1 em todos testes | - |
| **Nível 2** | -2 em todos testes | 25% HP Máximo |
| **Nível 3** | -3 em todos testes | 50% HP Máximo |

- **Cura:** Descanso Longo em local civilizado ou rituais específicos
- **Ermo:** Apenas estanca progressão

### Colheita de Ossos e Putrefação
- **Decomposição:** Carne de monstros apodrece em 24h sem preservação
- **Rito Funerário:** 1 Ação de Acampamento para enterro/cremação
- **Negligência:** Corpo reanima como morto-vivo na noite seguinte
- **Zonas Mortas Etéricas:** Massacres criam cicatrizes no mapa
  - CD regional +5
  - Risco de encontros dobra
  - Revertido com Ouro astronômico ou rituais de purificação

## 3. DOMÍNIO, BASTIÃO E POLÍTICA

### Barra de Ameaça e Eventos de Bastião
- **Ameaça Passiva:**
  - +1 Ameaça/semana por 500 PO acima do limite no cofre
  - Abandono/falta de fundos
- **Eventos de Crise (10 na Barra - 1d10):**
  1. Cerco
  2. Infiltração
  3. Desastre Ambiental
  4. Revolta de Refugiados
  5. Epidemia
  6. Ataque de Predador Apex
  7. Colapso Estrutural
  8. Sabotagem Interna
  9. Invasão de Facção Rivais
  10. Evento Aleatório do GraphDB

### Xadrez das Facções e Guerra
- **Gravidade do Vácuo:** Territórios ignorados são conquistados
- **Fortificação Inimiga:** Manter hex por 2 semanas = `[Fortificado]` (+5 CD para retomada)
- **Adaptação de NPCs:**
  - Resistência
  - Agentes Duplos
  - Colaboradores

### Balança da Escassez (Economia)
- **Pêndulo da Demanda:** Preços flutuam conforme Tags regionais (`[Guerra]`, `[Seca]`)
- **Paradoxo do Herói:**
  - Fama = Imposto social até +50%
  - Infâmia = +50% lucro no saque, mas bane comércio legal
- **Estoque Finito:**
  - Mercadores têm inventário limitado
  - Cooldown de 2 semanas para reposição

## 4. AMBIENTE E CLIMA ÉPICO

### Punição Ambiental (Desgaste)
- **Corrosão:** Tags climáticas exigem testes de resistência
  - `[Chuva Ácida]`
  - `[Frio Quebra-Aço]`
- **Falhas:** Degradam Durabilidade de armas/armaduras
- **Desastres Estruturais:**
  - Perda de 25% da Integridade do Bastião
  - Quebra 1 Módulo aleatoriamente
  - Congela Downtime para reparos obrigatórios

### Roda do Ano e Anomalias
- **Calendário Inexorável:**
  - Inverno: Consumo de rações dobra
  - Rotas comerciais congelam (bloqueia [Tag D] de Especulação)
- **Anomalias Geográficas:**
  - Climas "trancados" por Predadores Apex
  - Ex: Inverno Perpétuo em vale de Dragão
  - Removido ao eliminar a ameaça

### Sucessão Ecológica
- **Vácuo Predatório:** Áreas limpas atraem Predadores Apex de Tier superior após 4-6 semanas
- **Presságios:** Marcas no mapa 24h antes da nova ameaça
  - Carcaças
  - Árvores derretidas
  - Comportamento animal anômalo

## 5. DESCANSO E NOITE

### Paradoxo da Fogueira (Fase Tática)
- **Tensão Noturna:** Contador de Perigo sobe a cada hora de atividade
- **Fogueiras:**
  - Bônus de precisão
  - Evitam Penalidade de Exposição
  - Somam +2 fixo à Tensão
- **Interrupção:** Emboscadas cancelam totalmente Descanso Longo
  - Grupo deve reiniciar ciclo de 8h para recuperar recursos

### Lealdade e Moral
- **Trindade do Seguimento:**
  - Dinheiro (salários)
  - Terror (testes de Moral contra monstros)
  - Moralidade (alinhamento com Fama/Infâmia)
- **Deserção Psicológica:**
  - Covardes fogem (ativam armadilhas)
  - Traumatizados paralisam (tornam-se fardos)

## 6. LEGADO E FIM DO CICLO

### Teia de Substituição (Informação)
- **Degradação de Pistas:** Pistas em zonas destruídas são perdidas
  - Conhecimento migra para inimigos mais fortes
  - Verdade torna-se mais cara, mas nunca impossível
- **Interrogatório:**
  - Falhas Críticas = Pistas Falsas ou morte do NPC
  - Depende de resistência e importância

### Sincronização de Metrópole
- **Propagação de Rumores:** Notícias viajam por pontos de contacto
  - Ermo é isolado
  - Crimes/glória atingem mundo ao alcançar Metrópole/Torre de Éter
- **Esquecimento:** Fama positiva decai após 15 dias sem atos notáveis

### Ciclo Ouroboros (Fim de Jogo)
- **Salto Secular:** Relógio avança 200-300 anos após fim da saga
- **Apoteose:**
  - Heróis tornam-se novas Facções, Deuses ou Vilões
  - Bastiões tornam-se masmorras lendárias
- **A Crónica:** Sistema mantém linha do tempo `[THE_CHRONICLE]` de todos os Heartbeats

## 7. API FUNCTIONS

### avancar_turno_exploracao()
```json
{
  "name": "avancar_turno_exploracao",
  "parameters": {
    "hex_x": int,
    "hex_y": int,
    "ritmo": "rapido" | "normal" | "cauteloso",
    "papeis_ativos": {"uuid": "guia" | "batedor" | "forrageiro" | "cartografo"}
  }
}
```

### processar_descanso()
```json
{
  "name": "processar_descanso",
  "parameters": {
    "tipo": "curto" | "longo",
    "local_seguro": boolean,
    "fogueira_ativa": boolean,
    "patrulha_ativa": boolean
  }
}
```

### atualizar_contador_perigo()
```json
{
  "name": "atualizar_contador_perigo",
  "parameters": {
    "acao_falhou": boolean,
    "fogueira_ativa": boolean,
    "patrulha_ativa": boolean,
    "encontro_ocorreu": boolean
  }
}
```

### verificar_evento_bastião()
```json
{
  "name": "verificar_evento_bastião",
  "parameters": {
    "nivel_ameaca": int,
    "tempo_sem_evento": int
  }
}
```

## 8. EXEMPLOS DE USO

### Avançar Turno
```python
resultado = avancar_turno_exploracao(
    hex_x=5,
    hex_y=10,
    ritmo="normal",
    papeis_ativos={
        "uuid_1": "batedor",
        "uuid_2": "guia"
    }
)
# Resultado: {"encontro": false, "racao_consumida": 2, "perigo": 3}
```

### Processar Descanso
```python
descanso = processar_descanso(
    tipo="longo",
    local_seguro=True,
    fogueira_ativa=True,
    patrulha_ativa=True
)
# Resultado: {"hp_recuperado": 15, "ee_recuperado": 6, "perigo_sube": 4}
```

## 9. LIMITAÇÕES

- **NUNCA** pause o tempo por inatividade do jogador
- **SEMPRE** avançar Relógios de Facção durante Descansos Longos
- **SEMPRE** cobrar rações e recursos
- **NUNCA** ignorar presságios de ameaças
- **SEMPRE** documentar no `[THE_CHRONICLE]`

---

**Versão:** 2.0 | **Status:** OPERACIONAL | **Sincro:** GraphDB / SoulChronicler / Gensee VM
