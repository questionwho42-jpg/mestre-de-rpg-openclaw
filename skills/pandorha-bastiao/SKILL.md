# 🏰 PANDORHA BASTIÃO - SKILL

**Versão:** 1.0 | **Tipo:** Sistema de Downtime | **Domínio:** Bastião/Fortaleza

---

## 📜 DESCRIÇÃO

Skill especializada no sistema de **Bastião** do Pandorha - uma fortaleza ou base operacional que os jogadores podem construir, melhorar e defender durante o downtime.

---

## 🎯 FUNCIONALIDADES

### 1. Construção do Bastião
- Selecionar localização (hex no mapa)
- Definir tipo inicial (Cabana, Torre, Fortaleza)
- Calcular custo inicial em ouro e recursos

### 2. Melhorias
- **Defesas:** Muralhas, Portões, Torres de Vigia
- **Instalações:** Quartéis, Forja, Santuário, Biblioteca
- **Serviços:** Mercado, Estábulo, Porto Secreto

### 3. Manutenção
- Custo semanal de manutenção
- Requerimentos de pessoal (NPCs)
- Risco de ataques/raides

### 4. Benefícios
- Descanso seguro (+bônus de recuperação)
- Armazenamento de itens
- Crafting avançado
- Base para operações

---

## 🛠️ FERRAMENTAS (TOOLS)

### `criar_bastiao`
Cria um novo bastião para o grupo.

```json
{
  "nome": "Fortaleza da Aurora",
  "localizacao_hex": [12, -5],
  "tipo": "Torre",
  "dono_uuid": "uuid_do_personagem"
}
```

### `melhorar_bastiao`
Adiciona uma melhoria ao bastião.

```json
{
  "bastiao_id": "fort_001",
  "melhoria": "Muralha de Pedra",
  "custo_ouro": 500,
  "tempo_dias": 14
}
```

### `manter_bastiao`
Processa manutenção semanal.

```json
{
  "bastiao_id": "fort_001",
  "pessoal_disponivel": 5
}
```

### `atacar_bastiao`
Resolve um ataque ao bastião.

```json
{
  "bastiao_id": "fort_001",
  "forca_invasora": 50,
  "tipo_invasor": "Bandidos"
}
```

---

## 📊 DADOS ARMAZENADOS (SQLite)

### Tabela: `bastioes`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| id | TEXT | ID único do bastião |
| nome | TEXT | Nome do bastião |
| tipo | TEXT | Cabana/Torre/Fortaleza |
| hex_x | INTEGER | Coordenada X no mapa |
| hex_y | INTEGER | Coordenada Y no mapa |
| dono_uuid | TEXT | UUID do dono |
| nivel_defesa | INTEGER | Nível de defesa (1-10) |
| ouro_armazenado | INTEGER | Ouro no cofre |
| suprimentos | INTEGER | Dias de suprimento |
| criado_em | DATETIME | Data de criação |

### Tabela: `melhorias_bastiao`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| bastiao_id | TEXT | FK para bastioes |
| tipo | TEXT | Tipo de melhoria |
| nivel | INTEGER | Nível da melhoria |
| instalada_em | DATETIME | Data de instalação |

---

## 🎲 REGRAS DO BASTIÃO

### Custos de Construção
| Tipo | Custo Ouro | Tempo |
|------|------------|-------|
| Cabana | 100 PO | 3 dias |
| Torre | 500 PO | 14 dias |
| Fortaleza | 2000 PO | 60 dias |

### Manutenção Semanal
- **Cabana:** 5 PO/semana
- **Torre:** 20 PO/semana
- **Fortaleza:** 100 PO/semana

### Benefícios por Tipo
- **Cabana:** Descanso seguro, armazenamento básico
- **Torre:** +1 bônus recuperação, crafting básico
- **Fortaleza:** +2 bônus recuperação, crafting avançado, exército

---

## 🔗 INTEGRAÇÕES

- **SQLite:** Persistência de dados do bastião
- **GraphDB:** Relações com facções locais
- **Hexcrawl:** Posicionamento no mapa mundi

---

## 📝 EXEMPLO DE USO

```
Jogador: "Quero construir um bastião nas montanhas"

Skill Pandorha Bastião:
1. Verifica hex disponível no GraphDB
2. Calcula custo baseado no tipo
3. Deduz ouro do personagem (SQLite)
4. Cria entrada na tabela bastioes
5. Retorna confirmação com benefícios
```

---

## ⚠️ RESTRIÇÕES

- Apenas 1 bastião por grupo de jogadores
- Bastião pode ser atacado durante ataques de facção
- Abandonar bastião = perda permanente (a menos que recuperado)

---

**"Um bastião não é apenas pedra e argamassa. É um pedaço de esperança em um mundo condenado."**
