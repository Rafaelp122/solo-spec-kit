# Spec de Fatia — [Nome da Feature]

<!-- Uso Just-in-Time: crie via `just new-spec "Nome"` apenas para fluxos não triviais que não cabem numa Issue (15–30 min). -->

## Objetivo da Fatia

<!-- 1–2 frases descrevendo o resultado observável e o link para a Issue / linha do ../03-ROADMAP.md. -->

- **Issue:** `#___`
- **Resumo:**
- **Glossário afetado:** <!-- Liste termos novos ou alterados para atualizar em ../02-GLOSSARY.md -->

## Regras de Negócio (EARS)

<!-- Redija 1 regra atômica por linha nos 6 padrões EARS (ver ../../checklists/quality-gates.md). -->

- **BR-01 (Sempre):** O sistema deve ...
- **BR-02 (Quando — evento):** Quando <evento>, o sistema deve ...
- **BR-03 (Enquanto — estado):** Enquanto <estado>, o sistema deve ...
- **BR-04 (Se... então — exceção):** Se <condição indesejada>, então o sistema deve ...
- **BR-05 (Onde — opcional):** Onde <recurso opcional estiver ativo>, o sistema deve ...
- **BR-06 (Complexo — estado + evento):** Enquanto <estado>, quando <evento>, o sistema deve ...

## Exemplos Concretos (Gherkin)

<!-- Descreva comportamento de negócio, nunca cliques ou telas. -->
<!-- Equivalentes EN: Feature / Rule / Scenario / Given / When / Then. -->

```gherkin
# language: pt
Funcionalidade: [Nome da fatia]

  Regra: BR-02 — [Resumo da regra]

    Cenário: [Caminho feliz com valores reais]
      Dado que ...
      Quando ...
      Então ...

    Cenário: [Caso de borda ou exceção — BR-04]
      Dado que ...
      Quando ...
      Então ...
```

## Perguntas em Aberto

<!-- Não codifique enquanto houver pergunta bloqueante sem resposta aqui. -->

- [ ] **P-01:** <!-- Quem responde / prazo -->

## Contrato de Interface

<!-- Payload mínimo, endpoint, schema JSON ou link para OpenAPI/AsyncAPI/STTM. -->

- **Entrada:**
- **Saída esperada:**
- **Erros previstos:**
- **Link de contrato:** <!-- ex.: openapi.yaml ou ../data/data-contract-template.yaml -->

<!-- Gate 4: ../../checklists/quality-gates.md#gate-4--especificação-e-contratos -->
