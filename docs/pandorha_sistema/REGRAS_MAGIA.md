# Pandorha: Regras Completas de Magia

> _"Magia não é um dom. É a arte de convencer o universo a mudar de ideia."_

Este documento contém todas as regras fundamentais para conjuração, rituais, metamagias e manipulação do Éter em Pandorha, conforme aparecem no sistema.

---

## Capítulo 12 - Codex de Magia

### 1. Fundamentos do Éter

A magia em Pandorha é a manipulação do **Éter**, a matéria-prima da realidade. Para moldá-lo, o conjurador usa sua própria força vital e mental, representada pela **Energia Etérica (EE)**.

#### Energia Etérica (EE)

- **O que é:** O "combustível" mágico.
- **Limite Diário:** Seu máximo de EE é definido pela sua Matriz Mental e Nível.
- **Recuperação:** Você recupera **100% da EE** após um **Descanso Longo**.
- **Exaustão Mágica:** Se você zerar sua EE, qualquer nova tentativa de conjurar custa **HP** (na proporção 1 EE = 5 HP) e causa 1 Nível de Exaustão.

---

### 2. A Arte da Conjuração

Para lançar uma magia, você precisa pagar seu **Custo**, gastar a **Ação** necessária e, às vezes, manter **Concentração**.

#### A. Custo e Círculos

O custo para conjurar uma magia é sempre igual ao número do seu **Círculo**.

| Círculo | Custo (EE) | Nível Desbloqueado | Exemplo de Poder                           |
| :-----: | :--------: | :----------------: | :----------------------------------------- |
|  **0**  |   **0**    |         1          | Truques (Inesgotáveis).                    |
|  **1**  |   **1**    |         1          | Efeitos básicos (Dano leve, sono).         |
|  **2**  |   **2**    |         3          | Invisibilidade, Paralisia.                 |
|  **3**  |   **3**    |         5          | Bola de Fogo, Voo, Reviver.                |
|  **4**  |   **4**    |         7          | Alterar terreno, banimento.                |
|  **5**  |   **5**    |         9          | Muralhas de força, reviver mortos antigos. |
|  **6**  |   **6**    |         11         | Desintegrar, cura completa.                |
|  **7**  |   **7**    |         13         | Teleporte global, regeneração.             |
|  **8**  |   **8**    |         15         | Controlar o clima, terremotos.             |
|  **9**  |   **9**    |         17         | Desejo, parar o tempo.                     |
| **10**  |   **10**   |         20         | Feitiços proíbidos (Apagar história).      |

> **Regra de Potencializar (Upcast):** As magias NÃO ganham dados extras por Tier automaticamente. Para não ficarem obsoletas, fazer um Upcast (gastar mais EE) permite aplicar novas **Tags Universais** na magia de baixo nível (Ex: Corrente = +1 alvo; Perfurante = ignora RD; Ressonante = multiplica cura).

#### B. O Teste de Magia

Nem toda magia exige teste. Se exigir, use estas regras:

##### 1. Jogada de Ataque Mágico

Usada quando você mira um raio, uma flecha ou um toque.

> **Fórmula:** `[d20] + [Nível] + [Mental] + [Conflito]` vs **CA do Alvo**.

##### 2. Difficulty Class (CD) - Dificuldade para Resistir

Usada quando a magia afeta uma área ou a mente do alvo. O alvo deve rolar um Teste de Resistência.

> **Sua CD:** `10 + [Nível] + [Mental]`
> **Teste do Alvo:** `[d20] + [Nível] + [Eixo do Alvo] + [Resistência]` vs **Sua CD**.

- **Sucesso do Alvo:** Sofre apenas metade do dano e nega efeitos extras (como paralisia).
- **Falha do Alvo:** Sofre efeito total.

#### C. Componentes da Magia

Para conjurar, você precisa cumprir os requisitos da magia (indicados na descrição).

1.  **Verbal [V]:** Exige a capacidade de falar palavras de poder em voz alta.
    - **Restrição:** Você não pode conjurar se estiver Amordaçado ou em uma área de Silêncio.
2.  **Somático [S]:** Exige gestos precisos com pelo menos uma mão livre.
    - **Restrição:** Você não pode conjurar se estiver com as duas mãos ocupadas (ex: Espada e Escudo) ou Amarrado.
3.  **Material [M]:** Exige um **Foco de Éter** (Varinha, Cristal) ou um ingrediente específico.
    - **Regra:** Se tiver uma Bolsa de Componentes ou um Foco, você ignora custos materiais irrelevantes.

---

### 3. Tipos de Conjuração

#### Ritual (Casting Lento)

Algumas magias têm a etiqueta **Ritual**.

- **Vantagem:** Não custa **Nenhum EE**.
- **Custo:** Demora **10 minutos** a mais para conjurar.
- **Uso:** Identificação, alarmes, criar abrigo. Não serve para combate.

#### Concentração [C]

Algumas magias duram enquanto você foca nelas (ex: Voo, Invisibilidade).

- **Regra:** Você só pode manter **1 Concentração** por vez.
- **Dano:** Se você tomar dano enquanto concentra, deve fazer um teste de **Mental + Resistência (CD 10 ou Metade do Dano, o que for maior)**. Se falhar, a magia acaba.
- **Incapacitado:** Se cair a 0 HP ou ficar atordoado, perde a concentração.

---

### 4. Formas e Áreas de Efeito

Entenda geometry básica para não queimar seus amigos.

- **Cone:** Começa em você e se expande. Largura final = Comprimento. (Ex: Sopro de Dragão).
- **Cubo:** Um quadrado perfeito. O ponto de origem pode ser qualquer face.
- **Cilindro:** Círculo no chão que sobe até uma altura (ou desce do céu).
- **Esfera:** Explode a partir de um ponto central. Raio é a distância do centro até a borda.
- **Linha:** Um feixe reto. Largura geralmente de 1,5m.

---

### 5. Duelos Mágicos (Contra-Mágica)

Um mago pode tentar anular a magia de outro.

1. **Reação:** O defensor vê o atacante conjurando e usa **Contra-Mágica** (Círculo 3) como Reação.
2. **Cálculo Automático:** Se a magia atacante for Círculo 3 ou menor, ela falha automaticamente.
3. **Teste de Disputa:** Se a magia for Círculo 4 ou maior, o defensor faz um teste de:
   > `[Mental] + [Conflito]` vs `10 + [Círculo da Magia Atacante]`
   - Sucesso: A magia é anulada e o EE do atacante é gasto.
   - Falha: A magia acontece normalmente.

---

### 6. Magia em Armaduras

Em Pandorha, o metal interfere no fluxo do Éter. Toda magia é **Éter**, não existe distinção entre "Etérica" ou "divina".

- **Armadura Leve:** Sem penalidade.
- **Armadura Média:** Você sofre **-4 de penalidade** em Ataques Mágicos e testes de concentração.
- **Armadura Pesada:** Você **não pode conjurar** magias.
- **Talentos:** O talento "Mago de Batalha" remove essas restrições.

---

### 7. Pergaminhos e Poções

Itens consumíveis que contêm magias prontas.

- **Pergaminho:** Permite lançar a magia **sem gastar EE**.
  - Se a magia for de um Círculo maior que você pode lançar, faça um **Teste Global de Mental + Conflito + Nível** contra **CD = 15 + Nível Mínimo do Círculo**.
  - _Exemplo:_ Usar Pergaminho de Círculo 3 (Nível 5) exige CD 20. Círculo 9 (Nível 17) exige CD 32.
  - **Falha:** O pergaminho é consumido e a magia falha. Se falhar por 5 ou mais, ocorre uma falha mágica (Role na Tabela de Caos do Mestre).
- **Poção:** Beber é uma **Ação **[A]\***\*. Entregar para um aliado beber é uma **Ação **[AA]\*\***.

---

### 8. Implementos Etéricos (Sistemas de Armazenamento)

Cada tipo de **Foco de Éter** possui uma mecânica única de interação com o Éter.

#### A. Varinha (O Revólver)

- **Sistema:** **Cargas (Charges)**.
- **Mecânica:** A varinha contém uma única magia (ex: _Varinha de Mísseis Mágicos_) com **3 a 5 Cargas**.
- **Uso:** Você gasta 1 Carga para lançar a magia contida nela **sem gastar seu EE**.
- **Recarga:** Recupera 1d4 cargas ao amanhecer. Se chegar a 0 cargas, role 1d20: no resultado 1, a varinha vira pó.

#### B. Cajado (A Bateria)

- **Sistema:** **Reserva de Éter (Mana Battery)**.
- **Mecânica:** O cajado armazena energia bruta.
- **Capacidade:** Armazena uma quantidade de **EE igual ao Nível do Cajado** (ex: Cajado Nv 3 guarda 3 EE).
- **Uso:** Ao conjurar **suas próprias magias**, você pode drenar o EE do cajado em vez do seu.
- **Recarga:** Você pode transferir seu EE para o cajado durante um Descanso Longo.

#### C. Grimório (A Biblioteca)

- **Sistema:** **Memória Estendida**.
- **Mecânica:** Não é consumido. É um banco de dados.
- **Ritualista:** Permite lançar magias com a tag **Ritual** direto do livro, sem precisar prepará-las na memória.
- **Estudos:** Durante um **Descanso Curto** (1h), você pode trocar sua lista de magias preparadas consultando o grimório etérico (normalmente exige Descanso Longo).

#### D. Orbe (O Capacitor)

- **Sistema:** **Suspensão de Concentração**.
- **Mecânica:** Funciona como um "segundo cérebro".
- **Uso:** Você pode transferir a **Concentração** de uma magia ativa para o Orbe. Isso libera sua mente para concentrar em uma segunda magia (Total: 2 Concentrações).

---

### 9. Aprendizado e Preparação (Grimório e Memória)

Um mago não sabe todas as suas magias de cor. Ele precisa estudar.

#### A. Magias Conhecidas (O Grimório)

Seu grimório é a soma de todo seu conhecimento.

- **Início:** Você começa com **3 Truques** e **3 Magias de Círculo 1**.
- **Subir de Nível:** A cada nível ganho, você descobre **2 Novas Magias** (de Círculos que possa lançar) e as adiciona ao grimório de graça.
- **Aprender por Pergaminhos:** Se encontrar um Pergaminho ou o Grimório de outro mago, você pode copiar a magia.
  - **Custo:** Tintas raras e componentes etéricos cujo valor segue uma progressão exponencial.
  - **Tempo:** 2 horas por Círculo.

| Círculo | Custo de Cópia (Ouro) |
| :-----: | :-------------------: |
|    1    |         50 O          |
|    2    |         100 O         |
|    3    |         200 O         |
|    4    |         400 O         |
|    5    |         800 O         |
|    6    |        1.600 O        |
|    7    |        3.200 O        |
|    8    |        6.400 O        |
|    9    |       12.800 O        |
|   10    |   **Não Comprável**   |

> **Nota sobre o Círculo 10:** Feitiços Proibidos não podem ser adquiridos com ouro comercial. Eles exigem sacrifícios, pactos com entidades planares ou a descoberta de relíquias da era da Criação.

#### B. Magias Preparadas (A Memória)

Sua mente tem um limite de complexidade que suporta.

- **Limite de Preparação:** Você pode ter preparadas um número de magias igual a:
  > **[Eixo Mental] + [Seu Nível]**
- **Troca:** Você só pode trocar sua lista de magias preparadas após um **Descanso Longo** (1h de estudo).
  - _Exceção:_ Se tiver seu grimório em mãos, pode trocar 1 magia durante um Descanso Curto.

> **Regra de Ouro da Memória:** Magias com a etiqueta **Ritual** não precisam ser preparadas se você tiver seu grimório. Elas podem ser lançadas direto do livro (10 min extra).

### 10. Cura e Ressonância

Magias de cura em Pandorha acompanham o crescimento massivo de HP através da Tag **Potencializada (Ressonante)**.

- **Mecânica:** Ao gastar EE extra (Upcast), o curandeiro não adiciona dados, mas **multiplica** o resultado total da rolagem base, além de poder aplicar Tags de sobrevivência como **Baluarte** (concede HP Temporário).

### 11. O Familiar Místico

A alma do conjurador pode ser projetada para fora de seu corpo, ganhando vida própria como um canalizador tático. Diferente de animais comuns, o familiar é uma extensão da mente e do Éter do mestre.

> **Para as regras completas, modelos e truques, consulte o: [Códex de Magia: O Familiar Místico](25_Codex_Familiar_Mistico.md).**

### 12. Magia Híbrida (Meio-Conjuradores)

Subclasses marciais como o **Emissário Trapaceiro** e o **Caçador Mágico (Arqueiro Arcano)** utilizam um sistema de conjuração simplificado e instintivo. Eles progridem até o Círculo 5 e utilizam regras específicas de Energia Etérica (EE) baseadas em seu Nível e Eixo Mágico.

> **Para as regras completas, consulte o: [Códex Expandido - Magia Híbrida](12_13_Codex_Expandido_Magia_Hibrida.md).**

---

## Grimório Etérico

**Comp:** V (Verbal), S (Somático), M (Material).

O conhecimento etérico é dividido em 10 Círculos de complexidade.

**Regra de Ouro:** O custo em EE é igual ao número do Círculo (ex: Círculo 9 = 9 EE).

---

### Círculo 0: Truques (Cantrips)

**Custo:** 0 EE (Livre).
**Escala de Poder:** O dano aumenta em **+1 dado** nos níveis 5, 11 e 17.

| Nome                        |   Tipo    |  Comp   |    Ação    | Alcance | Efeito (Nível 1)                     |
| :-------------------------- | :-------: | :-----: | :--------: | :-----: | :----------------------------------- |
| **1. Luz**                  | Utilidade |  V, M   | 1 **[A]**  |  Toque  | Objeto brilha como tocha (1h).       |
| **2. Consertar**            | Utilidade | V, S, M | 2 **[AA]** |  Toque  | Repara pequenas quebras.             |
| **3. Mãos Mágicas**         | Utilidade |  V, S   | 1 **[A]**  |   9m    | Move objetos a 9m.                   |
| **4. Prestidigitação**      | Utilidade |  V, S   | 1 **[A]**  |   3m    | Efeitos menores (limpar, aquecer).   |
| **5. Mensagem**             | Utilidade | V, S, M | 1 **[A]**  |   30m   | Sussurro à distância (30m).          |
| **6. Orientação**           |  Suporte  |  V, S   | 1 **[A]**  |  Toque  | +1d4 no teste de Eixo.               |
| **7. Resistência**          |  Suporte  | V, S, M | 1 **[A]**  |  Toque  | +1d4 no teste de Resistência.        |
| **8. Seta Etérica**         |  Ataque   |  V, S   | 1 **[A]**  |   30m   | Infalível. 1d4+1 Energia.            |
| **9. Raio de Gelo**         |  Ataque   |  V, S   | 2 **[AA]** |   18m   | 1d8 Frio + Reduz Movimento.          |
| **10. Toque Chocante**      |  Ataque   |  V, S   | 2 **[AA]** |  Toque  | 1d8 Elétrico + Anula Reação.         |
| **11. Chama Sagrada**       |  Ataque   |  V, S   | 2 **[AA]** |   18m   | 1d8 Radiante. Ignora Cobertura.      |
| **12. Rajada Mística**      |  Ataque   |  V, S   | 2 **[AA]** |   30m   | 1d10 Energia. Empurra 3m.            |
| **13. Spray de Veneno**     |  Ataque   |  V, S   | 2 **[AA]** |   3m    | 1d12 Veneno (Físico+Resist metade).  |
| **14. Chicote de Espinhos** |  Ataque   | V, S, M | 2 **[AA]** |   9m    | 1d6 Perfurante + Puxa 3m.            |
| **15. Lâmina Verde**        |  Ataque   |  S, M   | 1 **[A]**  |  Toque  | Ataque com Arma + Fogo em adjacente. |

---

### Círculo 1: O Aprendiz (1 EE)

| Nome                  |  Comp   |    Ação    | Alcance | Efeito                                 | Potencializar (+1 Círculo) |
| :-------------------- | :-----: | :--------: | :-----: | :------------------------------------- | :------------------------- |
| **Armadura Etérica**  | V, S, M | 1 **[A]**  |  Toque  | CA = 13 + [Nível] + [Eixo] (8h).       | +1 CA.                     |
| **Mísseis Mágicos**   |  V, S   | 2 **[AA]** |   30m   | 3 setas de 1d4+1 infalíveis.           | +2 Setas.                  |
| **Mãos Flamejantes**  |  V, S   | 2 **[AA]** |   5m    | Cone. 3d6 Fogo (Físico+Resist metade). | +1d6 Dano.                 |
| **Curar Ferimentos**  |  V, S   | 2 **[AA]** |  Toque  | Tocado cura 1d8 + Mental.              | +1d8 Cura.                 |
| **Sono**              | V, S, M | 2 **[AA]** |   18m   | 5d8 HP dormem (Sem Resistência).       | +2d8 HP.                   |
| **Onda de Trovão**    |  V, S   | 2 **[AA]** | Pessoal | 2d8 Trovão (Físico+Resist metade).     | +1d8 Dano.                 |
| **Escudo Etérico**    |  V, S   |   Reação   | Pessoal | +5 CA até seu turno.                   | +1 Rodada Duração.         |
| **Detectar Magia**    |  V, S   | 1 **[A]**  | Pessoal | Sente auras mágicas (10 min).          | +10 min Duração.           |
| **Enfeitiçar Pessoa** |  V, S   | 2 **[AA]** |   9m    | Alvo te vê como amigo (Mental+Resist). | +1 Alvo.                   |
| **Névoa**             | V, S, M | 2 **[AA]** |   18m   | Cobertura total em área.               | +3m Raio.                  |

---

### Círculo 2: O Adepto (2 EE)

| Nome                  |  Comp   |    Ação    | Alcance | Efeito                             | Potencializar (+1 Círculo) |
| :-------------------- | :-----: | :--------: | :-----: | :--------------------------------- | :------------------------- |
| **Invisibilidade**    | V, S, M | 2 **[AA]** |  Toque  | Invisível por 1h (cai se atacar).  | +1 Alvo.                   |
| **Passo de Bruma**    |    V    | 1 **[A]**  | Pessoal | Teleporte 9m (1 Ação **[F]**).     | +9m Distância.             |
| **Teia**              | V, S, M | 2 **[AA]** |   18m   | ÁrEE prende (Físico+Resist nega).  | +3m Área.                  |
| **Raio Ardente**      |  V, S   | 2 **[AA]** |   30m   | 3 raios de fogo. 2d6 cada.         | +1 Raio.                   |
| **Imobilizar Pessoa** | V, S, M | 2 **[AA]** |   18m   | Alvo Paralisado (Mental+Resist).   | +1 Alvo.                   |
| **Arma Mágica**       |  V, S   | 1 **[A]**  |  Toque  | Arma ganha +1 Atq/Dano.            | Vira +2 (no C4) e +3 (C6). |
| **Escuridão**         |  V, M   | 2 **[AA]** |   18m   | Esfera de escuridão mágica.        | +3m Raio.                  |
| **Ver o Invisível**   | V, S, M | 1 **[A]**  | Pessoal | Vê tudo (1h).                      | +1 Alvo (Aliado).          |
| **Despedaçar**        | V, S, M | 2 **[AA]** |   18m   | 3d8 Trovão (Físico+Resist metade). | +1d8 Dano.                 |
| **Sugestão**          |  V, M   | 2 **[AA]** |   9m    | Ordem mental (Mental+Resist nega). | +24h Duração.              |

---

### Círculo 3: O Mestre (3 EE)

| Nome                  |  Comp   |    Ação    | Alcance | Efeito                                        | Potencializar (+1 Círculo) |
| :-------------------- | :-----: | :--------: | :-----: | :-------------------------------------------- | :------------------------- |
| **Bola de Fogo**      | V, S, M | 2 **[AA]** |   45m   | Raio 6m. 8d6 Fogo (Físico+Resist met).        | +1d6 Dano.                 |
| **Relâmpago**         | V, S, M | 2 **[AA]** | Pessoal | Linha 30m. 8d6 Elétrico (Físico+Resist).      | +1d6 Dano.                 |
| **Voo**               | V, S, M | 1 **[A]**  |  Toque  | Deslocamento Voo 18m (10 min).                | +1 Alvo.                   |
| **Contra-Mágica**     |    S    |   Reação   |   18m   | Anula magia sendo lançada.                    | +Chance automática.        |
| **Dissipar Magia**    |  V, S   | 2 **[AA]** |   30m   | Remove efeito mágico ativo.                   | +Chance automática.        |
| **Revivificar**       | V, S, M | 2 **[AA]** |  Toque  | Ressuscita morto há 1 min (300 Ouro).         | +10 min janela de tempo.   |
| **Espírito Guardião** | V, S, M | 2 **[AA]** | Pessoal | Aura de dano 3d8/rodada.                      | +1d8 Dano.                 |
| **Medo**              | V, S, M | 2 **[AA]** | Pessoal | Cone. Inimigos fogem (Mental+Resist).         | +3m Cone.                  |
| **Padrão Hipnótico**  |  S, M   | 2 **[AA]** |   30m   | Incapacitadas (Mental+Resist nega).           | +3m Raio.                  |
| **Velocidade**        | V, S, M | 2 **[AA]** |  Toque  | +2 CA, Dobra Mov, +1 Ação Limitada (Atq/Mov). | +1 Alvo.                   |

---

### Círculo 4: O Especialista (4 EE)

| Nome                         |  Comp   |    Ação    | Alcance | Efeito                                 | Potencializar (+1 Círculo) |
| :--------------------------- | :-----: | :--------: | :-----: | :------------------------------------- | :------------------------- |
| **Polimorfia**               | V, S, M | 2 **[AA]** |   18m   | Virar besta (Mental+Resist nega).      | +1 Alvo.                   |
| **Porta Dimensional**        |    V    | 2 **[AA]** |  150m   | Teleporte 150m com 1 passageiro.       | +1 Passageiro.             |
| **Banimento**                | V, S, M | 2 **[AA]** |   18m   | Alvo expulso (Mental+Resist nega).     | +1 Alvo.                   |
| **Muralha de Fogo**          | V, S, M | 2 **[AA]** |   30m   | Parede causa 5d8 Fogo.                 | +1d8 Dano.                 |
| **Tentáculos Negros**        | V, S, M | 2 **[AA]** |   30m   | ÁrEE prende e dano (Físico+Resist).    | +1d6 Dano.                 |
| **Olho Etérico**             | V, S, M | 1 **[A]**  |   30m   | Sensor invisível para espiar (1h).     | +1h Duração.               |
| **Assassino Fantasmagórico** |  V, S   | 2 **[AA]** |   30m   | 4d10 Psi (+Aterrorizado) (Mental+Res). | +1d10 Dano.                |
| **Pele de Pedra**            | V, S, M | 2 **[AA]** |  Toque  | Concede Resistência a Físico.          | +1 Alvo.                   |
| **Tempestade de Gelo**       | V, S, M | 2 **[AA]** |   90m   | 2d8 Esmag + 4d6 Frio (Físico+Resist).  | +1d6 Frio.                 |
| **Guardião da Fé**           | V, S, M | 2 **[AA]** |   9m    | Sentinela causa 60 dano total.         | +20 Dano Total.            |

---

### Círculo 5: O Arquimago (5 EE)

| Nome                  |  Comp   |    Ação    | Alcance | Efeito                                     | Potencializar (+1 Círculo) |
| :-------------------- | :-----: | :--------: | :-----: | :----------------------------------------- | :------------------------- |
| **Muralha de Força**  | V, S, M | 2 **[AA]** |   30m   | Barreira indestrutível.                    | +3m Comprimento.           |
| **Cone de Frio**      | V, S, M | 2 **[AA]** | Pessoal | Cone. 8d8 Frio (Físico+Resist metade).     | +1d8 Dano.                 |
| **Dominar Pessoa**    |  V, S   | 2 **[AA]** |   18m   | Controle total (Mental+Resist nega).       | +Duração (até 8h).         |
| **Telecinesia**       |  V, S   | 2 **[AA]** |   18m   | Move objetos/criaturas pesadas.            | +200kg Limite.             |
| **Curar em Massa**    |  V, S   | 2 **[AA]** |   18m   | Cura 3d8+Mental em área grande.            | +1d8 Cura.                 |
| **Praga de Insetos**  | V, S, M | 2 **[AA]** |   90m   | Nuvem causa 4d10 Perfurante/turno.         | +1d10 Dano.                |
| **Animar Objetos**    |  V, S   | 2 **[AA]** |   30m   | Cria exército de objetos voadores.         | +2 Objetos.                |
| **Âncora Planar**     |  V, S   |     1h     |  Toque  | Prende demônio/anjo a serviço.             | +Duração (até 10 dias).    |
| **Reviver os Mortos** | V, S, M |     1h     |  Toque  | Ressuscita morto há 10 dias (500 Ouro).    | N/A                        |
| **Sonho**             | V, S, M |   1 min    | Global  | Mensagem ou pesadelo à distância infinita. | +1 Alvo.                   |

---

### Círculo 6: O Grão-Mestre (6 EE)

| Nome                           |  Comp   |    Ação    | Alcance | Efeito                                 | Potencializar (+1 Círculo) |
| :----------------------------- | :-----: | :--------: | :-----: | :------------------------------------- | :------------------------- |
| **Desintegrar**                | V, S, M | 2 **[AA]** |   18m   | 10d6+40 Força (Físico+Resist metade).  | +3d6 Dano.                 |
| **Globo de Invulnerabilidade** | V, S, M | 2 **[AA]** | Pessoal | Imune a magias de Círculo 5 ou menor.  | +1 Círculo bloqueado.      |
| **Visão da Verdade**           | V, S, M | 1 **[A]**  |  Toque  | Vê tudo (ilusão, invisível, segredos). | +1 Alvo (Aliado).          |
| **Cura Completa (Heal)**       |  V, S   | 2 **[AA]** |   18m   | Cura 70 HP e remove doenças/cegueira.  | +10 HP.                    |
| **Sugestão em Massa**          |  V, M   | 2 **[AA]** |   18m   | Controla 12 alvos (Mental+Resist).     | +12 Criaturas.             |
| **Corrente de Relâmpagos**     | V, S, M | 2 **[AA]** |   45m   | 10d8 Raio (Físico+Resist metade).      | +1d8 Dano.                 |
| **Dança Irresistível**         |    V    | 2 **[AA]** |   9m    | Alvo dança (Mental+Resist nega).       | N/A                        |
| **Mover Terra**                | V, S, M | 2 **[AA]** |   30m   | Altera o terreno permanentemente.      | +ÁrEE afetada.             |
| **Palavra de Recordação**      |    V    | 1 **[A]**  | Pessoal | Teleporte para "santuário" preparado.  | +1 Alvo Extra.             |
| **Banquete de Heróis**         | V, S, M |   10 min   |  Toque  | Imunidade a Veneno/Medo + HP Max.      | +5 HP Max.                 |

---

### Círculo 7: O Lendário (7 EE)

| Nome                         |  Comp   |    Ação    | Alcance | Efeito                                    | Potencializar (+1 Círculo) |
| :--------------------------- | :-----: | :--------: | :-----: | :---------------------------------------- | :------------------------- |
| **Teleporte**                |    V    | 2 **[AA]** |  Toque  | Viagem instantânEE para qualquer lugar.   | +2 Passageiros.            |
| **Bola de Fogo Controlável** | V, S, M | 2 **[AA]** |   45m   | Esfera flamejante dura 1 min.             | +1d6 Dano.                 |
| **Dedo da Morte**            |  V, S   | 2 **[AA]** |   18m   | 7d8+30 Necro (Físico+Resist metade).      | N/A                        |
| **Jaula de Força**           | V, S, M | 2 **[AA]** |   30m   | Prisão inescapável (sem teste).           | +1h Duração.               |
| **Reverter a Gravidade**     | V, S, M | 2 **[AA]** |   30m   | Gravidade invertida (Físico+Resist).      | +3m Raio.                  |
| **Forma Etérea**             |  V, S   | 2 **[AA]** | Pessoal | Você entra no Plano Etéreo (intocável).   | +1 Alvo.                   |
| **Regeneração**              | V, S, M |   1 min    |  Toque  | Alvo cura 4d8+15 e regenera membros.      | +10 HP Cura.               |
| **Ressurreição**             | V, S, M |     1h     |  Toque  | Ressuscita morto há 1 século (1000 Ouro). | N/A                        |
| **Palavra de Poder: Dor**    |    V    | 1 **[A]**  |   18m   | <100 HP: Debilita (Sem Teste).            | Sobe limite para <120 HP.  |
| **Mansão Magnífica**         | V, S, M |   1 min    |   90m   | Cria casa extra-dimensional segura.       | N/A                        |

---

### Círculo 8: O Semideus (8 EE)

| Nome                           |  Comp   |    Ação     | Alcance | Efeito                                           | Potencializar (+1 Círculo) |
| :----------------------------- | :-----: | :---------: | :-----: | :----------------------------------------------- | :------------------------- |
| **Terremoto**                  | V, S, M | 3 **[AAA]** |  100m   | Abre fendas (Físico+Resist nega).                | +10m Raio.                 |
| **Dominar Monstro**            |  V, S   | 2 **[AA]**  |   18m   | Controle total (Mental+Resist nega).             | +Duração (até 8h).         |
| **Explosão Solar**             | V, S, M | 2 **[AA]**  |   45m   | 12d6 Rad (Físico+Resist metade+Cego).            | +2d6 Dano.                 |
| **Mente Vazia**                |  V, S   |  1 **[A]**  |  Toque  | Imunidade a Dano Psíquico e Leitura.             | +1 Alvo (Aliado).          |
| **Clone**                      | V, S, M |     1h      |  Toque  | Cria corpo reserva. Se morrer, alma vai pra ele. | N/A                        |
| **Antipatia/Simpatia**         | V, S, M |     1h      |   18m   | Atrai ou repele tipo de criatura (10 dias).      | +Duração (Permanente).     |
| **Labirinto**                  |  V, S   | 2 **[AA]**  |   18m   | Labirinto (Mental+Conflito p/ sair).             | N/A                        |
| **Palavra de Poder: Atordoar** |    V    |  1 **[A]**  |   18m   | <150 HP: Atordoado instantâneo.                  | Sobe limite para <180 HP.  |
| **Nuvem Incendiária**          |  V, S   | 2 **[AA]**  |   45m   | 10d8 Fogo (Físico+Resist metade).                | +2d8 Dano.                 |
| **Controlar o Clima**          | V, S, M |   10 min    | Pessoal | Muda o clima da região (chuva, sol, neve).       | +Velocidade de Mudança.    |

---

### Círculo 9: O Celestial (9 EE)

| Nome                        |  Comp   |    Ação     | Alcance | Efeito                                                              |
| :-------------------------- | :-----: | :---------: | :-----: | :------------------------------------------------------------------ |
| **Desejo (Wish)**           |    V    | 3 **[AAA]** | Global  | Altera a realidade. Copia qualquer magia. Perde 3 Físico se abusar. |
| **Chuva de Meteoros**       |  V, S   | 3 **[AAA]** |  1.5km  | 40d6 dano (Físico+Resist metade).                                   |
| **Parar o Tempo**           |    V    |  1 **[A]**  | Pessoal | 1d4+1 rodadas extras consecutivas.                                  |
| **Palavra de Poder: Matar** |    V    |  1 **[A]**  |   18m   | <100 HP: Morre instantaneamente. Sem teste.                         |
| **Ressurreição Verdadeira** | V, S, M |     1h      |  Toque  | Ressuscita qualquer um, até sem corpo (25.000 Ouro).                |
| **Metamorfose**             |  V, S   | 2 **[AA]**  | Pessoal | Vira qualquer criatura (Dragão, Gigante) com todo HP/Habilidades.   |
| **Sexto Sentido**           | V, S, M |    1 min    | Pessoal | Vê o futuro próximo (imune a surpresa, **+5 em todos os testes**).  |
| **Prisão Implanar**         | V, S, M |    1 min    |   18m   | Aprisiona criatura eternamente em gema ou subsolo.                  |
| **Portal**                  | V, S, M | 2 **[AA]**  |   18m   | Abre portal direto para entidade/deus em outro plano.               |
| **Tempestade da Vingança**  |  V, S   | 3 **[AAA]** | Global  | Chuva ácida, raios e granizo em área de 1km.                        |

---

### Círculo 10: Magias Proibidas (10 EE)

_Feitiços que violam as Leis da Criação. Apenas para Nível 20._

| Nome                     |  Comp   |    Ação     | Alcance | Efeito Épico                                                |
| :----------------------- | :-----: | :---------: | :-----: | :---------------------------------------------------------- |
| **1. Criar Vida**        | V, S, M |   Ritual    |  Toque  | Cria uma espécie nova ou senciente permanente.              |
| **2. Karsus's Avatar**   | V, S, M |   Ritual    | Pessoal | Tenta roubar o poder de um Deus temporariamente.            |
| **3. Reescrita**         | V, S, M | 3 **[AAA]** | Global  | Apaga um evento da história como se nunca tivesse ocorrido. |
| **4. Morte Continental** | V, S, M |   Ritual    | Global  | Mata todas as formas de vida fraca em um reino.             |
| **5. Montanha Viva**     | V, S, M | 3 **[AAA]** | Toque.  | Levanta uma montanha e a faz voar (cria cidade voadora).    |

---

## Códex de Metamagias (As 40 Quebras)

> **Diferenciação Tática:** Este Códex trata de **Metamagias** (modificadores individuais para magias). Para coordenação entre aliados no campo de batalha e fusão de ações, consulte o [Códex de Sinergia: A Forja Tática](file:///c:/Users/Pichau/Desktop/o%20mundo%20de%20pandorha%20-%20livro/Sistemas/Pandorha/sistema%20consolidado/docs/regras/26_Codex_Sinergia_Forja_Tatica.md).

## ⚙️ REGRAS GERAIS DE APLICAÇÃO (A LEI DA RESSONÂNCIA)

Para evitar paradoxos mágicos, o sistema utiliza regras estritas de modificação etérica:

1. **A Lei dos Traços (Keywords):** Uma Metamagia só pode ser aplicada a uma magia se esta possuir pelo menos um dos **Traços Exigidos** listados na Metamagia (ex: `[Cura]`, `[Área]`, `[Projétil]`).
2. **Limite de Foco:** O conjurador só pode aplicar **UMA (1)** destas Metamagias a um feitiço por acção. Não é possível empilhar múltiplas Metamagias na mesma magia a não ser que um Artefato de Tier IV dite o contrário.
3. **Ativação Integrada:** Adicionar uma Metamagia não consome Acções extra. O jogador gasta a Energia Etérica (EE) exigida no momento da conjuração e a Metamagia aplica-se imediatamente.
4. **Reembolso Etérico (Crítico):** Se rolar um Sucesso Crítico (passar por 10 ou mais na Dificuldade) ao conjurar uma magia com uma destas Metamagias activas, a EE gasta especificamente na Metamagia é imediatamente devolvida ao conjurador.

## 🛡️ METAMAGIAS DE CURA E SOBREVIVÊNCIA

### 1. Ressonante (A Multiplicadora)

- **Custo de Upcast:** +2 EE por cada nível de multiplicador (+2 EE = Cura x2; +4 EE = Cura x3).
- **Efeito Mecânico:** Multiplica o resultado final e total dos dados rolados para curar. (Ex: rola 1d8+3, resultando em 10; com +2 EE, cura 20 HP).
- **Traços Exigidos:** `[Cura]`, `[Regeneração]`
- **Magias Compatíveis:** Toque de Vida, Sopro Reparador, Curar Ferimentos Críticos, Reconstrução Etérica, Aura de Vitalidade.

### 2. Baluarte (A Defensiva)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Além do efeito original do feitiço, o alvo ganha **HP Temporário** igual a `10 + (Eixo Mental x 2)`.
- **Traços Exigidos:** `[Abjuração]`, `[Cura]`, `[Suporte]`
- **Magias Compatíveis:** Armadura Mágica, Escudo Arcano, Toque de Vida, Santuário, Cúpula de Proteção, Pele de Pedra.

### 3. Purificadora (A Limpeza)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Remove imediatamente 1 Condição negativa não-permanente à escolha do alvo (como _Envenenado_, _Sangrando_, _Cego_).
- **Traços Exigidos:** `[Cura]`, `[Suporte Divino]`
- **Magias Compatíveis:** Purificar Alimentos/Água, Toque de Vida, Restauração Menor, Vento Divino, Cura Completa.

### 4. Vampírica (A Sanguessuga)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** O conjurador recupera HP igual a **50% do dano letal causado** a um alvo primário atingido pela magia.
- **Traços Exigidos:** `[Necromancia]`, `[Trevas]`
- **Magias Compatíveis:** Toque Pútrido, Drenar Vida, Raio Enfraquecedor, Nuvem Necrótica, Dedo da Morte.

## ⚔️ METAMAGIAS OFENSIVAS E DE DESTRUIÇÃO

### 5. Corrente (O Relâmpago)

- **Custo de Upcast:** +2 EE por cada "salto" extra (máx. 3 saltos).
- **Efeito Mecânico:** Se o ataque acertar, a magia salta para um novo alvo num raio de 4,5m usando o mesmo resultado da rolagem de ataque inicial.
- **Traços Exigidos:** `[Projétil]`, `[Alvo Único]`, `[Elétrico/Ácido]`
- **Magias Compatíveis:** Seta Etérica, Toque Chocante, Dardo de Fogo, Flecha Ácida, Lança de Relâmpago.

### 6. Perfurante (O Fura-Armaduras)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Ignora completamente a Redução de Dano (RD) passiva do inimigo e trata Imunidades a esse elemento como "Resistências" (dano cortado a meio).
- **Traços Exigidos:** `[Projétil]`, `[Dano Direto]`
- **Magias Compatíveis:** Seta Etérica, Raio Ardente, Dardo de Fogo, Lança de Relâmpago, Desintegrar.

### 7. Brutal (A Massiva)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** Resultados de "1" e "2" rolados nos dados de dano são **automaticamente tratados como o valor máximo** desse dado.
- **Traços Exigidos:** `[Área]`, `[Dano Direto Massivo]`
- **Magias Compatíveis:** Mãos Flamejantes, Onda de Choque, Bola de Fogo, Tempestade de Relâmpagos, Chuva de Meteoros.

### 8. Transmutada (A Fraqueza)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** Altera o tipo elementar original da magia (ex: de Fogo para Gelo) no momento da conjuração.
- **Traços Exigidos:** `[Elemental]`
- **Magias Compatíveis:** Raio Gélido, Toque Chocante, Bola de Fogo, Lança de Relâmpago, Cone de Frio.

### 9. Ricochete (A Oportunidade)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** Se a sua rolagem de ataque falhar, pode rolar o ataque novamente, mas **apenas contra um inimigo adjacente (1,5m)** ao primeiro alvo.
- **Traços Exigidos:** `[Projétil]`
- **Magias Compatíveis:** Seta Etérica, Dardo de Fogo, Flecha Ácida, Lança de Relâmpago.

## 🗺️ METAMAGIAS DE CONTROLO DE CAMPO E TEMPO

### 10. Ampla (A Expansão)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Duplica o tamanho da área de efeito original do feitiço.
- **Traços Exigidos:** `[Área]`
- **Magias Compatíveis:** Mãos Flamejantes, Nuvem de Adagas, Teia, Escuridão, Bola de Fogo, Nevasca.

### 11. Ancorada (As Correntes)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Inimigos que sofram dano ou falhem a resistência deste feitiço recebem a condição _Imobilizado_ (Velocidade 0) até ao fim do seu próximo turno.
- **Traços Exigidos:** `[Gelo]`, `[Terra]`, `[Gravidade]`, `[Planta]`
- **Magias Compatíveis:** Raio Gélido, Garras da Terra, Prisão de Cristal, Poço Gravitacional.

### 12. Debilitante (O Veneno)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Aplica uma condição à escolha entre _Abalado_ (-1 em testes), _Lento_ (Velocidade -3m) ou _Exposto_ (-2 CA) para durar 1 Ronda.
- **Traços Exigidos:** `[Ilusão]`, `[Psíquico]`, `[Radiação/Veneno]`
- **Magias Compatíveis:** Raio Enfraquecedor, Sussurros Dissonantes, Confusão, Explosão Mental.

### 13. Persistente (A Ameaça)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Magias "Instantâneas" deixam uma Zona Letal (1 Ronda) que causa 50% do dano a quem terminar lá. Magias com duração em Rondas recebem +2 Rondas.
- **Traços Exigidos:** `[Área]`, `[Elemental]`, `[Suporte]`
- **Magias Compatíveis:** Mãos Flamejantes, Chuva Curativa, Bola de Fogo, Muralha de Fogo.

### 14. Ecoante (A Repetição)

- **Custo de Upcast:** +4 EE.
- **Efeito Mecânico:** No **início do seu próximo turno** , a magia é disparada novamente a partir do mesmo ponto de origem (sem gastar Ações/rolagens), causando 50% do dano original.
- **Traços Exigidos:** `[Área]`, `[Explosão]`, `[Luz/Trevas]`
- **Magias Compatíveis:** Onda de Choque, Bola de Fogo, Pilar de Chamas, Chuva de Meteoros.

### 15. Protetora (A Barreira)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Aliados dentro da Área de Efeito do feitiço não sofrem dano e ganham **+2 na CA e Resistências** até ao próximo turno do conjurador.
- **Traços Exigidos:** `[Área]`, `[Dano]`
- **Magias Compatíveis:** Mãos Flamejantes, Nuvem de Adagas, Bola de Fogo, Cone de Frio, Chuva de Meteoros.

## 🧠 METAMAGIAS TÁCTICAS E DE MODIFICAÇÃO DE DADOS

### 16. Gêmea (A Dupla Face)

- **Custo de Upcast:** Igual ao Custo da Magia (Mínimo de +1 EE).
- **Efeito Mecânico:** O feitiço divide-se. Pode seleccionar um segundo alvo diferente dentro do alcance, fazendo uma rolagem separada.
- **Traços Exigidos:** `[Alvo Único]`
- **Magias Compatíveis:** Seta Etérica, Toque de Vida, Raio Gélido, Sugestão, Dedo da Morte, Banimento.

### 17. Oculta / Subtil (O Silêncio)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** A magia não possui componentes verbais ou visuais. Conjurá-la no corpo a corpo **não provoca Ataques de Oportunidade** , e conjurá-la escondido **não quebra Furtividade** .
- **Traços Exigidos:** `[Ilusão]`, `[Encantamento]`, `[Social]`
- **Magias Compatíveis:** Sugestão, Mensagem, Invisibilidade, Dominar Mente, Modificar Memória.

### 18. Extensa / Sniper (O Olho de Águia)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** Duplica o alcance de conjuração. Magias de "Toque" passam a ter alcance Curto (9 metros).
- **Traços Exigidos:** `[Projétil]`, `[Toque]`, `[Alvo Único]`
- **Magias Compatíveis:** Toque de Vida, Toque Chocante, Seta Etérica, Curar Ferimentos Críticos, Reviver.

### 19. Implacável (A Condenação)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** O alvo primário é obrigado a rolar o teste de Resistência com **Desvantagem** .
- **Traços Exigidos:** `[Mental]`, `[Controle]`
- **Magias Compatíveis:** Enfeitiçar Pessoa, Cegueira/Surdez, Dominar Mente, Confusão, Petrificação.

### 20. Inexpugnável (A Determinação Divina)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** A magia **não pode ser cancelada ou interrompida** por Contra-Mágicas. Se sofrer dano enquanto a canaliza, não precisa rolar Concentração.
- **Traços Exigidos:** `[Ritual]`, `[Invocação]`, `[Ressurreição]`
- **Magias Compatíveis:** Encontrar Familiar, Reviver, Ressurreição, Desejo, Portão Etérico.

## 🐺 METAMAGIAS DE INVOCAÇÃO E ANIMAÇÃO

### 21. Frenética (A Sede de Sangue)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** A criatura invocada ou Familiar pode realizar imediatamente **uma Acção de Ataque ou Movimento gratuita** no momento em que é conjurada.
- **Traços Exigidos:** `[Invocação]`, `[Animação]`, `[Familiar]`
- **Magias Compatíveis:** Encontrar Familiar, Animar Mortos, Invocar Elemental, Arma Espiritual.

### 22. Colossal (O Titã)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** A criatura invocada torna-se de uma categoria de tamanho maior, ganha **HP extra igual a (Eixo Mental x 5)** e todos os ataques físicos causam +1 Dado de Dano.
- **Traços Exigidos:** `[Invocação]`
- **Magias Compatíveis:** Invocar Besta, Invocar Elemental, Montada Fantasma, Aliado Extraplanar.

### 23. Partilhada (A Simbiose)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** O conjurador pode lançar qualquer feitiço de `[Projétil]` ou `[Toque]` como se estivesse no espaço físico ocupado pela sua criatura invocada.
- **Traços Exigidos:** `[Invocação]`, `[Familiar]`
- **Magias Compatíveis:** Encontrar Familiar, Invocar Sombra, Simulacro.

### 24. Explosiva (O Mártir)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Quando a invocação ou ilusão chega a 0 HP (ou a magia termina), ela detona causando dano de Força igual a **2d6 + Eixo Mental** num raio de 3m.
- **Traços Exigidos:** `[Invocação]`, `[Ilusão]`
- **Magias Compatíveis:** Imagem Maior, Animar Mortos, Invocar Elemental Menor.

## 🏃 METAMAGIAS DE MOBILIDADE E REPOSICIONAMENTO

### 25. Deslizante (O Passo do Vento)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** Conjurar esta magia impulsiona o conjurador, permitindo-lhe mover-se até **3 metros (2 quadrados) grátis** sem provocar Ataques de Oportunidade.
- **Traços Exigidos:** `[Pessoal]`, `[Toque]`, `[Alvo Único]`
- **Magias Compatíveis:** Passo Nebuloso, Toque Chocante, Armadura Mágica, Escudo Arcano.

### 26. Repulsora (O Aríete)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Inimigos que sofram dano ou falhem a resistência são **empurrados 4,5 metros (3 quadrados)** na direcção oposta ao conjurador.
- **Traços Exigidos:** `[Dano Direto]`, `[Projétil]`, `[Área]`
- **Magias Compatíveis:** Seta Etérica, Onda de Choque, Mãos Flamejantes, Cone de Frio.

### 27. Atrativa (O Vórtice)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Inimigos afectados são **puxados 4,5 metros (3 quadrados)** em direcção ao centro da Área ou do conjurador.
- **Traços Exigidos:** `[Área]`, `[Controle]`, `[Força]`
- **Magias Compatíveis:** Tentáculos Negros, Esfera Gravitacional, Raio Trator, Implosão.

### 28. Permutada (A Troca)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** Se a magia atingir (e o alvo não resistir), o conjurador **troca fisicamente de posição** com a criatura atingida, teleportando-se.
- **Traços Exigidos:** `[Teletransporte]`, `[Alvo Único]`, `[Ilusão]`
- **Magias Compatíveis:** Passo Nebuloso, Sugestão, Dardo de Ilusão, Portal Menor.

## ⚙️ METAMAGIAS DE REAÇÃO E CONTINGÊNCIA

### 29. Dormente (A Mina Terrestre)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** A magia é lançada invisível sobre um quadrado vazio. Fica "dormente" por 1 hora e detona automaticamente na primeira criatura que pisar o quadrado.
- **Traços Exigidos:** `[Área]`, `[Dano Direto]`, `[Explosão]`
- **Magias Compatíveis:** Bola de Fogo, Onda de Choque, Crescimento de Espinhos.

### 30. Vingativa (O Contra-Ataque)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** Pode conjurar a magia como uma **Reação **[R]\*\*\*\* no exato momento em que sofre dano físico de um inimigo.
- **Traços Exigidos:** `[Defesa]`, `[Projétil]`, `[Toque]`
- **Magias Compatíveis:** Toque Chocante, Raio Gélido, Escudo Arcano, Seta Etérica.

### 31. Condicional (O Plano B)

- **Custo de Upcast:** +4 EE.
- **Efeito Mecânico:** A magia é armazenada no alvo com um gatilho ditado (ex: "Quando o alvo chegar a 0 HP"). Ao engatilhar, activa-se instantaneamente, sem gastar acções.
- **Traços Exigidos:** `[Cura]`, `[Abjuração]`, `[Suporte]`
- **Magias Compatíveis:** Curar Ferimentos, Reviver, Invisibilidade, Cúpula de Proteção.

### 32. Espelhada (A Ganância)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Ao curar ou bufar um aliado com a magia, o conjurador **recebe uma cópia da mesma** em si próprio com metade do efeito (ou metade da duração).
- **Traços Exigidos:** `[Buff]`, `[Cura]`
- **Magias Compatíveis:** Invisibilidade, Voo, Pele de Pedra, Toque de Vida, Velocidade.

## 🔎 METAMAGIAS DE UTILIDADE E EXPLORAÇÃO AMBIENTAL

### 33. Eterna (O Dia Sem Fim)

- **Custo de Upcast:** +3 EE.
- **Efeito Mecânico:** Magias que duram "Minutos" ou "Horas" passam a durar **exatas 24 horas** , terminando apenas no amanhecer seguinte ou quando dissipadas.
- **Traços Exigidos:** `[Buff]`, `[Suporte]`, `[Utilitária]`
- **Magias Compatíveis:** Armadura Mágica, Compreender Idiomas, Respirar na Água.

### 34. Reveladora (A Luz da Verdade)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** Qualquer criatura invisível atingida ou na área **perde a invisibilidade** , e ilusões de círculo inferior na área são dissipadas.
- **Traços Exigidos:** `[Área]`, `[Luz]`, `[Adivinhação]`
- **Magias Compatíveis:** Explosão Solar Menor, Fogo das Fadas, Chama Contínua.

### 35. Moldável (A Escultura)

- **Custo de Upcast:** +1 EE.
- **Efeito Mecânico:** Pode alterar a forma geométrica de uma Magia de Área (ex: transformar um "Cone" numa "Linha recta" ou um "Cubo" numa "Esfera").
- **Traços Exigidos:** `[Área]`
- **Magias Compatíveis:** Mãos Flamejantes, Bola de Fogo, Cone de Frio, Nuvem de Adagas.

### 36. Incorpórea (A Fantasma)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** O feitiço **ignora Cobertura Total** e pode atravessar até 1 metro de barreiras sólidas para atingir alvos do outro lado.
- **Traços Exigidos:** `[Projétil]`, `[Alvo Único]`, `[Adivinhação]`
- **Magias Compatíveis:** Seta Etérica, Marca do Caçador, Desintegrar, Palavra de Poder.

## 🌀 METAMAGIAS DE CAOS, SIFÃO E ESTRAGOS

### 37. Cataclísmica (A Demolidora)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** O feitiço causa o **dobro do dano a objetos inanimados, estruturas (paredes, portas) e Construtos** .
- **Traços Exigidos:** `[Terra]`, `[Fogo]`, `[Explosão]`, `[Força]`
- **Magias Compatíveis:** Terremoto, Bola de Fogo, Onda de Choque, Despedaçar.

### 38. Instável (Os Dados Explosivos)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Sempre que rolar o **valor máximo possível num dado de dano** (ex: um 8 num d8), rola esse dado de novo e **soma** o valor ao total.
- **Traços Exigidos:** `[Dano Direto]`, `[Caos]`
- **Magias Compatíveis:** Tempestade de Caos, Bola de Fogo, Desintegrar.

### 39. Ofuscante (O Clarão)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** Alvos que falhem o Teste de Resistência desta magia ficam **Cegos ou Surdos (à escolha)** até ao fim do seu próximo turno.
- **Traços Exigidos:** `[Luz]`, `[Trovão]`, `[Área]`
- **Magias Compatíveis:** Explosão Solar, Despedaçar, Relâmpago, Pilar de Chamas.

### 40. Parasítica (A Transferência)

- **Custo de Upcast:** +2 EE.
- **Efeito Mecânico:** O conjurador pode transferir 1 Condição Negativa da qual sofra (ex: _Sangrando_, _Envenenado_) para o alvo atingido. O conjurador é curado e o alvo passa a sofrê-la.
- **Traços Exigidos:** `[Necromancia]`, `[Maldição]`, `[Toque]`
- **Magias Compatíveis:** Raio Enfraquecedor, Toque Pútrido, Drenar Vida, Praga.

---

## A Arte da Tecelagem (Aquisição de Metamagias)

As Metamagias Universais não são conhecimentos banais que qualquer aprendiz domina. Elas são quebras na lei da física e da magia, exigindo estudo, sacrifício e capacidade mental profunda.

Personagens conjuradores (como o Tecelão, Emissário ou Caçador Místico) não possuem acesso automático a todas as Metamagias do sistema. Eles devem **aprender e gravar** estas Metamagias no seu Grimório, Símbolo Sagrado ou Memória Muscular.

## 1. O DESPERTAR INATO (PROGRESSÃO POR TIER)

A forma mais básica de aprender Metamagias é através do amadurecimento do poder do herói. A mente do conjurador expande-se naturalmente à medida que ele avança de Tier.

- **Nível 1 (O Iniciado):** No momento da criação da ficha, o conjurador escolhe e aprende gratuitamente **2 Metamagias Universais** à sua escolha.
- **Avanço de Tier (O Mestre):** Sempre que o personagem atinge um novo Tier de poder (Níveis 6, 11 e 16), ele tem um momento de epifania mágica e aprende **1 Metamagia Universal** gratuitamente.

_Resumo Inato: Um conjurador que vá do Nível 1 ao 20 aprenderá apenas 5 Metamagias de forma totalmente gratuita. Para dominar mais, ele precisará de explorar o mundo._

## 2. ESTUDO E PESQUISA (A REGRA DE DOWNTIME E OURO)

Pandorha recompensa a exploração. As Metamagias restantes podem ser encontradas no mundo sob a forma de Tomos Antigos, Runas em ruínas, ou ensinadas por Arquimagos e Entidades.

Para adicionar uma Metamagia encontrada ao seu repertório, o personagem deve gastar tempo (_Downtime_) e recursos financeiros (Ouro) para traduzir, praticar e fundir esse conhecimento à sua alma.

### Tabela de Custos de Estudo (Baseado no custo de EE da Metamagia)

O tempo e o ouro exigidos dependem do quão complexa a Metamagia é (medido pelo seu Custo de Upcast em EE).

| Custo de Upcast da Metamagia           | Tempo de Estudo (Downtime) | Custo em Ouro (Materiais/Oferendas) |
| -------------------------------------- | -------------------------- | ----------------------------------- |
| **+1 EE** (Ex: _Ricochete, Oculta_)    | 1 Semana                   | 150 Ouro                            |
| **+2 EE** (Ex: _Corrente, Baluarte_)   | 2 Semanas                  | 500 Ouro                            |
| **+3 EE** (Ex: _Vampírica, Brutal_)    | 1 Mês (4 Semanas)          | 1.500 Ouro                          |
| **+4 EE** (Ex: _Ecoante, Condicional_) | 2 Meses (8 Semanas)        | 5.000 Ouro                          |

_Nota do Mestre: Esta regra serve como um excelente "Gold Sink" (Sumidouro de Ouro). Permite que os jogadores tenham um motivo para acumular fortunas em níveis altos, investindo o ouro directamente na versatilidade do seu poder, sem comprar meros "bónus de +1"._

## 3. O TALENTO "MESTRE DA TECELAGEM"

Se um jogador desejar focar a sua _build_ inteiramente na versatilidade em vez de puro poder de atributos, ele pode sacrificar os seus Talentos Gerais.

- **Talento Geral: Mestre da Tecelagem** - _Pré-requisito:_ Capacidade de conjurar magias.
  - _Efeito:_ A sua mente é um cofre de segredos arcanos. Ao adquirir este Talento, você escolhe e aprende imediatamente **2 Metamagias Universais** à sua escolha. Pode escolher este talento múltiplas vezes; os seus efeitos acumulam-se.

## 4. LIMITAÇÕES E REGRAS DE SEGURANÇA

### A Barreira de EE (Gating Natural)

Não existe um "Nível Mínimo" exigido para aprender uma Metamagia poderosa como _Ecoante_ (+4 EE). O limite do jogador é o seu próprio recurso. Se um jogador de Nível 1 encontrar e gastar Ouro para aprender _Ecoante_, ele não a conseguirá usar, pois não possui Energia Etérica (EE) máxima suficiente para pagar o custo da magia básica + os 4 EE da Metamagia. O sistema balanceia-se a si mesmo.

### Metamagias em Artefatos

Itens mágicos e Artefatos complexos podem possuir Metamagias embutidas (Ex: "Cajado da Tormenta: Possui a Metamagia _Corrente_ embutida").

- Se você usar a Metamagia **através do item mágico** , você **não precisa de ter a Metamagia aprendida** no seu repertório pessoal. O item "empresta-lhe" esse conhecimento temporariamente enquanto estiver empunhado e sintonizado.
- No entanto, você ainda deve pagar o custo em EE ou PV exigido para a activar.

### Retreino de Metamagias

Seguindo as leis de adaptação de Pandorha, as Metamagias aprendidas podem ser esquecidas para dar lugar a novas.

- Durante a transição de um **Level Up** , o jogador pode optar por "esquecer" 1 Metamagia que conheça e substituí-la por 1 Metamagia Nova do mesmo custo de EE ou inferior, representando a fluidez da sua memória mágica.

---

Este documento contém todas as regras completas de magia em Pandorha, conforme aparecem no sistema.
