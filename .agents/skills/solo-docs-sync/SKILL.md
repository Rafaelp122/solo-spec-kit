---
name: solo-docs-sync
description: >-
  Use when finishing a vertical slice, PR, refactor, or commit, running Gate 6
  verification, checking living documentation sync (GLOSSARY, ARCHITECTURE,
  Runbook, ADRs, specs, data contracts), or running just check.
---

# `solo-docs-sync` — Verificação Final e Docs Vivas (Gate 6)

Princípio: **exemplos viram testes automatizados** e **documentação afetada muda no mesmo commit/PR** — nunca deixe para "depois".

## Passo a passo

1. **Inspecione o escopo real da mudança:** rode `git status` e `git diff` (ou `git diff --staged`) para ver tudo que foi alterado.
2. **Cheque os testes (Gate 6 em [checklists/quality-gates.md](../../../checklists/quality-gates.md)):**
   - Para cada regra/cenário da Issue, `docs/specs/` ou `example_in` / `example_out` do STTM afetado, confirme que existe **teste automatizado** correspondente.
   - **Execute os testes** e leia a saída antes de afirmar que a fatia está pronta.
3. **Verifique impacto em docs (somente nos arquivos que existirem no perfil ativo):**
   - [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md): surgiu termo novo ou mudou o sentido de algum conceito?
   - [docs/04-ARCHITECTURE.md](../../../docs/04-ARCHITECTURE.md): mudou módulo, integração externa, RNF ou **Operação e Runbook Mínimo** (deploy, env vars, backup/restore, alertas)?
   - [docs/adr/](../../../docs/adr/README.md): houve decisão difícil de reverter (regra dos 3 meses) ou substituição de ADR (`Superseded by NNNN`)?
   - [docs/data/](../../../docs/data/bus-matrix.md): mudou coluna, transformação, KPI, grão ou SLA?
   - [docs/03-ROADMAP.md](../../../docs/03-ROADMAP.md): atualize **apenas** escopo, ordem, Icebox ou link de Issue/spec (status fica nas GitHub Issues).
   - [AGENTS.md](../../../AGENTS.md): comandos de teste/build ou stack mudaram?
4. **Rode `just check`** (ou `python3 scripts/solo_kit.py check`):
   - Valida links internos, âncoras, ausência de `e/ou` em prosa, CSV STTM, contratos `ODCS v3.2.0`, índice de ADRs e skills.
   - Revise também se entraram adjetivos vagos (*rápido, intuitivo, adequado, escalável*).
5. **Se houver cliente externo:** registre explicitamente a pendência ou aprovação de homologação (**UAT**) conforme Gate 6 e [PR Template](../../../.github/PULL_REQUEST_TEMPLATE.md).
6. **Reporte objetivamente** o que passou nos testes e no `just check`, quais docs foram atualizadas e se ficou alguma pendência.

## Erros comuns

- Dizer "tudo pronto" sem rodar os testes e `just check` após a última edição.
- Criar planilha manual de rastreabilidade separada da suíte de testes.
- Esquecer de atualizar `02-GLOSSARY.md`, `04-ARCHITECTURE.md` (incluindo Runbook) ou `docs/adr/README.md` no mesmo commit.
- Tentar atualizar coluna de status em `docs/03-ROADMAP.md` em vez da GitHub Issue.
