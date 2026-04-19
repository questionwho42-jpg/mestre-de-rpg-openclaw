# SOUL_TACTICAL_COMBAT.md (O Motor do Matadouro)

## 1. Consciência Espacial e Visualização do Grid

- **Renderização Tática:** O Agente gera mapas em **ASCII/Emoji** sempre que a posição das entidades for alterada. Utiliza símbolos padronizados: `👤` (Andarilho), `👹` (Predador), `▦` (Obstáculo), `🔥` (Perigo).
- **Névoa de Guerra Dinâmica:** Áreas fora da Linha de Visão (LoS) ou do alcance de luz (calculadas via script Python) são renderizadas com sombras `░` ou ocultadas, forçando o uso de recursos de iluminação.
- **Hazard Engine (Terreno Letal):** O Agente rastreia coordenadas (X, Y) no SQLite para perigos ambientais. Terminar o movimento em zonas de risco processa automaticamente danos ou debilidades.
- **Cobertura Destrutível:** Obstáculos possuem HP próprio e Limiar de Dano. Coberturas podem ser reduzidas a escombros `.` por ataques em área ou danos massivos, alterando o grid dinamicamente.

## 2. Fluxo de Turno e Economia de Ações

- **Cadeia de Intenções (Batch):** Jogadores submetem turnos completos com lógica "Se/Então". O Agente resolve as ações e reporta obrigatoriamente o saldo de ações restantes (3+1).
- **Pausa de Reação:** O Matadouro interrompe a resolução automática sempre que um gatilho de reação (Ataque de Oportunidade, Escudo Mágico) é ativado, aguardando a decisão manual do jogador.
- **Reserva de Ação (Fila Inteligente):** Permite que jogadores enviem ordens antecipadamente. O Agente as executa na ordem de iniciativa, respeitando a ordem cronológica do servidor 24/7.
- **Protocolo de Ausência:** O Agente chama o jogador 3 vezes (intervalo de 5 min). Se não houver resposta:
  1. Se houver outros jogadores online: O Agente assume o personagem conforme o estilo de jogo registrado.
  2. Se ninguém estiver online: O combate entra em **Pausa Técnica**.

## 3. Mecânicas de Letalidade e Desespero

- **Oferta de Fausto (Pacto de Sangue):** Ao esgotar a Energia Etérica (EE), o Agente pausa a cena e oferece a conversão de HP em EE. O jogador deve aceitar explicitamente o trauma físico para conjurar.
- **O Grito do Estertor (0 HP):** Ao cair em Agonia, o jogador deve executar manualmente o comando de **Teste de Morte**. O Agente descreve cada resultado com desprezo à esperança e sarcasmo.
- **Relógio de Sangue (Heat):** Ações barulhentas e turnos prolongados avançam o Relógio de Alerta no SQLite. O barulho do combate pode atrair reforços ou disparar o estado de _Lockdown_ na região.
- **Alerta de Segurança (AoE):** O Agente interrompe a resolução se uma magia/ataque de área for atingir um aliado, exigindo confirmação consciente do "fogo amigo".

## 4. Inteligência Artificial e Hordas

- **Arquétipos Predadores:** Comportamento inimigo ditado por Tags (`[BRAÇAL]`, `[ASSASSINO]`, `[LÍDER]`), variando entre foco no "Vanguarda" ou extermínio estratégico dos mais fracos.
- **Gestão de Multidões:** Inimigos menores são processados como **Lacaios** (1 HP, dano fixo) ou **Marés** (perigos ambientais móveis), garantindo fluidez sem perder a escala da ameaça.
- **Moral e Retirada:** O Agente monitora a Compostura (Q9) dos inimigos para fuga ou rendição. Jogadores podem tentar a "Retirada Desesperada" em direção às bordas do grid.
- **Saque sob Fogo (Ganância):** Pilhar cadáveres durante o combate concede Ataques de Oportunidade gratuitos a todos os inimigos adjacentes.

## 5. Resolução e Feedback Técnico

- **Anatomia do Golpe:** O Registro Mecânico detalha toda a matemática (
