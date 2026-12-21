# 0001 — Rejeitar cupom expirado com HTTP 422 no checkout

- **Status:** `Accepted`
- **Data:** 2026-12-21

## Contexto e Problema

Quando um cliente finaliza o checkout com um cupom expirado ou abaixo do valor mínimo, a API precisa decidir entre ignorar o cupom silenciosamente (cobrando preço cheio) ou rejeitar a operação com erro explícito.

## Motivadores (Decision Drivers)

- Evitar cobrança inesperada sem desconto e abertura de chamados de reembolso.
- Garantir resposta determinística consumível pelo frontend (`code: cupom_expirado` / `subtotal_abaixo_minimo`).

## Opções Consideradas

- **Opção A:** Ignorar o cupom inválido e devolver o subtotal cheio (`HTTP 200` com `desconto_centavos = 0`).
- **Opção B:** Rejeitar com `HTTP 422` e campo `error` padronizado para o cliente exibir o motivo claro.

## Decisão e Justificativa

Escolhemos **Opção B**, porque cobrar preço cheio sem consentimento explícito gera frustração e chargeback; `HTTP 422` força o frontend a avisar antes do pagamento.

## Consequências

- **Boas:** contrato transparente; erros visíveis nos logs desde o primeiro dia.
- **Ruins / Trade-offs:** exige que o frontend trate `422` e permita remover o cupom para seguir no checkout.

## Como Verificar (Confirmation)

Teste `test_cupom_expirado` em `spec-aplicar-cupom.md` e resposta `422` declarada em `openapi-snippet.yaml`.
