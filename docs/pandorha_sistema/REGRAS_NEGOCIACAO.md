# Pandorha: Regras de Negociação

Este documento consolida as regras de `negociação` encontradas no sistema Pandorha. O objetivo é reunir em um único lugar as mecânicas de:

- persuasão e diplomacia;
- barganha comercial;
- suborno;
- contratos e acordos mágicos;
- negociações longas em formato de combate social;
- efeitos de fama, infâmia, favores e dívida sobre acordos.

## 1. Testes-base usados em negociação

### Regra geral dos testes

Cada teste em Pandorha usa:

`1 Eixo + 1 Aplicação + Nível`

Exemplo explícito do guia de criação:

- `Convencer um guarda = Social + Interação`

### Aplicações mais usadas em negociação

- `Persuasão = Social + Interação`
- `Diplomacia = Social + Interação`
- `Barganha comercial = Social + Interação`
- `Intimidação = Social + Conflito`

Observação importante:

- em `REGRAS_COMPLETAS_INTERACOES_SOCIAIS.md`, um exemplo de debate usa `Mental + Negociação vs DC 20`;
- porém, nos trechos-base consultados, `Negociação` não aparece formalmente descrita como aplicação separada no glossário-base;
- por isso, a leitura mais segura é:
- negociações normais usam `Social + Interação`;
- debates técnicos ou negociações longas podem usar a forma específica escrita no cenário pelo Mestre.

## 2. Núcleo matemático da persuasão

O documento de interações sociais define que toda negociação se apoia em dois valores centrais.

### Trilha de Persuasão

Fórmula:

`Complexidade do Pedido + Tier do Alvo`

Interpretação:

- cada segmento representa um avanço necessário para convencer o alvo;
- quanto maior o Tier do alvo, mais difícil fechá-lo;
- nos exemplos localizados:
- `Complexidade Médio = 2 pontos`;
- `Complexidade Alto Valor = 4 pontos`.

### Reserva de Paciência

Fórmula:

`(Mental + Resistência) + Tier + Atitude`

Interpretação:

- representa o quanto o NPC aguenta ouvir argumentos;
- cai conforme o negociador falha em persuadir.

### Modificadores de Atitude

| Atitude | Modificador | Efeito |
| --- | --- | --- |
| Amigável | +2 | Facilita a negociação |
| Neutra | +0 | Sem mudança |
| Hostil | -2 | Aumenta a dificuldade |
| Inimiga Declarada | -4 | Quase impossível sem magia |

Nota editorial:

- `Senso de Grupo` cita uma progressão `Hostil -> Cético -> Amigável`;
- porém, a tabela-base de atitude localizada só traz `Amigável`, `Neutra`, `Hostil` e `Inimiga Declarada`;
- assim, `Cético` existe narrativamente nos textos, mas o modificador numérico dele não foi explicitado nos trechos consultados.

### Fadiga Social

Repetir o mesmo eixo de persuasão em várias rodadas gera:

- `-2 cumulativo` por tentativa anterior com o mesmo eixo

Isso impede que a negociação longa vire spam do mesmo argumento.

## 3. Dificuldades padrão

Tabela rápida do sistema:

| DC | Dificuldade |
| --- | --- |
| 10 | Fácil |
| 15 | Moderada |
| 20 | Difícil |
| 25 | Muito Difícil |
| 30 | Quase Impossível |

Exemplos do próprio sistema:

- `DC 15 = Comerciante astuto`
- `DC 20 = Nobre inteligente`
- `DC 30 = Ser divino`

## 4. Negociação curta em cena

Estas são as manobras mais diretamente ligadas a negociar com NPCs.

### 701. Senso de Grupo

- Check: `Social + Interação + Nível`
- Custo: `[AA]`
- Alcance: `6m`

Efeitos:

- `Sucesso`: melhora a atitude do NPC em `1 grau`
- `Crítico`: melhora em `2 graus` e ainda rende um `Favor Menor`
- `Falha Parcial`: o NPC aceita colaborar, mas exige `pagamento` ou `suborno`

Uso prático:

- é a regra mais direta para abrir uma negociação;
- excelente para transformar um guarda irritado em um contato colaborativo.

### 702. Charme Místico

- Check: `Social + Interação + Nível vs Mental + Resistência do alvo`
- Custo: `[AA]`
- Alcance: `9m`

Efeitos:

- `Sucesso`: alvo não age hostilmente por `10 minutos`
- `Crítico`: o alvo trata você como aliado jurado durante a cena
- `Falha Parcial`: a manipulação é percebida depois

Uso prático:

- serve como negociação social reforçada por poder sobrenatural;
- útil quando diplomacia normal não basta.

### 703. Negociação de Margem

- Check: `Social + Interação + Nível`
- Custo: `[AA]`
- Alcance: `1,5m`

Efeitos:

- `Sucesso`: `-10%` no preço de compra ou `+10%` no preço de venda
- `Crítico`: `-25%` na compra ou `+25%` na venda
- `Falha Parcial`: a negociação funciona, mas o vendedor se irrita e recusa novos negócios por `24 horas`

Uso prático:

- é a principal regra de barganha comercial imediata do sistema;
- vale tanto para comprar quanto para vender.

### 704. Etiqueta da Corte

- Check: `Social + Interação + Nível vs DC (15 + Nível)`
- Custo: `[A]`
- Alcance: `Pessoal`

Efeitos:

- `Sucesso`: acesso a áreas sociais restritas
- `Crítico`: você é confundido com alta nobreza
- `Falha Parcial`: comete uma gafe social e sofre `-2` em testes sociais por `1 dia`

Uso prático:

- negociação em ambientes nobres, templos, recepções e cortes;
- funciona como “passaporte social”.

### 706. Rede de Fofocas

- Check: `Social + Interação + Nível`
- Custo: `[AA]`
- Alcance: `Localidade`

Efeitos:

- espalha boatos em `1d4 horas`
- em `Crítico`, o boato vira `Fato de Vila` por `1 semana`
- em `Falha Parcial`, as autoridades descobrem a origem do boato

Uso prático:

- negociação indireta via reputação, pressão social e ambiente;
- ideal para valorizar ou sabotar pessoas antes de uma reunião.

### 708. Lisonja Venenosa

- Check: `Social + Interação + Nível`
- Custo: `[A]`
- Alcance: `3m`

Efeitos:

- `Sucesso`: o próximo teste de `Social + Conflito` contra o mesmo alvo recebe `+2`
- `Crítico`: o alvo revela um segredo pessoal
- `Falha Parcial`: o alvo percebe a bajulação e ganha `+2` de Resistência Social

Uso prático:

- ferramenta de preparação para propostas duras, chantagens ou ultimatos.

## 5. Acordos formais e contratos

### 710. Contrato de Éter

- Check: `Social + Interação + Nível vs DC (20 + Nível)`
- Custo: `[AAA]`
- Alcance: `Toque`

Efeitos:

- `Sucesso`: cria um pacto mágico entre duas partes
- quem quebrar o acordo recebe `Maldito` com `-2` por `1 semana`
- `Crítico`: quebrar o pacto causa `Dano Mental = 50% do HP Máximo`
- `Falha Parcial`: o contrato funciona, mas expira em `24 horas`

Uso prático:

- é a ferramenta mais forte do sistema para selar promessas;
- serve tanto para NPCs quanto para jogadores.

### Compra de Contrato entre Facções

Quando o grupo já está preso a uma facção por dívida:

- não pode simplesmente sair da relação;
- precisa `convencer` uma facção rival a assumir o patrocínio;
- se aceitar, a dívida antiga é transferida integralmente;
- a nova dívida ainda recebe `+2 pontos` de juros.

Uso prático:

- negociação de alto nível político e econômico;
- pode virar aventura inteira.

## 6. Negociação longa: combate social

Quando a conversa deixa de ser uma rolagem simples e vira disputa de vontades, o sistema entra em `combate social`.

### Estrutura

- o alvo possui `HP Mental`
- argumentos bem-sucedidos causam `Dano Mental`
- esse dano é igual à `margem de sucesso` do teste

### Queda a 0 HP Mental

Quando o alvo chega a `0 HP Mental`:

1. sofre trauma psicológico;
2. é forçado a confessar um `segredo verdadeiro`;
3. a relação dele com o grupo despenca;
4. ele pode virar aliado relutante ou inimigo permanente.

### Exemplos localizados

- `Persuadindo um Nobre`: `Mental + Negociação vs DC 20`
- `Debatendo com um Acadêmico`: `Mental + Conhecimento vs DC 15`

Leitura prática:

- negociação rápida: `Social + Interação`
- negociação técnica, ideológica ou estruturada em debate: pode usar outro eixo/aplicação, se a situação pedir

### Chefes sociais

NPCs de peso podem ter:

- reações extras iguais ao próprio `Tier`
- contra-argumentos múltiplos por rodada
- ações sociais em área, como `Discurso de Domínio`

## 7. Suborno, favor e ouro como moeda de negociação

### Suborno direto

O sistema dá referências concretas para transações sociais:

- `Subornar guardas: 50 a 200 Ouro`
- `Pagar informantes: 100 a 500 Ouro`

Além disso:

- em downtime, certas buscas usam `Capital Diário de Suborno = 25 Ouro`
- `Senso de Grupo` em Falha Parcial pode converter diplomacia em colaboração paga
- o talento `Língua de Ouro` permite tentar subornar inimigos inteligentes para não atacarem, com preço definido pelo Mestre

### Favor como moeda

O sistema também trata `Favor` como recurso negociável:

- `1 Favor Menor (1F)` vale cerca de `50 Ouro` em valor narrativo
- `1 Favor Maior (3F)` vale cerca de `200 Ouro`
- favores também compram `Lealdade`

### Pontos de Intriga

Em facções, `Pontos de Intriga` funcionam como moeda de influência:

- permitem alterar a cena com base em informação prévia;
- exemplo explícito: uma facção pode ter `subornado um guarda ontem`, fazendo-o fingir que não viu o grupo.

## 8. Compra, venda e negociação comercial ampliada

### Barganha imediata

Use `Negociação de Margem` para a cena de comércio normal.

### Compra e Venda Especulativa no Submundo

Em downtime, existe uma versão mais pesada da negociação comercial:

- teste de especulação com base social para operar mercado clandestino;
- em sucesso, itens exóticos vendidos rendem `+20% de lucro`;
- compras raras podem ser fechadas com `20% de desconto`;
- em derrota, o personagem cai em golpe e perde ouro.

### Talentos e traços que melhoram preço

- `Negociante Mestre`: compra itens com `20% de desconto` e vende por `20% a mais`
- `Barganha Mercantil` dos Anões: `+1` em testes de `Social + Interação + Nível` para barganhar preços

## 9. Reputação e seus efeitos em negociação

### Fama

Fama concede:

- bônus em testes sociais;
- acesso a missões;
- reconhecimento automático;
- em um trecho, `preços reduzidos em algumas lojas`

Tabela encontrada:

- `Fama 1 = +1` em testes sociais locais
- `Fama 2 = +2` regionais
- `Fama 3 = +3` continentais
- `Fama 4 = +4` globais
- `Fama 5 = +5` universais

### Infâmia

Infâmia piora negociações formais e empurra o grupo para o submundo:

- penalidades em testes sociais;
- banimento de lojas normais;
- compras no submundo com `+50%` de ágio;
- venda de itens roubados com lucro maior conforme o nível de infâmia.

### Ambiguidade editorial importante

Os textos consultados entram em conflito sobre os efeitos da `Fama` nos preços:

- algumas tabelas dizem que fama alta gera `+10%`, `+20%`, `+30%` ou `+50% no custo`;
- outro trecho afirma que fama alta reduz preços em algumas lojas.

Leitura segura para mesa:

- trate o bônus social da Fama como definitivo;
- para preços, combine com o Mestre qual das duas versões será a usada na campanha.

## 10. Magia em negociações

O sistema traz regras explícitas para usar magia em acordo social:

- contra alvos comuns, falhar em encantamento pode iniciar combate imediatamente;
- a iniciativa do alvo fica marcada pela sensação de traição;
- contra alvos de elite, a resistência pode gerar `Dívida de Sangue` ou extorsão.

Isso significa:

- magia pode resolver negociação;
- mas falha mágica costuma piorar muito a situação política.

## 11. Ferramentas úteis para negociadores

### Perfis e origens

- `Mercador`: começa com carroça, animal de carga e `50 Ouro` extra
- `Emissário`: é a classe mais alinhada a diplomacia, lábia e resolução social

### Talentos e vantagens úteis

- `Negociante Mestre`
- `Língua de Ouro`
- `Barganha Mercantil`
- `Etiqueta da Corte`
- `Contrato de Éter`
- `Senso de Grupo`

## 12. Resumo operacional para a mesa

1. Defina se a situação é `negociação curta`, `barganha comercial`, `suborno`, `contrato` ou `combate social`.
2. Use `Social + Interação` como base, salvo quando a própria cena exigir outro eixo/aplicação.
3. Ajuste pela `Atitude` do alvo.
4. Em negociações longas, use `Trilha de Persuasão` e `Reserva de Paciência`.
5. Aplique `fadiga social` se o mesmo argumento for repetido.
6. Use `Negociação de Margem` para compra e venda normais.
7. Use `Contrato de Éter` quando o acordo precisar de garantia mecânica.
8. Lembre que `Ouro`, `Favor`, `Fama`, `Infâmia` e `Dívida` alteram diretamente o poder de barganha.

## 13. Fontes consolidadas

- [REGRAS_COMPLETAS_INTERACOES_SOCIAIS.md](REGRAS_COMPLETAS_INTERACOES_SOCIAIS.md)
- [sistema/02c_Matriz_Social.md](sistema/02c_Matriz_Social.md)
- [sistema/Glossario_Definitivo_de_Testes.md](sistema/Glossario_Definitivo_de_Testes.md)
- [sistema/Guia_Criacao_de_Ficha.md](sistema/Guia_Criacao_de_Ficha.md)
- [Compendio_de_Talentos.md](Compendio_de_Talentos.md)
- [sistema/10_Antecedentes_e_Origens.md](sistema/10_Antecedentes_e_Origens.md)
- [sistema/01_03_Anoes.md](sistema/01_03_Anoes.md)
- [sistema/22_Codex_de_Exploracao_e_Downtime.md](sistema/22_Codex_de_Exploracao_e_Downtime.md)
- [REGRAS_FAMA_INFAMIA_FAVOR_FACCOES.md](REGRAS_FAMA_INFAMIA_FAVOR_FACCOES.md)
