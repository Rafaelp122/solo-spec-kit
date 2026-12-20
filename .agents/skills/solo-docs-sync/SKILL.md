---
name: solo-docs-sync
description: >-
  Use when finishing a vertical slice, PR, refactor, or commit, running Gate 6
  verification, checking living documentation sync (GLOSSARY, ARCHITECTURE, ADRs,
  specs, data contracts), or validating automated test traceability (RTM viva).
---

# `solo-docs-sync` — Verificação Final e Docs Vivas (Gate 6)

Princípio: **exemplos viram testes automatizados (RTM viva)** e **documentação afetada muda no mesmo commit** — nunca deixe para "depois".

## Passo a passo

1. **Inspecione o escopo real da mudança:** rode `git status` e `git diff` (ou `git diff --staged`) para ver tudo que foi alterado.
2. **Cheque a RTM viva (Gate 6 em [checklists/quality-gates.md](../../../checklists/quality-gates.md)):**
   - Para cada regra/cenário da Issue, `docs/specs/` ou `Example In / Out` do STTM afetado, confirme que existe **teste automatizado** correspondente.
   - **Execute os testes** e leia a saída antes de afirmar que a fatia está pronta.
3. **Verifique impacto em docs (somente nos arquivos que existirem no perfil ativo):**
   - [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md): surgiu termo novo ou mudou o sentido de algum conceito?
   - [docs/04-ARCHITECTURE.md](../../../docs/04-ARCHITECTURE.md): mudou módulo, integração externa ou RNF?
   - [docs/adr/](../../../docs/adr/README.md): houve decisão difícil de reverter (regra dos 3 meses) ou substituição de ADR (`Superseded`)?
   - [docs/data/](../../../docs/data/bus-matrix.md): mudou coluna, transformação, KPI ou SLA? Revalide CSV (RFC 4180) e YAML (`ODCS v3.2.0`).
   - [docs/03-ROADMAP.md](../../../docs/03-ROADMAP.md): atualize status da fatia e mova ideias extras para o *Icebox*.
   - [AGENTS.md](../../../AGENTS.md): comandos de teste/build ou stack mudaram?
4. **Revise a qualidade textual das docs alteradas:**
   - Sem palavras vagas (*rápido, intuitivo, adequado, escalável*), sem `e/ou` (**R19**).
   - Links internos relativos válidos.
5. **Se houver cliente externo:** registre explicitamente a pendência ou aprovação de homologação (**UAT**) conforme Gate 6.
6. **Reporte objetivamente** o que passou nos testes, quais docs foram atualizadas e se ficou alguma pendência.

## Erros comuns

- Dizer "tudo pronto" sem rodar os testes após a última edição.
- Criar planilha manual de rastreabilidade separada da suíte de testes.
- Deixar `02-GLOSSARY.md` ou `04-ARCHITECTURE.md` desatualizados após renomear conceitos ou fronteiras.
- Esquecer de validar CSV/YAML após alterar `docs/data/`.
