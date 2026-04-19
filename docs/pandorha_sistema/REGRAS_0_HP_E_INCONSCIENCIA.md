# Pandorha: Regras de 0 HP, Inconsciência e Estado Moribundo

Este documento consolida as regras do sistema sobre o que acontece quando um personagem cai a `0 HP`, fica `Inconsciente` ou entra em estado `Moribundo`. O foco aqui é o fluxo do personagem jogador: queda, estabilização, ajuda, cura, exceções de classe/origem/equipamento e magias de retorno.

## 1. Fluxo padrão ao cair a 0 HP

1. Quando os HP chegam a `0`, o personagem cai `Inconsciente` e entra no estado `Moribundo`.
2. No início de cada turno, ele faz o `Teste de Morte` ou `Rolagem de Estabilização`:
   `d20 + Físico + Resistência + Nível`
3. A dificuldade é a própria `DC Passiva de Resistência`:
   `10 + Nível + Físico + Resistência`
4. Com `3 sucessos`, o personagem estabiliza em `0 HP`.
5. Com `3 falhas`, o personagem morre definitivamente.
6. Com `20 natural`, o personagem estabiliza e recupera `1 HP` imediatamente.

## 2. O que cada estado faz

### Inconsciente

- Fica `Incapacitado`.
- Fica `Caído`.
- Larga os itens.
- Falha automaticamente em testes de Resistência, exceto `Testes de Morte`.
- Ataques adjacentes contra ele são `Críticos`.
- Normalmente acorda ao sofrer dano ou receber cura.

### Moribundo

- É o estado de `Inconsciente com 0 HP`.
- No início de cada turno, rola Estabilização.
- Um aliado pode tentar ajudar com `Mental + Interação vs DC Moribundo`.

### Sem Ar

- O personagem aguenta `Físico + 1` rodadas sem respirar.
- Depois disso, cai a `0 HP` e entra em `Moribundo`.
- Enquanto estiver sufocando, magias com componente verbal falham.

## 3. Ficar inconsciente sem cair a 0 HP

Nem toda inconsciência vem de dano letal. Alguns efeitos colocam o alvo `Inconsciente` sem reduzir seus HP a `0`. Nesses casos, aplicam-se os efeitos normais da condição `Inconsciente`, mas o alvo não entra automaticamente em `Moribundo` a menos que a própria fonte diga isso.

Exemplo importante:

- `Sono` (Grimório de Círculo 1): o alvo cai inconsciente até a magia acabar, sofrer dano ou alguém gastar uma ação para acordá-lo.
- Em `Falha Crítica` contra `Sono`, o alvo dorme por `1 hora` e só acorda se sofrer dano ou receber uma restauração mágica.

## 4. Maneiras imediatas de evitar a morte

### Reações e técnicas pessoais

- `Resistir ao Óbito [R]`: quando o gatilho é `0 HP`, faça `Físico + Resistência + Nível` contra `DC 15 + Nível`.
- Em `Sucesso`, fica com `1 HP`.
- Em `Crítico`, fica com `1 HP` e recupera `1 PV`.
- Em `Falha Parcial`, estabiliza em `0 HP` automaticamente, sem precisar rolar Testes de Morte.

- `Grito de Resgate [R]`: quando um aliado cai a `0 HP`, ele levanta com `1 HP`.
- Em `Crítico`, o aliado recupera o `HP base`.

### Origens, talentos e sinergias

- `Resistência à Dor`: ao cair a `0 HP`, o personagem permanece de pé e age por `1 rodada completa` antes de desmaiar.
- `Último Esforço`: se um combo reduzir um aliado a `0 HP`, esse aliado ainda pode realizar `1 Ataque Básico [A]` imediatamente antes de cair `Inconsciente`.

### Itens e suporte físico

- `Kit de Primeiros Socorros`: permite uma ação `[AA]` para estabilizar um aliado a `0 HP` com `DC 15`. O kit tem `5 usos`.
- `Runa de Vida - Último Suspiro`: se o personagem cair a `0 HP`, a runa quebra e ele estabiliza automaticamente.

### Familiar Místico

- `Protocolo de Sacrifício`: se o mestre chegar a `0 HP` ou ficar severamente incapacitado (`Inconsciente` ou `Paralisado`), o familiar pode usar uma reação autônoma gratuita.
- O familiar estabiliza o mestre moribundo ou concede `PV Temporários` iguais à própria Defesa.
- Depois disso, o familiar se desestabiliza e desaparece.

## 5. Cura e recuperação

- Receber cura tira o personagem do estado `Inconsciente`.
- `Cura Completa` cura `70 HP` e ainda remove doenças e cegueira.
- `Regeneração` cura `4d8 + 15 HP`, continua restaurando vida ao longo da duração e ainda recompõe membros perdidos.
- A `Metamagia Condicional` permite armazenar uma magia com um gatilho como `"quando o alvo chegar a 0 HP"`, fazendo o efeito disparar instantaneamente.

## 6. Exceções importantes de classe e forma

### Vanguarda: Imortalidade em Batalha

- Enquanto estiver em combate ativo, o Vanguarda de nível 17 `não cai Inconsciente` ao chegar a `0 HP`.
- Ele continua lutando normalmente.
- Só morre se sofrer `dano massivo` igual ao seu `HP total negativo`, ou se o combate terminar e ele ainda não tiver sido curado.

### Caçador: Avatar da Natureza

- Se o Caçador estiver em forma de `Besta Gigante` e chegar a `0 HP`, ele volta à forma humana.
- Ao voltar, recupera o HP que tinha antes da transformação, em vez de entrar no fluxo normal de queda.

## 7. Relação com magia e concentração

- Se um conjurador cair a `0 HP`, ele perde a `Concentração`.
- Se ficar `Atordoado`, também perde a `Concentração`.
- Isso significa que uma queda a `0 HP` não ameaça apenas a vida do personagem, mas também pode encerrar magias sustentadas importantes no mesmo instante.

## 8. Magias de retorno após a morte

### Reviver

- Alvo morto no `último minuto`.
- Volta à vida com `1 HP`.
- Não restaura partes do corpo perdidas nem funciona contra morte por velhice.

### Reviver os Mortos

- Alvo morto há no máximo `10 dias`.
- Volta com `1 PV`.
- Cura venenos não mágicos e doenças não mágicas que a criatura tinha no momento da morte.
- Não remove doenças mágicas, maldições ou efeitos parecidos; se isso não for resolvido antes, o problema volta com a criatura.
- A criatura revivida sofre `-4 em todas as jogadas e testes`, reduzindo em `1` a cada Descanso Longo.

### Ressurreição

- Alvo morto há no máximo `1 século`.
- A alma precisa estar livre e disposta a retornar.
- A criatura volta com `todos os HP`.
- A magia também fecha ferimentos mortais e restaura partes do corpo perdidas.

### Ressurreição Verdadeira

- Alvo morto há no máximo `200 anos`, exceto por velhice.
- A alma precisa estar livre e disposta.
- A criatura volta com `todos os HP`.
- Se o corpo original não existir mais, a magia pode criar um novo corpo.

## 9. Observações importantes de interpretação

- Os textos consultados citam `Ajuda: Mental + Interação vs DC Moribundo`, mas não definem numericamente essa `DC Moribundo` nos trechos-base consultados.
- Pela combinação das regras de `Moribundo` com a condição `Inconsciente`, estabilizar em `0 HP` interrompe a progressão para a morte, mas não coloca o personagem de pé por si só; ele ainda depende de cura ou de algum efeito que o levante.
- Os textos consultados não trazem uma regra geral extra de `falha automática em Teste de Morte ao sofrer dano já em 0 HP`.
- O que o núcleo deixa explícito é que o personagem `Inconsciente` sofre críticos em ataques adjacentes e o personagem `Moribundo` rola Estabilização no início do turno.
- Regras específicas de monstros, venenos, magias ou efeitos especiais podem substituir esse fluxo normal.
- O texto de `Reviver os Mortos` usa `1 PV` em vez de `1 HP`; como o restante do sistema normalmente separa `HP` de `PV`, esse trecho merece validação editorial futura.

## 10. Fontes consolidadas

- [sistema/00_Mecanicas_Fundamentais.md](sistema/00_Mecanicas_Fundamentais.md)
- [sistema/03_Codex_de_Combate_e_Condicoes.md](sistema/03_Codex_de_Combate_e_Condicoes.md)
- [sistema/04_Arsenal_e_Economia.md](sistema/04_Arsenal_e_Economia.md)
- [sistema/02a_Matriz_Fisica.md](sistema/02a_Matriz_Fisica.md)
- [sistema/Glossario_Definitivo_de_Testes.md](sistema/Glossario_Definitivo_de_Testes.md)
- [sistema/05_01_Vanguarda.md](sistema/05_01_Vanguarda.md)
- [sistema/05_04_Cacador.md](sistema/05_04_Cacador.md)
- [sistema/10_Antecedentes_e_Origens.md](sistema/10_Antecedentes_e_Origens.md)
- [sistema/12_03_Grimorio_Circulo_1.md](sistema/12_03_Grimorio_Circulo_1.md)
- [sistema/12_05_Grimorio_Circulo_3.md](sistema/12_05_Grimorio_Circulo_3.md)
- [sistema/12_07_Grimorio_Circulo_5.md](sistema/12_07_Grimorio_Circulo_5.md)
- [sistema/12_09_Grimorio_Circulo_7.md](sistema/12_09_Grimorio_Circulo_7.md)
- [sistema/12_11_Grimorio_Circulo_9.md](sistema/12_11_Grimorio_Circulo_9.md)
- [REGRAS_MAGIA.md](REGRAS_MAGIA.md)
- [sistema/25_Codex_Familiar_Mistico.md](sistema/25_Codex_Familiar_Mistico.md)
- [sistema/26_Codex_Sinergia_Forja_Tatica.md](sistema/26_Codex_Sinergia_Forja_Tatica.md)
