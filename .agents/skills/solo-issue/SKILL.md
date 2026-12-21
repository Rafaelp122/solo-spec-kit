---
name: solo-issue
description: >-
  Use when creating, refining, splitting, or reviewing GitHub Issues, vertical
  slices (fatias verticais), technical spikes, SPIDR splitting, INVEST checks,
  or running gh issue create in this repository.
---

# `solo-issue` — Fatias Verticais e Spikes

Princípio: cada Issue entregável é uma **fatia vertical** de 1–3 dias que gera comportamento observável ponta a ponta — ou um **Spike** com limite rígido de tempo para dissipar uma incerteza. O **status de execução vive nas GitHub Issues** (nunca duplique status em `docs/03-ROADMAP.md`).

## Escolha do formulário

| Situação | Issue Form | Prefixo / Label |
| --- | --- | --- |
| Entrega de valor observável (1–3 dias) | [.github/ISSUE_TEMPLATE/vertical-slice.yml](../../../.github/ISSUE_TEMPLATE/vertical-slice.yml) | `[slice] ` / `slice` |
| Dúvida técnica ou de negócio que trava decisão | [.github/ISSUE_TEMPLATE/spike.yml](../../../.github/ISSUE_TEMPLATE/spike.yml) | `[spike] ` / `spike` |

*(Se as labels `slice` e `spike` ainda não existirem no GitHub, crie uma vez com `gh label create slice` e `gh label create spike`.)*

## Passo a passo

1. **Verifique escopo e termos:** confira `Non-Goals` em [docs/01-VISION.md](../../../docs/01-VISION.md) e, se existir, o vocabulário em [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md). Se violar um *Non-Goal*, pare e pergunte.
2. **Aplique SPIDR se passar de 3 dias:** divida usando **S**pike, **P**aths, **I**nterfaces, **D**ata ou **R**ules até cada fatia caber em 1–3 dias.
3. **Valide INVEST** (para fatia vertical) em [checklists/quality-gates.md](../../../checklists/quality-gates.md) — especialmente **V**aluable (comportamento observável) e **T**estable (critério objetivo).
4. **Preencha os campos do formulário correspondente:**
   - **Fatia Vertical:** contexto em 1 frase, critérios de aceite em Gherkin PT-BR descrevendo comportamento de negócio (sem cliques ou telas), checkboxes de impacto em docs (somente os existentes no perfil ativo) e DoD com `just check`. Se a regra não couber numa Issue, crie spec com `just new-spec "Nome"` ou tabela DMN com `just new-dmn "Politica"` (skill `solo-spec`).
   - **Spike:** 1 pergunta objetiva, timebox rígido (`2 h` a `8 h`), hipótese, critério de parada e artefato de saída (ADR, atualização de roadmap/visão ou descarte documentado).
5. **Publicação no GitHub (opcional):** se o usuário pedir para abrir a Issue com `gh`, **exiba título, labels e corpo completo** e confirme se houver dúvida aberta antes de executar `gh issue create --title "[slice] ..." --label slice --body-file <arquivo>`.

## Erros comuns

- Criar Issue horizontal por camada técnica (*"criar tabelas do banco"*, *"fazer endpoint"* sem fluxo observável).
- Abrir Spike sem limite de horas ou sem artefato de saída definido.
- Escrever critérios vagos (*"funcionar bem"*, *"tela intuitiva"*) ou passos de clique em botões.
- Duplicar status da Issue em tabela do `docs/03-ROADMAP.md`.
