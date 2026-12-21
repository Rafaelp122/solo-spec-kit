# Fatias Verticais, Spikes e Bugs (`issue`)

Princípio: cada Issue entregável é uma **fatia vertical** de 1–3 dias que gera comportamento observável ponta a ponta, um **Spike** com limite rígido de tempo ou um **Bug** com reprodução mínima. O **status vive nas GitHub Issues** (nunca duplique status em `docs/03-ROADMAP.md`).

## Escolha do formulário

| Situação | Issue Form | Prefixo / Label |
| --- | --- | --- |
| Entrega de valor observável (1–3 dias) | [.github/ISSUE_TEMPLATE/vertical-slice.yml](../../../../.github/ISSUE_TEMPLATE/vertical-slice.yml) | `[slice] ` / `slice` |
| Dúvida técnica ou de negócio que trava decisão | [.github/ISSUE_TEMPLATE/spike.yml](../../../../.github/ISSUE_TEMPLATE/spike.yml) | `[spike] ` / `spike` |
| Comportamento quebrado em algo já entregue | [.github/ISSUE_TEMPLATE/bug.yml](../../../../.github/ISSUE_TEMPLATE/bug.yml) | `[bug] ` / `bug` |

## Passo a passo

1. **Verifique escopo e termos:** confira `Non-Goals` em [docs/01-VISION.md](../../../../docs/01-VISION.md) e o vocabulário em [docs/02-GLOSSARY.md](../../../../docs/02-GLOSSARY.md). Se violar um *Non-Goal*, pare e pergunte.
2. **Para `slice`:**
   - Se passar de 3 dias, aplique **SPIDR** (*Spike, Paths, Interfaces, Data, Rules*) e valide **INVEST** em [checklists/quality-gates.md](../../../../checklists/quality-gates.md).
   - Preencha contexto (1 frase), cenários Gherkin PT-BR (incluindo 1 erro/borda, sem passos de tela) e checkboxes de impacto em docs. O fechamento Gate 6 fica no PR.
   - Se a regra não couber na Issue (ou alterar feature existente com *delta*), crie spec com `just new-spec "Nome"` (siga [spec.md](./spec.md)).
3. **Para `spike`:** 1 pergunta objetiva, timebox rígido (`2 h` a `8 h`), hipótese, critério de parada e artefato de saída.
4. **Para `bug`:** comportamento atual vs. esperado, passos mínimos de reprodução, impacto e teste de regressão reproduzindo a falha antes da correção.
5. **Publicação via `gh` (opcional):** exiba título, labels e corpo completo e confirme antes de executar `gh issue create`.

## Erros comuns

- Criar Issue horizontal por camada técnica (*"criar tabela"*, *"fazer endpoint"* sem fluxo observável).
- Abrir Spike sem limite de horas ou sem artefato de saída definido.
- Corrigir bug sem teste de regressão.
- Duplicar status da Issue em `docs/03-ROADMAP.md`.
