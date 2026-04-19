# Pandorha: Capítulo 07 - Economia e Tesouros

Pandorha usa um sistema econômico simples de Prata e Ouro.

- **1 Moeda de Ouro (O)** = 100 Moedas de Prata (P).
- **1 Moeda de Prata (P)** = 10 Moedas de Cobre (C) (Cobre é ignorado para fins de jogo).

### 7.1 Ouro Inicial (Nível 1)

Todo personagem começa sua jornada com o seguinte:

1.  **Um Kit de Equipamento Básico** (veja abaixo).
2.  **Uma quantidade de Ouro** baseada na sua classe social/background (Role 1d10 x 10 Ouro se não especificado).

#### Kits Iniciais Sugeridos

Estes pacotes ajudam a começar rápido.

- **Kit do Vanguarda:** Cota de Malha, Espada Longa, Escudo Redondo, Kit de Aventureiro. (Valor: ~60 O).
- **Kit do Caçador:** Armadura de Couro, Arco Curto, Adaga, Kit de Aventureiro. (Valor: ~40 O).
- **Kit do Tecelão:** Cajado, Grimório, Adaga (x2), Kit de Aventureiro. (Valor: ~35 O).
- **Kit do Emissário:** Rapieira, Armadura Acolchoada de Luxo, Carta de Nobreza. (Valor: ~50 O).

### 7.2 Riqueza Esperada por Nível

Esta tabela serve de guia para o Mestre saber quanto tesouro (em Ouro ou valor de Itens) um personagem deve ter acumulado ao atingir cada nível.

| Nível | Riqueza Total Acumulada | Itens Recomendados                               |
| :---: | :---------------------: | :----------------------------------------------- |
| **1** |          50 O           | Itens Mundanos.                                  |
| **2** |          200 O          | 1 Item Obra-Prima ou 1 Runa Menor.               |
| **3** |          800 O          | 1 Item Encantado + Várias Runas Menores.         |
| **4** |         2.500 O         | 1 Runa Maior + Itens Encantados.                 |
| **5** |         6.000 O         | Itens de Nível 3 (Lendários) começam a aparecer. |
| **6** |        15.000 O         | Arsenal Lendário completo.                       |

> **Nota de Economia:** A "Riqueza Total" inclui o valor dos itens que o personagem está usando, não apenas ouro no bolso.

---

## 8. Sintonia de Artefatos (Mecânica Avançada)

Artefatos complexos exigem um vínculo espiritual (Sintonia) para liberar seu potencial modular.

- **Capacidade de Sintonia:** Igual ao seu Tier atual (Tier I: 1 item, Tier IV: 4 itens).
- **Mudança de Sintonia:** Só pode ser alterada durante um Descanso Longo.
- **Ativação Integrada:** Ativar Tags de um artefato com PV ou EE não consome Ações extras, mas você só pode aplicar UMA modificação por Ação.
- **Reembolso Etérico:** Se gastar PV ou EE para ativar uma Tag e rolar um **Sucesso Crítico**, você recupera imediatamente o recurso gasto.

---

![O Legado de Pandorha (O Fim da Jornada)](../../assets/imagem%2035.png)

---

---

## Arquivo: M01_JOGADOR\05_00_Regras_de_Classe.md

# Pandorha: Capítulo 05 - Regras de Classe e Evolução

Aventureiros não nascem heróis; eles são forjados no fogo da adversidade. Este capítulo detalha como seu personagem cresce, desde um camponês corajoso até uma lenda capaz de desafiar deuses.

---

## ?? Tabela de Progressão Global (A Jornada do Herói)

## ⚙️ 8. Conserto e Manutenção

Itens em Pandorha sofrem desgaste através de combates intensos, falhas críticas ou como parte de um "Sucesso com Custo" (Cap. 00).

### 8.1 O Teste de Reparo

Para devolver as propriedades totais de um item danificado ou quebrado, o personagem deve realizar um trabalho de manutenção técnica.

- **Teste:** `[Global] Mental + Interação + Nível` vs **DC de Criação do Item**.
- **Ferramentas:** Requer Kit de Reparo ou Oficina apropriada. Sem ferramentas, o teste sofre **-4 de penalidade**.

### 8.2 Custos e Tempo

O custo de materiais e o tempo de trabalho dependem da gravidade do dano.

| Estado do Item                | Custo de Material | Tempo Base |
| :---------------------------- | :---------------: | :--------: |
| **Danificado** (-1 em testes) |   10% do Valor    |  4 Horas   |
| **Quebrado** (Inutilizável)   |   30% do Valor    |   1 Dia    |
| **Destruído** (Item Raro+)    |   50% do Valor    |   3 Dias   |

> [!TIP]
> **Artífice de Ferro (Humanos):** Reduz o tempo de trabalho de reparo pela metade.

### 8.3 Reparos em Itens Mágicos

Consertar itens com **Runas** ou **Encantamentos** exige que o artífice possua o talento correspondente (**Vinculação Rúnica** ou **Engenharia de Éter**). Se o reparo de um item mágico resultar em uma **Falha Crítica**, a Runa acoplada pode ser permanentemente danificada.

---

![O Legado de Pandorha (O Fim da Jornada)](../../assets/imagem%2035.png)

---

---

## Arquivo: M02_MESTRE\13_Guia_de_Criacao_de_Monstros.md

# Pandorha: Capítulo 13 - Guia de Criação de Monstros (A Engenharia do Caos)

Este guia fornece as fórmulas matemáticas exatas para criar inimigos equilibrados para o sistema Pandorha.

> **Filosofia de Design:** Monstros não seguem as mesmas regras que jogadores. Eles vivem pouco (3-5 rodadas de combate), então precisam ser simples de controlar e impactantes de enfrentar.

---

## ðŸ—ï¸ 1. A Tabela Mestra (Matemática por Nível)

Use esta tabela como base. Ajuste os valores conforme o **Papel Tático** (veja seção 2).

| Nível (ND) | HP Base (Médio) | CA Base | Ataque Principal | Dano Médio / Turno | DC de Habilidades | XP (Solo) |
| :--------: | :-------------: | :-----: | :--------------: | :----------------: | :---------------: | :-------: |
|   **1**    |       15        |   12    |        +3        |         5          |        17         |     1     |
|   **2**    |       25        |   13    |        +5        |         8          |        18         |     2     |
|   **3**    |       40        |   14    |        +7        |         12         |        20         |     3     |
|   **4**    |       55        |   15    |        +9        |         16         |        21         |     4     |
|   **5**    |       70        |   16    |       +10        |         22         |        23         |     5     |
|   **6**    |       90        |   17    |       +11        |         28         |        25         |     6     |
|   **8**    |       120       |   18    |       +14        |         35         |        29         |     8     |
|   **10**   |       150       |   19    |       +16        |         45         |        34         |    10     |
|   **11**   |       180       |   20    |       +17        |         55         |        36         |    11     |
|   **15**   |       280       |   22    |       +21        |         75         |        45         |    15     |
|   **20**   |       500       |   25    |       +30        |        150         |        55         |    20     |

---

## ðŸŽ² 1.5 O Padrão de Testes (Eixo + Aplicação)

# Pandorha: Capítulo 09 - O Guia do Artífice (Sistema de Criação)

Este capítulo expande as regras de economia para permitir que jogadores criem seus próprios equipamentos, desde espadas simples até artefatos lendários.

---

## ?? 1. Fundamentos da Criação (Crafting)

Para criar um item, você precisa de três coisas: **Receita (Conhecimento)**, **Materiais (Recursos)** e **Tempo (Trabalho)**.

### 1.1 O Processo de Trabalho

1. **Realizar o Ritual:** Teste de **Mental + Interação + Nível** vs DC do Item.

- **Ferramentas:** É obrigatório ter acesso a um laboratório, forja ou kit apropriado. Sem ferramentas, o teste é impossível.

| Nível do Item | DC (Cap 08)     | Tempo (Dias) |
| :------------ | :-------------- | :----------- |
| Comum         | **Mundana**     | 1            |
| Incomum       | **Desafiadora** | 3            |
| Raro          | **Lendária**    | 7            |
| Épico         | **Divina**      | 14           |
| Lendário      | **Divina + 5**  | 30           |

#### Tipos de Poções (Criação DC 15 + Nível do Item)

- **Poção de Cura (Menor):** Recupera **2d4+2 HP**. (**Custo:** 50 moedas).
- **Veneno Básico:** O alvo deve passar em **Teste Global de [Físico] + [Resistência] + [Nível]** vs **DC Desafiadora de seu Tier** ou sofrer **1d6 Veneno**. (**Custo:** 100 moedas).
- **Óleo de Afiar:** +1 no dano por 1 hora. (**Custo:** 150 moedas).
- **Poção de Cura (Maior):** Recupera **4d4+4 HP**. (**Custo:** 200 moedas). (**DC Desafiadora**).
- **Veneno Mortal:** O alvo deve passar em **Teste Global de [Físico] + [Resistência] + [Nível]** vs **DC Lendária de seu Tier** ou sofrer **4d6 Veneno** e ficar **Envenenado**. (**Custo:** 500 moedas). (**DC Lendária**).

> **Nota de Balanceamento:** Como os testes de criação somam o Nível do Personagem, as DCs foram ajustadas para acompanhar a progressão de Tier.
> **Falha no Teste:** Você perde 50% dos materiais e metade do tempo investido, mas não produz o item.
> **Sucesso Crítico:** O item ganha uma qualidade cosmética superior ou é feito na metade do tempo.

### 1.2 Talentos de Ofício (Obrigatório)

Diferente de cozinhar ou fazer nós, criar equipamentos de guerra exige treinamento especializado.
Para realizar qualquer criação deste capítulo, você deve gastar um **Ponto de Talento** (ganho nos níveis 2, 3, 4, 6) para aprender a técnica correspondente.

| Nome do Talento        | O que permite criar                     |
| :--------------------- | :-------------------------------------- |
| **Forja de Guerra**    | Armas, Armaduras, Escudos e Munições.   |
| **Ciência Alquímica**  | Poções, Óleos, Venenos e Explosivos.    |
| **Vinculação Rúnica**  | Runas Menores, Maiores e Ancestrais.    |
| **Engenharia de Éter** | Varinhas, Cajados, Orbes e Pergaminhos. |

> **Sem Talento:** Você só consegue realizar reparos simples ou criar itens mundanos improvisados (Qualidade Ruim), mas nunca itens de valor comercial ou mágico.

---

## ⚔️ 2. Engenharia de Armas (Exige: Forja de Guerra)

Um ferreiro habilidoso não copia, ele desenha. Cada arma possui um orçamento de **Pontos de Construção (BP)** baseado em sua classificação:

- **Simples:** 2 BP | **Marcial:** 3 BP | **Exótica:** 4 BP

### 2.1 Propriedades Técnicas (Vantagens)

| **Propriedade**         | **Custo em BP** | **Descrição / Efeito**                                       |
| :---------------------- | :-------------: | :----------------------------------------------------------- |
| **Dano d4 / d6**        |      0 / 1      | Base para armas curtas ou furtivas.                          |
| **Dano d8 / d10**       |      2 / 3      | Padrão para armas de guerra e cavaleiros.                    |
| **Dano d12**            |        4        | Reservado para armas de impacto extremo.                     |
| **Alcance X**           |    1 p/ 1,5m    | Ataca a X metros sem gerar ataques de oportunidade.          |
| **Alcance (Disparo)**   |    1 p/ 15m     | Melhora o alcance efetivo de projéteis de disparos.          |
| **Tag: Ágil**           |        1        | Usa Mental/Social e reduz penalidade múltipla.               |
| **Tag: Brutal**         |        1        | Dado de dano extra no Crítico.                               |
| **Tag: Impacto Brutal** |        1        | Empurra o alvo 1,5m no Crítico.                              |
| **Tag: Perfurante**     |        1        | Aplica Sangramento no Crítico.                               |
| **Tag: Versátil**       |        1        | Aumento de passo de dado ao usar com 2 mãos.                 |
| **Tag: Esmagadora**     |        1        | Ignora 1 ponto de CA de armaduras metálicas.                 |
| **Tag: Arremesso**      |        1        | Permite lançar a arma em curta distância.                    |
| **Tag: Defensiva**      |        1        | Concede bônus de CA ao abdicar do ataque.                    |
| **Tag: Flexível**       |        1        | Ignora bônus de Escudo do alvo.                              |
| **Tag: Desarme**        |        1        | Bônus em manobras de desarmar.                               |
| **Tag: Ocultável**      |        0        | Facilidade de esconder (exige arma pequena e ágil).          |
| **Mecânico (Repet)**    |        1        | Carregador de **6 disparos**. Ignora recarga até esvaziar.   |
| **Mira Focada**         |        1        | Sacrifique Movimento para ignorar Cobertura Parcial (+2 CA). |

### 2.2 Reembolso de Pontos (Defeitos)

| Defeito             | Ganho em BP | Restrição Imposta                                                 |
| :------------------ | :---------: | :---------------------------------------------------------------- |
| **Lenta (Recarga)** |    +3 BP    | Exige uma **Ação **[A]\*\*\*\* para recarregar após cada disparo. |
| **Instável**        |    +2 BP    | Em **1 Natural**, a arma trava (Ação **[AA]** para reparar).      |
| **Duas Mãos**       |    +1 BP    | Ocupa ambas as mãos. Impede uso de escudos/itens.                 |
| **Pesada**          |    +1 BP    | Requer **Físico 2+** para uso (senão sofre -2 acerto).            |
| **Ruidosa**         |    +1 BP    | Ouvida a 100m. Revela posição imediatamente.                      |

---

## ?? 3. Catálogo de Materiais Especiais

Materiais alteram as propriedades base do item. O custo do material é somado ao custo base do item.

| Material          | Efeito em Armas (Tags/Dano)         | Efeito em Defesas (CA/Tags)          |
| :---------------- | :---------------------------------- | :----------------------------------- |
| **Aço Frio**      | +2 Dano vs Fadas/Demônios.          | +1 Res. Magia Vil/Caótica.           |
| **Prata Pura**    | Ignora RD de Lobisomens/Mortos.     | Retribuição: Mortos sofrem 1 dano.   |
| **Mithral**       | Ganha a tag **Ágil**.               | Reduz Categoria (ex: Pesada->Média). |
| **Adamante**      | Ignora Dureza e RD Física.          | Converte Crítico em Dano Normal.     |
| **Metal Estelar** | Ataca Matriz Mental (Dano Etérico). | +1 Slot de Runa Adicional.           |

---

## ?? 4. Alquimia Avançada (Exige: Ciência Alquímica)

Alquimia não é apenas misturar ervas. É a ciência de extrair a alma da matéria.

### 4.1 O Processo de Destilação

Criar uma poção exige etapas. Para cada Receita, o Alquimista deve realizar **3 Testes Globais de Mental + Interação + Nível** sucessivos, representando Preparo, Destilação e Catalisação.

- **3 Sucessos:** Poção Perfeita (Efeito Máximo ou Dobrado).
- **2 Sucessos:** Poção Padrão.
- **1 Sucesso:** Poção Instável (Role 1d6 ao beber: 1-3 funciona, 4-6 falha e causa enjoo).
- **0 Sucessos:** Lixo Tóxico (1d4 Dano de Veneno, todos os materiais perdidos).

### 4.2 Tabela de Reagentes e Essências

O mundo possui 4 tipos de Essências Primárias.

| Tipo de Essência    | Onde Encontrar                           | Teste de Coleta (Global)                        | Exemplos de Fonte                                 |
| :------------------ | :--------------------------------------- | :---------------------------------------------- | :------------------------------------------------ |
| **Vital (Verde)**   | Florestas, Pântanos, Jardins.            | **Mental + Resistência + Nível (DC 10 + Tier)** | Raiz de Mandrágora, Musgo de Troll, Seiva de Ygg. |
| **Mineral (Cinza)** | Cavernas, Montanhas, Vulcões.            | **Mental + Resistência + Nível (DC 10 + Tier)** | Pó de Enxofre, Sal de Ferro, Mercúrio Líquido.    |
| **Etérica (Azul)**  | Ruínas, Torres de Magos, Linhas de Ley.  | **Mental + Resistência + Nível (DC 10 + Tier)** | Cristal de Éter, Pó de Fada, Ectoplasma.          |
| **Sombria (Roxa)**  | Cemitérios, Abismo, Locais Amaldiçoados. | **Mental + Resistência + Nível (DC 10 + Tier)** | Cinzas de Vampiro, Beladonna, Água do Estige.     |

### 4.3 O Livro de Receitas Expandido

|     Nível     | Nome da Poção           | Ingredientes                         | DC Base | Efeito Detalhado                                                                                                                          |
| :-----------: | :---------------------- | :----------------------------------- | :-----: | :---------------------------------------------------------------------------------------------------------------------------------------- |
| **Iniciante** | **Cura Menor**          | 2x Vital                             |   10    | Recupera 1d8+2 HP.                                                                                                                        |
| **Iniciante** | **Antídoto**            | 1x Vital + 1x Mineral                |   10    | Remove envenenamento (Nível < 5).                                                                                                         |
| **Iniciante** | **Cola de Aranha**      | 2x Vital                             |   12    | Frasco quebra. Cria Terreno Difícil (3m) e cola pés (Imobilizado).                                                                        |
| **Iniciante** | **Pedra do Trovão**     | 2x Mineral                           |   12    | Granada sônica. Todos em 3m ficam Surdos por 1 hora.                                                                                      |
| **Aprendiz**  | **Cura Maior**          | 3x Vital + 1x Mineral                |   14    | Recupera 3d8+6 HP.                                                                                                                        |
| **Aprendiz**  | **Fogo Líquido**        | 2x Mineral + 1x Etérica              |   14    | Granada. 3d6 Fogo em área (3m).                                                                                                           |
| **Aprendiz**  | **Pele de Árvore**      | 2x Vital + 1x Mineral                |   15    | A pele fica dura como carvalho. +2 na CA por 1 hora.                                                                                      |
| **Aprendiz**  | **Veneno Paralisante**  | 2x Vital + 1x Sombria                |   16    | Aplica na arma. Alvo deve passar em **Teste Global de [Físico] + [Resistência] + [Nível]** vs **DC Desafiadora** ou fica Imobilizado.     |
| **Aprendiz**  | **Gás do Sono**         | 2x Vital + 1x Etérica                |   16    | Quebrar frasco. Nuvem de 3m. Quem respirar dorme por 1 minuto.                                                                            |
|  **Mestre**   | **Invisibilidade**      | 2x Etérica + 1x Sombria              |   18    | Invisível por 1 hora ou até atacar.                                                                                                       |
|  **Mestre**   | **Voo**                 | 3x Etérica + 1x Vital                |   18    | Ganha Deslocamento de Voo (9m) por 10 min.                                                                                                |
|  **Mestre**   | **Elixir da Verdade**   | 3x Etérica + 1x Sombria              |   20    | Alvo não consegue mentir deliberadamente por 10 minutos (**Teste Global de [Mental] + [Resistência] + [Nível]** vs **DC Lendária** nega). |
|  **Mestre**   | **Sangue de Berserker** | 3x Mineral + 1x Sombria              |   24    | +4 Físico, +10 HP Temp. Você ataca a criatura mais próxima (amigo ou inimigo).                                                            |
| **Lendário**  | **Vida Eterna**         | 5x Vital + 1x Escama de Dragão (Cat) |   30    | Reseta a idade biológica para 20 anos.                                                                                                    |

---

### 4.4 Catálogo de Munições Especiais (Exige: Ciência Alquímica)

Produzidas em **Lotes de 5 unidades**. O artífice deve possuir um frasco de agente elemental.

| Tipo de Munição | DC  | Efeito Mecânico Detalhado                                      |
| :-------------- | :-: | :------------------------------------------------------------- |
| **Incendiária** | 14  | +1d6 Fogo imediato + **Status Em Chamas (1d6/turno)**.         |
| **Venenosa**    | 16  | Teste [Fis+Res] ou sofre **1d4 Veneno/turno** (por 3 rodadas). |
| **Criogênica**  | 15  | +1d4 Frio e reduz deslocamento em **3 metros** por 1 rodada.   |
| **Explosiva**   | 18  | Raio 1,5m. Causa **2d6 Impacto** (Resistência reduz metade).   |
| **Paralisante** | 20  | Teste [Fis+Res] ou fica **Imobilizado** por 1 rodada.          |
| **Etérica**     | 16  | Ignora RD de espíritos e concede **+2 dano** vs magos.         |

---

## ?? 5. Encantamento Ritualístico (Exige: Vinculação Rúnica)

Encantar é forçar a magia a habitar um objeto inanimado. O universo resiste a isso.

### 5.1 O Ritual de Vinculação

Para prender uma Runa num objeto, você precisa de um **Catalisador de Poder** (uma parte de uma criatura mágica) que corresponda à natureza da runa.

**Tabela de Catalisadores por Runa:**

| Runa          | Tipo  | Catalisador Necessário (Exemplos)                                  |
| :------------ | :---: | :----------------------------------------------------------------- |
| **Ignis**     | Fogo  | Glândula de Dragão, Coração de Salamandra, Cinzas de Fênix.        |
| **Aequor**    | Água  | Pérola de Sereia, Escama de Leviatã, Água de Elemental Puro.       |
| **Vitae**     | Vida  | Sangue de Troll (Regeneração), Presa de Vampiro (Roubo).           |
| **Fulgur**    | Raio  | Chifre de Behir (Azul), Núcleo de Golem de Ferro.                  |
| **Terra**     | Terra | Coração de Gárgula, Diamante Bruto, Pó de Minhoca Púrpura.         |
| **Velocitas** | Vento | Pluma de Grifo Real, Essência de Djinn, Poeira de Estrela Cadente. |
| **Lux**       |  Luz  | Chifre de Unicórnio, Fragmento de Anjo, Metal Estelar.             |

### 5.2 Estabilidade e Falha (Ressonância)

| O ato de encantar | Raridade do Insumo | Teste (Mental + Sobrevivência)    | Exemplo                                  |
| :---------------- | :----------------- | :-------------------------------- | ---------------------------------------- |
| Urbano/Rural      | **DC 10 + Nível**  | Ervas comuns, Couro               | No Falha Crítica: 1d6 Dano.              |
| Exótico           | **DC 15 + Nível**  | Ervas raras, Sangue de Fera       | No Falha Crítica: 2d6 Dano + Atord.      |
| Planar/Lendário   | **DC 20 + Nível**  | Pó de Estrela, Essência de Dragão | No Falha Crítica: 4d6 Dano + Quebra.     |
| Etérico/Eldritch  | **DC 25 + Nível**  | Sangue de Deus, Coração de Titã   | No Falha Crítica: 8d6 Dano + Destruição. |

- **Falha Crítica (margem > 5 do DC):** **Ressonância Etérica.** A energia explode violentamente. O item pode ser destruído e o artífice sofre o dano listado acima.

### 5.3 Transferência e Purificação

Remover uma runa para colocar em outro lugar exige "Sal de Purificação" (Custo 50 Ouro). O processo leva 1 hora e devolve a Runa como uma "Pedra Rúnica" inerte, pronta para ser inserida em outro slot sem gastos extras.

---

## ?? 6. Manufatura de Itens de Éter (Exige: Engenharia de Éter)

A criação de implementos mágicos é uma arte de precisão. Um erro de cálculo transforma uma varinha em uma granada de mão.

### 6.1 Varinhas (O Revólver Mágico)

Varinhas armazenam **Cargas** de uma magia específica.

- **Custo Base do Chassi:** 20 Ouro (Madeira condutiva como Freixo ou Carvalho).
- **Processo de Imbuição:**
  1. O Artífice deve ser capaz de lançar a magia que deseja gravar (ou ter um pergaminho dela).
  2. Durante a criação, ele deve gastar o EE correspondente à magia todos os dias.
- **Custo de Carga:** Cada Carga custa o valor de **Cópia de Magia de seu Círculo** (50 \* 2^(C-1)) em pó de cristais.
  - _Exemplo:_ Varinha de _Mísseis Mágicos_ (C1) com 5 Cargas = 20 (Base) + 250 (5x50) = 270 Ouro. Varinha de _Bola de Fogo_ (C3) com 3 Cargas = 20 (Base) + 600 (3x200) = 620 Ouro.

### 6.2 Cajados (A Bateria de Éter)

Cajados armazenam **Energia Etérica (EE)** bruta. A capacidade dpende da qualidade do núcleo.

- **Núcleo de Madeira (Comum):** Armazena **1 EE**. (Custo: 10 Ouro).
- **Núcleo de Cristal (Incomum):** Armazena **3 EE**. (Custo: 200 Ouro).
- **Núcleo de Metal Estelar (Raro):** Armazena **5 EE**. (Custo: 1.000 Ouro).
- **Habilidade de Drenar:** O cajado só funciona se o usuário realizar o ritual de sintonização.
- _Custo:_ O mago deve sacrificar **EE igual à capacidade do cajado** todos os dias, por 1 semana (ex: 5 EE/dia para um cajado de Metal Estelar).
  - _Efeito:_ Isso "acorda" o núcleo e vincula o item à aura do mago.

### 6.3 Orbes (O Capacitor Mental)

Orbes seguram a **Concentração** de uma magia.

- **Requisito:** Exige uma gema perfeita e sem falhas. Se houver micro-fissuras, a mente do mago colapsa.
- **Custo:** O valor da gema bruta deve ser no mínimo **100 Ouro**.
- **Lapidação:** Exige um teste de Artífice (DC 20) para polir a gema na geometria mental correta.
- **Falha:** Se o artífice falhar no teste de criação por 5 ou mais, a gema estilhaça.

### 6.4 Grimórios (O Arquivo)

Grimórios facilitam Rituais e troca de memórias.

- **Encadernação:** 25 Ouro (Couro tratado, papel de linho, fechos de ferro frio).
- **Transcrição:** O custo de criar ou comprar depende das magias contidas.
  - _Custo de Escrita:_ Segue a progressão exponencial de **Custo de Cópia** (50 \* 2^(C-1)).
  - _Valor de Mercado:_ Use a tabela abaixo para avaliar grimórios encontrados.

| Círculo da Magia | Valor de Mercado (un) |
| :--------------: | :-------------------: |
|  **0 (Truque)**  |        10 Ouro        |
|      **1**       |        50 Ouro        |
|      **2**       |       100 Ouro        |
|      **3**       |       200 Ouro        |
|      **4**       |       400 Ouro        |
|      **5**       |       800 Ouro        |
|      **6**       |      1.600 Ouro       |
|      **7**       |      3.200 Ouro       |
|      **8**       |      6.400 Ouro       |
|      **9**       |      12.800 Ouro      |
|      **10**      |   **Incalculável**    |

- _Exemplo:_ Um grimório com _Bola de Fogo (C3)_ e _Voo (C3)_ vale: 25 (Livro) + 200 + 200 = **425 Ouro**.

---

## ??? 7. Criação de Armaduras (Exige: Forja de Guerra)

Assim como armas, armaduras têm um orçamento.

- **Leve:** 2 Pontos.
- **Média:** 3 Pontos (Max Físico ou Mental aplicável na CA limitado a +2).
- **Pesada:** 4 Pontos (Sem bônus de Eixo na CA, Penalidade de Movimento -1.5m).

### Tabela de Propriedades de Armadura

| Propriedade          |   Custo    | Notas                                                  |
| :------------------- | :--------: | :----------------------------------------------------- |
| **CA Base +1**       |     1      | Aumenta a proteção. Limitado pelo Tipo.                |
| **Tag: Camuflada**   |     1      | Pode ser escondida sob roupas.                         |
| **Tag: Leve**        |     1      | Remove penalidade de Atletismo (só para Média/Pesada). |
| **Tag: Reforçada**   |     2      | Reduz dano Crítico.                                    |
| **Tag: Mão Livre**   |     1      | Apenas para Escudos.                                   |
| **Tag: Cobertura**   |     2      | Apenas Escudos. Fornece cobertura a aliados.           |
| **Defeito: Ruidosa** | +1 (Ganha) | **-2 de Penalidade** em Furtividade.                   |

**Exemplo:** _Criando uma "Armadura de Gladiador"._
É Armadura Leve (2 Pontos).

- Compro CA +2 (2 Pontos).
- Total: CA +2 (Igual a Couro).
- _Posso adicionar Defeito Ruidosa (+1 pt) para comprar "Reforçada"._

---

## ⚙️ 8. Conserto e Manutenção

Itens em Pandorha sofrem desgaste através de combates intensos, falhas críticas ou como parte de um "Sucesso com Custo" (Cap. 00).

### 8.1 O Teste de Reparo

Para devolver as propriedades totais de um item danificado ou quebrado, o personagem deve realizar um trabalho de manutenção técnica.

- **Teste:** `[Global] Mental + Interação + Nível` vs **DC de Criação do Item**.
- **Ferramentas:** Requer Kit de Reparo ou Oficina apropriada. Sem ferramentas, o teste sofre **-4 de penalidade**.

### 8.2 Custos e Tempo

O custo de materiais e o tempo de trabalho dependem da gravidade do dano.

| Estado do Item                | Custo de Material | Tempo Base |
| :---------------------------- | :---------------: | :--------: |
| **Danificado** (-1 em testes) |   10% do Valor    |  4 Horas   |
| **Quebrado** (Inutilizável)   |   30% do Valor    |   1 Dia    |
| **Destruído** (Item Raro+)    |   50% do Valor    |   3 Dias   |

> [!TIP]
> **Artífice de Ferro (Humanos):** Reduz o tempo de trabalho de reparo pela metade.

### 8.3 Reparos em Itens Mágicos

Consertar itens com **Runas** ou **Encantamentos** exige que o artífice possua o talento correspondente (**Vinculação Rúnica** ou **Engenharia de Éter**). Se o reparo de um item mágico resultar em uma **Falha Crítica**, a Runa acoplada pode ser permanentemente danificada.

---

![O Legado de Pandorha (O Fim da Jornada)](../../assets/imagem%2035.png)

---

---

## Arquivo: M02_MESTRE\13_Guia_de_Criacao_de_Monstros.md

# Pandorha: Capítulo 13 - Guia de Criação de Monstros (A Engenharia do Caos)

Este guia fornece as fórmulas matemáticas exatas para criar inimigos equilibrados para o sistema Pandorha.

> **Filosofia de Design:** Monstros não seguem as mesmas regras que jogadores. Eles vivem pouco (3-5 rodadas de combate), então precisam ser simples de controlar e impactantes de enfrentar.

---

## ðŸ—ï¸ 1. A Tabela Mestra (Matemática por Nível)

Use esta tabela como base. Ajuste os valores conforme o **Papel Tático** (veja seção 2).

| Nível (ND) | HP Base (Médio) | CA Base | Ataque Principal | Dano Médio / Turno | DC de Habilidades | XP (Solo) |
| :--------: | :-------------: | :-----: | :--------------: | :----------------: | :---------------: | :-------: |
|   **1**    |       15        |   12    |        +3        |         5          |        17         |     1     |
|   **2**    |       25        |   13    |        +5        |         8          |        18         |     2     |
|   **3**    |       40        |   14    |        +7        |         12         |        20         |     3     |
|   **4**    |       55        |   15    |        +9        |         16         |        21         |     4     |
|   **5**    |       70        |   16    |       +10        |         22         |        23         |     5     |
|   **6**    |       90        |   17    |       +11        |         28         |        25         |     6     |
|   **8**    |       120       |   18    |       +14        |         35         |        29         |     8     |
|   **10**   |       150       |   19    |       +16        |         45         |        34         |    10     |
|   **11**   |       180       |   20    |       +17        |         55         |        36         |    11     |
|   **15**   |       280       |   22    |       +21        |         75         |        45         |    15     |
|   **20**   |       500       |   25    |       +30        |        150         |        55         |    20     |

---

## ðŸŽ² 1.5 O Padrão de Testes (Eixo + Aplicação)</content>

<parameter name="filePath">c:\Users\Pichau\Desktop\mestre de rog openclaw\REGRAS_ECONOMIA_QUEBRA_CRIACAO_ITENS.md
