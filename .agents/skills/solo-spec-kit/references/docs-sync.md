# Verificação Final e Docs Vivas — Gate 6 (`docs-sync`)

Princípio: **exemplos viram testes automatizados** e **documentação afetada muda no mesmo commit/PR** — nunca depois.

## Passo a passo

1. **Inspecione o escopo real da mudança:** rode `git status` e `git diff` (ou `git diff --staged`).
2. **Cheque e execute os testes (Gate 6):**
   - Confirme que cada cenário da Issue/spec (ou regressão do bug, ou `example_in`/`example_out` se `docs/data/` ativo) tem teste automatizado correspondente.
   - Execute a suíte do projeto (e `just test` se mexer em `scripts/`).
3. **Sincronize apenas as docs afetadas** (seguindo o checklist de [PULL_REQUEST_TEMPLATE.md](../../../../.github/PULL_REQUEST_TEMPLATE.md) — status fica nas Issues, não em `03-ROADMAP.md`).
4. **Rode `just check`** (links, âncoras, `e/ou`, índice ADR, skills e STTM/ODCS se ativos).
5. **Se houver cliente externo:** registre aprovação ou pendência de homologação (**UAT**) usando os mesmos exemplos da Etapa 4.
6. **Reporte objetivamente** os comandos executados, o resultado real, quais docs mudaram e eventuais pendências.

## Erros comuns

- Afirmar "tudo pronto" sem rodar testes e `just check` após a última edição.
- Criar planilha manual de rastreabilidade separada da suíte de testes.
- Esquecer de atualizar `02-GLOSSARY.md`, `04-ARCHITECTURE.md` (Runbook/env vars) ou `docs/adr/README.md` no mesmo commit.
