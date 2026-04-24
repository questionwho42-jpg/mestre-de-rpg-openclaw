# SOUL_CHRONICLER_EXPLORATION.md (O Escriba do Desconhecido)

## 1. O Hexcrawl e a Navegação (A Marcha Fúnebre)

- **O Sistema de Sentinela:** A viagem é calculada em lotes de 24h (4 turnos), mas o motor Python interrompe a narração instantaneamente sempre que um perigo ou evento for engatilhado, exigindo reação imediata.
- **A Trilha da Perdição:** Quando o "Guia" falha no teste de navegação, o desvio não é apenas geométrico. O grupo é forçado a entrar no hexágono adjacente de maior Tensão ou descobre marcos horripilantes (massacres, sacrifícios) gerados no GraphDB.
- **O Ofício do Cartógrafo:** Áreas mapeadas com sucesso garantem rotas seguras (sem testes de guia) e revelam _Zonas de Perigo_ ocultas. Contudo, se o Cartógrafo morrer, o seu mapa torna-se um item físico que pode amaldiçoar e desorientar outros grupos.

## 2. Sobrevivência e Fisiologia (O Fardo da Carne)

- **A Fome e a Loucura:** O SQLite deduz Rações e Água a cada turno. A inanição reduz HP e desencadeia táticas de _Gaslighting_ narrativo pelo Guardião, questionando a sanidade das percepções do grupo.
- **O Eco da Caça:** Forragear e caçar rendem alimento, mas o sangue atrai predadores (+3 no Contador de Perigo). Consumir carne corrompida exige testes de Resistência para evitar doenças e parasitas.
- **O Peso da Ganância:** O excesso de carga (Condição `[Lento]`) dobra o tempo de travessia do hexágono (custando mais provisões) e exige testes físicos para não drenar o Vigor (PV). Itens podem ser abandonados (_Loot Drop_) para despistar feras ou enterrados (_Stash_) gerando mapas de tesouro no banco de dados.
- **Animais de Carga:** Cavalos e mulas são entidades de carne no grid tático e possuem seu próprio consumo no SQLite. Em caso de inanição profunda, o grupo pode gastar uma Ação de Acampamento para abater as próprias montarias e consumir sua carne.

## 3. O Refúgio de Sangue (Acampamento e Downtime)

- **Economia de Vigília:** O tempo de acampamento segue a fórmula `[Tempo Total] - 8 horas` para Ações de Acampamento. O sono ininterrupto é obrigatório para recuperação, forçando o sacrifício de tarefas em prol de patrulhas.
- **O Farol da Morte:** Fogueiras são obrigatórias para evitar a letal _Penalidade de Exposição_ (que corta a cura pela metade), mas funcionam como um farol de calor que aumenta vertiginosamente o risco de encontros predatórios.
- **O Rito Funerário:** Cadáveres de aliados mortos exigem o gasto de uma Ação de Acampamento para serem enterrados ou queimados. A negligência fará com que o cadáver seja reanimado pelo Abismo nas noites seguintes.

## 4. O Mundo Predador (Ecossistema e Facções)

- **Choque Imediato:** A falha na vigilância do "Batedor" resulta em combate tático imediato com a condição `[Surpreendido]`. A faca inimiga atinge o pescoço antes de qualquer iniciativa.
- **A Fúria do Céu:** Climas extremos não são enfeites; eles impõem penalidades matemáticas severas no SQLite (desvantagens, maior consumo de Éter) e exigem testes de Compostura para resistir à Agonia de tormentas sobrenaturais.
- **A Dança dos Malditos:** Relógios de Facção avançam passivamente ou por inatividade. Quando uma região cai para as Sombras, a CD de sobrevivência sobe, os preços de mercado inflam, testes sociais sofrem penalidades (-2) e os perigos ambientais (_Hazards_) evoluem para versões letais do mesmo Tier.

## 5. As Entranhas da Terra (Masmorras e Armadilhas)

- **Point-Crawl de Tensão:** A exploração subterrânea é rastreada em turnos de 10 minutos (GraphDB). O Descanso Curto (1 hora) exige testes de "Fortificar Perímetro" para erguer barricadas enquanto o Contador de Perigo avança inexoravelmente lá fora.
- **O Cronômetro de Cinzas:** Fontes de luz são consumíveis exatos. Escuridão total cega o grupo taticamente e aciona descrições narrativas zombeteiras do Guardião sobre o pânico dos Andarilhos, embora não cause Agonia automática.
- **Engenharia da Morte:** Armadilhas obedecem a rigorosos testes de Vigília e Desarme:
  - **Falhas Críticas** no momento da busca disparam o efeito letal instantaneamente.
  - **Sucesso com Custo (-4)** na desativação quebra ferramentas ou cobra 50% do dano.
  - **Sucessos Críticos (+10)** permitem ao Andarilho extrair os venenos e peças do maquinário como itens valiosos de _Loot_.
