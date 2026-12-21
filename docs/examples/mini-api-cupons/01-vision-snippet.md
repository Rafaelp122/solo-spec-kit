# Exemplo — Visão (Trecho Web / Backend)

## Problema e Contexto

- **Dor atual:** descontos promocionais são aplicados manualmente em cada endpoint de checkout, gerando cobranças erradas quando um cupom expira ou não atinge o valor mínimo.
- **Impacto se nada for feito:** reembolsos manuais semanais e perda de margem em campanhas promocionais.
- **Evidência / origem da ideia:** 14 pedidos nos últimos 30 dias aceitaram cupons expirados ou abaixo do valor mínimo.

## Critérios de Sucesso Mensuráveis

| Métrica | Situação Atual (Baseline) | Meta da v1 | Prazo / Como Medir |
| --- | --- | --- | --- |
| Pedidos com desconto inválido aprovados | 14 / mês | 0 | 30 dias após deploy |
| Tempo médio de validação (`POST /cupons/aplicar`) | sem endpoint dedicado | p95 ≤ 150 ms (100 req/min) | Log da API na primeira semana |

## Non-Goals (Fora da v1)

- [ ] Empilhamento de múltiplos cupons no mesmo pedido (apenas 1 cupom por checkout na v1).
- [ ] Painel administrativo de criação de campanhas (cupons cadastrados via seed/script na v1).
- [ ] Cupons personalizados por histórico de compra individual.
