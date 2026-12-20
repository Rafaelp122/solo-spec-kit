---
name: solo-issue
description: >-
  Use when creating, refining, splitting, or reviewing GitHub Issues, vertical
  slices (fatias verticais), technical spikes, SPIDR splitting, INVEST checks,
  or running gh issue create in this repository.
---

# `solo-issue` — Fatias Verticais e Spikes

Princípio: cada Issue entregável é uma **fatia vertical** de 1–3 dias que gera comportamento observável ponta a ponta — ou um **Spike** com *timebox* rígido para dissipar uma incerteza.

## Escolha do template

| Situação | Template | Prefixo / Label |
| --- | --- | --- |
| Entrega de valor observável (1–3 dias) | [.github/ISSUE_TEMPLATE/vertical-slice.md](../../../.github/ISSUE_TEMPLATE/vertical-slice.md) | `[slice] ` / `slice` |
| Dúvida técnica ou de negócio que trava decisão | [.github/ISSUE_TEMPLATE/spike.md](../../../.github/ISSUE_TEMPLATE/spike.md) | `[spike] ` / `spike` |

## Passo a passo

1. **Verifique escopo e termos:** confira `Non-Goals` em [docs/01-VISION.md](../../../docs/01-VISION.md) e, se existir, o vocabulário em [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md). Se violar um *Non-Goal*, pare e pergunte.
2. **Aplique SPIDR se passar de 3 dias:** divida usando **S**pike, **P**aths, **I**nterfaces, **D**ata ou **R**ules até cada fatia caber em 1–3 dias.
3. **Valide INVEST** (para fatia vertical) em [checklists/quality-gates.md](../../../checklists/quality-gates.md) — especialmente **V**aluable (comportamento observável) e **T**estable (critério objetivo).
4. **Preencha o template correspondente:**
   - **Fatia Vertical:** contexto em 1 frase, critérios de aceite em Gherkin PT-BR sem cliques de UI (*heurística "1922"*), checkboxes de impacto em docs (`02-GLOSSARY.md`, `04-ARCHITECTURE.md`, `adr/`, `data/`) e DoD. Se a regra não couber numa Issue, crie spec com `just new-spec "Nome"` (skill `solo-spec`).
   - **Spike:** 1 pergunta objetiva, limite rígido de horas, hipótese, critério de parada e artefato de saída (ADR, atualização de roadmap/visão ou descarte documentado).
5. **Publicação no GitHub (opcional):** se o usuário pedir para abrir a Issue com `gh`, **exiba o título, labels e corpo completo** e confirme se houver alguma dúvida em aberto antes de executar `gh issue create --title "[slice] ..." --label slice --body-file <arquivo>`.

## Erros comuns

- Criar Issue horizontal por camada técnica (*"criar tabelas do banco"*, *"fazer endpoint"* sem fluxo observável).
- Abrir Spike sem *timebox* ou sem artefato de saída definido.
- Escrever critérios vagos (*"funcionar bem"*, *"tela intuitiva"*) ou passos de clique em botões.
- Criar Issue para feature listada em `Non-Goals` sem aprovação do usuário.
