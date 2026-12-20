---
name: Fatia Vertical
about: Entrega ponta a ponta de 1–3 dias (INVEST + Gherkin + DoD)
title: "[slice] "
labels: ["slice"]
---

<!-- Aplique SPIDR se esta fatia passar de 3 dias. Gate 4: ../../checklists/quality-gates.md -->

## Contexto (1 frase)

<!-- Quem precisa de quê e qual resultado observável esta fatia entrega? -->

## Critérios de Aceite

<!-- Use Gherkin curto (sem passos de UI) ou checklist verificável. Para regras densas, crie docs/specs/. -->

```gherkin
# language: pt
Cenário: [Caminho feliz]
  Dado que ...
  Quando ...
  Então ...
```

- [ ] Caso de borda / erro coberto:
- [ ] _(Se aplicável)_ Spec detalhada: `docs/specs/____.md`

## Contrato e Impacto em Docs

<!-- Marque o que precisa ser atualizado no mesmo commit/PR desta fatia. -->

- [ ] `docs/02-GLOSSARY.md` (termo novo ou alterado)
- [ ] `docs/04-ARCHITECTURE.md` (nova fronteira/integração ou RNF)
- [ ] `docs/adr/` (decisão cara de reverter — regra dos 3 meses)
- [ ] `docs/data/` (STTM / contrato ODCS / KPI afetado)
- [ ] Nenhum documento estrutural impactado

## Definição de Pronto (DoD)

- [ ] Testes automatizados cobrem os exemplos acima e passam localmente.
- [ ] Sem adjetivos vagos ou perguntas bloqueantes em aberto.
- [ ] Docs marcadas acima atualizadas junto com o código.
- [ ] _(Se cliente externo)_ Aceite/homologação registrado.
