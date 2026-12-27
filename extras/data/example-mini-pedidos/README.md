# Exemplo Completo (Dados / BI) — Consolidação de Pedidos (`mini-pedidos`)

Este diretório mostra, em um único mini-domínio de ETL/BI coerente, como o módulo opcional `extras/data/` se conecta do problema até o teste automatizado — usando os mesmos valores de [`../bus-matrix.md`](../bus-matrix.md).

> **Observação:** para projetos Web/Backend, veja o exemplo principal em [`docs/examples/mini-api-cupons/`](../../../docs/examples/mini-api-cupons/README.md). Quando ativar o módulo de dados com `just add-data`, esta pasta de exemplo não é copiada para `docs/data/`.

## Percurso do Exemplo

1. **Enquadramento (Visão):** [`01-vision-snippet.md`](./01-vision-snippet.md) — dor, 2 métricas com situação atual/meta e 3 Non-Goals.
2. **Linguagem única (Glossário):** [`02-glossary-snippet.md`](./02-glossary-snippet.md) — 4 termos e 1 colisão semântica real (`Pedido`).
3. **Especificação + Teste:** [`spec-consolidacao.md`](./spec-consolidacao.md) — regras EARS, cenários Gherkin PT-BR (`15990` → `159.90`, `status_code=2` → `pago`, código inválido/negativo/vazio rejeitado) e testes `pytest` equivalentes.
4. **Decisão cara (ADR):** [`0001-rejeitar-status-desconhecido.md`](./0001-rejeitar-status-desconhecido.md) — por que rejeitar status desconhecido em vez de gravar `"desconhecido"`.
5. **Contrato de dados (em `extras/data/`):**
   - Matriz Bus e KPI: [`../bus-matrix.md`](../bus-matrix.md) (`fct_pedidos` = 1 pedido consolidado)
   - STTM (4 colunas completas): [`../_templates/sttm-template.csv`](../_templates/sttm-template.csv)
   - Contrato ODCS v3.2.0: [`../_templates/data-contract-template.yaml`](../_templates/data-contract-template.yaml)
