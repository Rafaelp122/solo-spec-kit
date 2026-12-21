# Exemplo — Visão (Trecho)

## Problema e Contexto

- **Dor atual:** o fechamento mensal de vendas cruza manualmente exportações do ERP em planilhas, gerando divergência de receita líquida entre Comercial e Financeiro.
- **Impacto se nada for feito:** 6 horas por mês gastas reconciliando números e decisões tomadas sobre receita duplicada ou com status inválidos.
- **Evidência / origem da ideia:** 3 fechamentos seguidos com diferença acima de R$ 2.000 entre o painel do Comercial e o extrato financeiro.

## Critérios de Sucesso Mensuráveis

| Métrica | Situação Atual (Baseline) | Meta da v1 | Prazo / Como Medir |
| --- | --- | --- | --- |
| Tempo para fechar receita líquida mensal | 6 h manuais | ≤ 15 min | 30 dias após entrar em produção |
| Divergência de total entre Comercial e Financeiro | Até R$ 2.000/mês | R$ 0 (fonte única `fct_pedidos`) | Primeiro fechamento mensal completo |

## Non-Goals (Fora da v1)

- [ ] Recomposição por item vendido (`fct_pedido_itens` fica para a v2 — v1 é consolidada por pedido).
- [ ] Ingestão em tempo real via filas (carga diária em lote atende à latência de 24 h).
- [ ] Painel executivo com previsão de vendas por inteligência artificial.
