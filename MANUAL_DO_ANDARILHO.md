---

# 📜 ARTEFATO FINAL: MANUAL_DO_ANDARILHO.md

**Descrição:** O guia definitivo para a criação, evolução e manutenção de personagens no sistema Pandorha. Este documento integra as regras de atributos, combate tático, sinergia e a inevitabilidade da morte.

## 1. A Anatomia do Andarilho (Regra 6/6)
Cada personagem começa com um orçamento estrito de **6 pontos de Eixos** e **6 pontos de Aplicações**.
- **Eixos:** Físico, Mental, Social (Mínimo 1, Máximo 3 no Nv 1).
- **Aplicações:** Conflito, Interação, Resistência (Mínimo 1, Máximo 3 no Nv 1).
- **Derivados Iniciais:**
    - **HP Máximo:** `10 + Físico + Resistência + (Bônus de Classe)`.
    - **CA (Defesa):** `10 + Nível + Físico + Conflito + (Armadura)`.
    - **Energia Etérica (EE):** `Mental + 1`.

## 2. Herança e Ofício
- **Ancestralidade:** Escolha 1 Capacidade Primordial e 3 Traços de um pool de 10. Armas naturais escalam com o Tier.
- **Antecedente:** Concede 1 Habilidade de Origem e 1 Talento de uma lista temática.
- **Equipamento:** Kit Inicial Híbrido + Ouro por Origem.

## 3. O Ciclo de Sinergia (Gestor de Forja)
O motor Python (`SKILL_PANDORHA_DICE`) valida o fluxo:
1. **Abertura:** Inicia o elo (Gasta Coesão).
2. **Reforço:** Adiciona efeitos/modificadores.
3. **Detonação:** Rola o ataque final com bônus acumulados.
- **Selo de Adamante:** No Tier 4, a sinergia torna-se permanente na ficha do monstro.

## 4. Leis da Sobrevivência
- **Inventário:** Slots = `(Físico + Resistência) + 6`. Ultrapassar gera `Lento` ou `Imobilizado`.
- **Morte:** Teste de Estabilização (`d20 + Físico + Resistência + Nível`). 3 falhas = **Soft-Delete** para o Panteão dos Mortos.
- **Sucessor:** O novo herói herda o nível médio e as Dívidas de Sangue da Companhia.

---

## 💻 Prova de Conceito: Script `SOUL_TACTICAL_COMBAT` (Python)

Este script automatiza o cálculo da ficha para o motor de jogo, garantindo que a matemática do Tier I seja respeitada.

```python
class Andarilho:
    def __init__(self, nome, nivel, eixos, aplicacoes, classe_bonus_hp=0):
        self.nome = nome
        self.nivel = nivel
        self.fisico = eixos['fisico']
        self.mental = eixos['mental']
        self.social = eixos['social']
        self.conflito = aplicacoes['conflito']
        self.resistencia = aplicacoes['resistencia']
        self.classe_bonus_hp = classe_bonus_hp

    @property
    def hp_max(self):
        # Regra: 10 + Fisico + Resistencia + Bonus de Classe
        return 10 + self.fisico + self.resistencia + self.classe_bonus_hp

    @property
    def ca_base(self):
        # Regra: 10 + Nivel + Fisico + Conflito
        return 10 + self.nivel + self.fisico + self.conflito

    @property
    def slots_carga(self):
        # Regra: (Fisico + Resistencia) + 6
        return (self.fisico + self.resistencia) + 6

    def calcular_resumo(self):
        return {
            "Nome": self.nome,
            "Nível": self.nivel,
            "HP Máximo": self.hp_max,
            "Defesa (CA)": self.ca_base,
            "Capacidade de Carga": f"{self.slots_carga} Slots",
            "Energia Etérica (EE)": self.mental + 1
        }

# Exemplo de Criação Nível 1
meu_heroi = Andarilho("Kaelen", 1,
                      {"fisico": 3, "mental": 2, "social": 1},
                      {"conflito": 2, "interacao": 2, "resistencia": 2},
                      classe_bonus_hp=5) # Ex: Vanguarda

print(meu_heroi.calcular_resumo())
```

---
