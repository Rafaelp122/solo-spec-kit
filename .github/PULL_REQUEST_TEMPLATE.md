## Resumo e Issue

- **Issue relacionada:** Closes `#___`
- **Mudança principal:** <!-- 1–2 frases (para mudança em feature existente, descreva o delta: antes → depois) -->

## Checklist de Fechamento (Gate 6)

- [ ] Testes automatizados cobrem os exemplos / regressão e passaram localmente.
- [ ] `just check` passou sem erros (e `just kit-test`, se houver alteração em `scripts/solo_kit.py`).
- [ ] Documentação impactada atualizada no mesmo PR:
  - [ ] `docs/02-GLOSSARY.md` (se surgiu ou mudou termo)
  - [ ] `docs/04-ARCHITECTURE.md` (se mudou fronteira, RNF, variáveis de ambiente ou Runbook mínimo)
  - [ ] `docs/adr/` (se houve decisão cara de reverter — regra dos 3 meses)
  - [ ] `docs/data/` (somente se o módulo de Dados/BI estiver ativo e afetado)
  - [ ] `docs/03-ROADMAP.md` (somente se mudou escopo, ordem ou Icebox — status fica na Issue)
- [ ] _(Se cliente externo)_ Homologação (UAT) registrada com os mesmos exemplos da Etapa 4.
