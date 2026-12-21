# Exemplo Completo — Consolidação de Pedidos (`mini-pedidos`)

Este diretório mostra, em um único mini-domínio coerente, como as peças do `solo-spec-kit` se conectam do problema até o teste automatizado — usando os mesmos valores do exemplo em [`docs/data/`](../../data/bus-matrix.md).

> **Observação:** ao rodar `just init-proto`, `just init-product` ou `just init-data`, esta pasta é removida automaticamente para não poluir seu projeto real (use `--keep-examples` se quiser mantê-la).

## Percurso do Exemplo

1. **Enquadramento (Visão):** [`01-vision-snippet.md`](./01-vision-snippet.md) — dor, 2 métricas com situação atual/meta e 3 Non-Goals.
2. **Linguagem única (Glossário):** [`02-glossary-snippet.md`](./02-glossary-snippet.md) — 4 termos e 1 colisão semântica real (`Pedido`).
3. **Especificação + Teste:** [`spec-consolidacao.md`](./spec-consolidacao.md) — regras EARS, cenários Gherkin PT-BR (`15990` → `159.90`, `status_code=2` → `pago`, código inválido rejeitado) e o teste `pytest` equivalente.
4. **Decisão cara (ADR):** [`0001-rejeitar-status-desconhecido.md`](./0001-rejeitar-status-desconhecido.md) — por que rejeitar status desconhecido em vez de gravar `"desconhecido"`.
5. **Contrato de dados (já no repo):**
   - Matriz Bus e KPI: [`docs/data/bus-matrix.md`](../../data/bus-matrix.md) (`fct_pedidos` = 1 pedido consolidado)
   - STTM (4 colunas completas): [`docs/data/sttm-template.csv`](../../data/sttm-template.csv)
   - Contrato ODCS v3.2.0: [`docs/data/data-contract-template.yaml`](../../data/data-contract-template.yaml)
