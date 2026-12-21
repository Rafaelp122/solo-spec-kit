# 0001 — Rejeitar códigos de status desconhecidos na carga

- **Status:** `Accepted`
- **Data:** 2026-12-20

## Contexto e Problema

O ERP pode introduzir novos códigos numéricos em `orders.status_code` sem aviso. Precisávamos decidir se códigos não mapeados deveriam entrar como `"desconhecido"` em `fct_pedidos` ou falhar explicitamente na entrada.

## Motivadores (Decision Drivers)

- Evitar receita subestimada ou distorcida nos relatórios de fechamento mensal (KPI `Receita Líquida Mensal`).
- Garantir coerência com a regra `invalidValues` do contrato `ODCS v3.2.0` (`pendente`, `pago`, `cancelado`).

## Opções Consideradas

- **Opção A:** Mapear códigos não reconhecidos para `"desconhecido"` e manter a carga passando.
- **Opção B:** Rejeitar o registro na consolidação e exigir atualização explícita do mapeamento e do contrato.

## Decisão e Justificativa

Escolhemos **Opção B**, porque um erro silencioso com `"desconhecido"` esconde mudanças no ERP e gera divergência entre Comercial e Financeiro sem alerta.

## Consequências

- **Boas:** falhas aparecem imediatamente; o contrato ODCS e o STTM permanecem idênticos.
- **Ruins / Trade-offs:** exige monitoramento de rejeição e atualização do mapeamento antes do próximo ciclo diário quando o ERP criar novo status legítimo.

## Como Verificar (Confirmation)

Teste automatizado `test_rejeita_status_invalido` e regra `invalidValues` em `schema[].properties[].quality[]` (campo `status_pedido`) no contrato ODCS.
