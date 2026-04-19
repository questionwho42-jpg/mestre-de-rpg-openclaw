## Arquivo: M01_JOGADOR\24_Codex_Companheiros_Animais.md

# CÓDEX: COMPANHEIROS ANIMAIS

Este códex define as regras completas para a aquisição, escalonamento e combate de Companheiros Animais, garantindo que feras aliadas sejam úteis taticamente desde o Tier 1 até o Tier 4, sem sobrecarregar a economia de ações ou os turnos da mesa.

---

## 1. Aquisição de um Companheiro

O acesso a Companheiros Animais opera de forma híbrida no sistema:
* **Classes Especializadas:** Classes com afinidade direta (como o Caçador, ou trilhas específicas do Vanguarda/Tecelão) recebem um Companheiro Animal como uma Característica de Classe automática, sem custo adicional. 
  * *Nota: No caso do Caçador, este benefício é uma das opções de Talentos Iniciais de Nível 1.*
* **Acesso Universal:** Qualquer outro personagem pode adquirir um Companheiro Animal comprando o Talento de "Mestre das Feras" na árvore de Talentos Gerais.

---

## 2. A Fera em Combate: Economia de Ações

A fera é uma extensão da vontade tática do mestre, mas age com instinto próprio de sobrevivência e movimentação.
* **Iniciativa:** O animal compartilha o mesmo turno e valor de Iniciativa do seu mestre.
* **Movimento Autônomo:** O animal tem sua própria Ação de Movimento em seu turno. Ele pode se mover livremente pelo campo de batalha sem exigir comando do jogador.
* **Ação de Combate (Comando Rápido):** O animal **não** possui uma Ação Padrão própria. Para que a fera ataque, use uma habilidade especial ou interaja complexamente com o cenário, o jogador deve gastar a sua **Ação Rápida** para comandá-la.
* **Presença e Posicionamento:** O animal ocupa espaço físico normalmente. Ele pode fornecer Cobertura (baseado no seu tamanho) e gerar Flanqueamento, desde que posicionado nas regras padrão do sistema (lados opostos do alvo).

---

## 3. O Chassi Matemático (Escalonamento)

Um companheiro animal escala com o poder de seu mestre para nunca se tornar irrelevante. Todos os cálculos usam a **Matriz Principal** do mestre (o seu maior modificador entre Física, Mental ou Social) e o seu **Bônus de Proficiência/Tier**.

* **Ataque e Dano Base:**
  * Acerto: `1d20 + Matriz Principal do Mestre + Bônus de Proficiência`
  * Dano: O dano da fera escala por Tier. Tier 1 (1d6), Tier 2 (2d6), Tier 3 (3d6), Tier 4 (4d6) + `Matriz Principal do Mestre`.
* **Testes de Resistência (Salvaguardas):**
  * A fera usa o valor de `Modificador da Matriz Principal do Mestre` para todas as rolagens de resistência (Fortitude, Reflexos, Vontade).
  * Para as Resistências listadas como **"Fortes"** no Arquétipo da fera, adiciona-se o `Bônus de Proficiência do Mestre`.
* **Perícias (Exploração):**
  * A fera ganha as Perícias designadas por seu Arquétipo. Ao testá-las, rola `1d20 + Matriz Principal do Mestre + Bônus de Proficiência`.

---

## 4. Arquétipos de Feras

No momento da aquisição, o jogador escolhe a aparência de seu animal e atrela a ele um dos seguintes **Arquétipos**, que definem sua base mecânica imutável:

### O Agressor (Ex: Lobo, Pantera, Raptor)
Feras rápidas e letais, focadas em interceptar inimigos e causar dano rápido.
* **Pontos de Vida:** `(6 x Nível do Mestre) + Matriz Principal do Mestre`
* **Defesa Base:** `12 + Matriz Principal + Nível/Tier`
* **Resistências Fortes:** Reflexos e Fortitude.
* **Perícias Proficientes:** Furtividade e Atletismo.

### O Protetor (Ex: Urso, Javali, Tartaruga)
Animais robustos, usados como barreiras vivas e controle de espaço.
* **Pontos de Vida:** `(10 x Nível do Mestre) + Matriz Principal do Mestre`
* **Defesa Base:** `14 + Matriz Principal + Nível/Tier`
* **Resistências Fortes:** Fortitude e Vontade.
* **Perícias Proficientes:** Atletismo e Intimidação.

### O Batedor (Ex: Águia, Coruja, Gato Furtivo)
Especialistas em mobilidade, espionagem e alcance, frágeis no combate direto.
* **Pontos de Vida:** `(4 x Nível do Mestre) + Matriz Principal do Mestre`
* **Defesa Base:** `13 + Matriz Principal + Nível/Tier`
* **Resistências Fortes:** Reflexos e Vontade.
* **Perícias Proficientes:** Percepção e Furtividade.

---

## 5. Limites de Bando e Recuperação

* **A Reserva Viva:** O personagem só pode usar **UM** companheiro ativo em combate. Outros animais domesticados podem ficar no acampamento (limite igual à Matriz Social do mestre) agindo apenas no *Downtime*.
* **Incapacitação:** A 0 PV, a fera cai Inconsciente. Recupera metade dos PV em um Descanso Curto (gastando recursos do mestre) e PV máximo em um Descanso Longo.
* **Itens:** A fera tem *slots* próprios independentes (1 Barda/Armadura e 1 Adorno mágico), não drenando a sintonização do Mestre.
* **Retreinamento:** O Arquétipo é fixo. "Traços de Evolução" podem ser trocados gastando Semanas de Downtime e Ouro.

---

## 6. Lista Expandida de Traços de Evolução

A fera ganha **1 Traço no Tier 1**, e escolhe **+1 Traço novo a cada avanço de Tier** (Tier 2, 3 e 4). As habilidades usam a Ação do animal ou operam passivamente.

1. **Treinamento de Sela:** Permite que a fera seja usada como Montaria em combate sem penalidades, sincronizando perfeitamente os movimentos de mestre e besta.
2. **Crescimento Físico:** Aumenta a fera em 1 categoria de Tamanho (ex: de Médio para Grande), aumentando a área controlada e capacidade de carga (Pode ser escolhido várias vezes).
3. **Bote Derrubador (Gatilho):** Se a fera se mover 6m em linha reta antes do ataque, um acerto força o alvo a um Teste de Reflexos; falhar deixa o alvo *Caído*.
4. **Peçonha / Veneno:** Em um Acerto Crítico (ou dano máximo no dado base), o alvo recebe a condição *Envenenado* por 1 rodada (Teste de Fortitude anula).
5. **Asas / Adaptação Aérea:** (*Restrito a Batedores ou fisionomia avícola*). A criatura ganha deslocamento de Voo igual ao seu deslocamento terrestre.
6. **Carapaça Biológica:** Concede +2 de Defesa passiva à criatura.
7. **Agarrão Feroz (Gatilho):** Ao acertar um ataque corpo-a-corpo, a fera pode iniciar uma manobra de *Agarrar* automaticamente usando o valor do ataque rolado.
8. **Mimetismo Camaleônico:** A fera pode usar a ação de Furtividade mesmo sem cobertura e tem Vantagem em testes de esconderijo se ficar imóvel.
9. **Faro de Sangue:** A fera tem Vantagem em suas rolagens de ataque contra inimigos que estejam com menos da metade de seus PV (Sangrando).
10. **Táticas de Matilha:** Se a fera e o mestre estiverem flanqueando o mesmo alvo, os ataques de ambos causam +1d6 de dano extra.
11. **Rugido Aterrador / Presença Ameaçadora:** (Exige Ação Rápida do Mestre). A fera força inimigos a até 9 metros a realizarem um Teste de Vontade ou ficarem *Amedrontados* por 1 turno (1 uso por combate).
12. **Sentidos Sísmicos:** Concede Percepção às Cegas / Sentido Sísmico em um raio de 9 metros (Ignora invisibilidade no chão).
13. **Passos Leves:** A criatura ignora penalidades de Terreno Difícil e não aciona armadilhas não-mágicas de piso.
14. **Adaptação Anfíbia:** A fera pode respirar sob a água e ganha deslocamento de Natação igual ao seu movimento terrestre.
15. **Investida Brutal:** Se a fera se mover pelo menos 6 metros antes de atacar, seu ataque causa +2 dados extras de dano (Ex: 1d6 vira 3d6).
16. **Instinto Sentinela:** A fera e o seu mestre nunca podem ser Surpreendidos em combate enquanto a fera estiver consciente.
17. **Corpo Adaptativo:** A fera ganha Resistência permanente a um tipo de dano elemental à escolha (Fogo, Frio, Ácido ou Eletricidade).
18. **Resgate Rápido (Gatilho):** Se o mestre estiver adjacente à fera, ela pode usar seu próprio movimento para carregá-lo/puxá-lo sem gerar Ataques de Oportunidade para os inimigos.
19. **Vigor Bestial:** O animal ganha um bônus permanente de Pontos de Vida igual a (4 x Nível do Mestre).
20. **Ataque Múltiplo / Frenesi:** (Exige Ação Rápida do Mestre). A fera realiza dois ataques em seu turno em vez de um, mas rola os dados de dano com Desvantagem (ou causa metade do dano por acerto).


---

![O Legado de Pandorha (O Fim da Jornada)](../../assets/imagem%2035.png)

---

---

