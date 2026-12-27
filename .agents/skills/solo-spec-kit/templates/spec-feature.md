# Spec de Fatia — [Nome da Feature]

- **Status:** `Rascunho` <!-- Mude para `Aprovado` após revisão humana do Gate 4 (e antes de codificar se houver pergunta bloqueante). -->

<!-- Uso Just-in-Time: crie via `just new spec "Nome"` apenas para fluxos não triviais que não cabem numa Issue (15–30 min). -->

## Objetivo da Fatia

- **Issue:** `#___`
- **Resumo:** `[ABERTO]`
- **Glossário afetado:** <!-- Liste termos novos ou alterados para atualizar em `docs/02-GLOSSARY.md` -->

## Regras de Negócio (EARS)

<!-- 1 obrigação por linha. Exemplos mais comuns abaixo; todos os 6 padrões estão em ../../checklists/quality-gates.md. -->

- **BR-01 (Sempre):** O sistema deve ...
- **BR-02 (Quando — evento):** Quando <evento>, o sistema deve ...
- **BR-03 (Se... então — exceção):** Se <condição indesejada>, então o sistema deve ...

## Exemplos Concretos (Gherkin)

<!-- Descreva comportamento de negócio, nunca cliques ou telas. -->

```gherkin
# language: pt
Funcionalidade: [Nome da fatia]

  Regra: BR-02 — [Resumo da regra]

    Cenário: [Caminho feliz com valores reais]
      Dado que ...
      Quando ...
      Então ...

    Cenário: [Caso de borda ou exceção — BR-03]
      Dado que ...
      Quando ...
      Então ...
```

## Mudança / Delta *(opcional — use ao alterar feature existente)*

<!-- Inspirado no OpenSpec: descreva só o que muda sem reescrever toda a história anterior. -->

- **Comportamento anterior:**
- **Novo comportamento:**
- **Compatibilidade / migração:** <!-- ex.: retrocompatível, exige migration ou bump SemVer -->

## Perguntas em Aberto

<!-- Não codifique enquanto houver pergunta bloqueante sem resposta aqui. -->

- [ ] **P-01:** <!-- Quem responde / prazo -->

## Contrato de Interface

- **Entrada:**
- **Saída esperada:**
- **Erros previstos:**
- **Link de contrato:** <!-- ex.: openapi.yaml, asyncapi.yaml, CLI flags/exit codes ou docs/data/contracts/<slug>.odcs.yaml -->

<!-- Gate 4: ../../checklists/quality-gates.md#gate-4--especificação-e-contratos -->
