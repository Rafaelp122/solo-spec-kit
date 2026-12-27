# Matriz Bus e Catálogo de KPIs

<!-- Módulo opcional de dados/BI. Ative em docs/data/ com `just add-data`. -->

## Matriz Bus Simplificada (Processos × Dimensões Conformadas)

<!-- Uma linha por processo de negócio (com grão exato). Marque X apenas nas dimensões conformadas usadas. -->

| Processo de Negócio | Tabela Fato | Grão (1 linha representa...) | `dim_tempo` | `dim_cliente` | `dim_produto` | `dim_canal` |
| --- | --- | --- | :---: | :---: | :---: | :---: |
| _Ex.: Fechamento de Pedido_ | `fct_pedidos` | _1 pedido consolidado_ | X | X | | X |
| | | | | | | |
| | | | | | | |

## Catálogo de KPIs (Definição Única)

<!-- Defina cada métrica uma única vez para evitar números conflitantes entre painéis e planilhas. -->

| Campo | Definição |
| --- | --- |
| **Nome do KPI** | _Ex.: Receita Líquida Mensal_ |
| **Tipo** | `simples` / `derivada` / `razão` / `cumulativa` |
| **Fórmula exata** | _Ex.: `SUM(valor_liquido_brl)`_ |
| **Grão** | _Ex.: Mês (`atualizado_em`) × `canal`_ |
| **Filtros obrigatórios** | _Ex.: `status_pedido = 'pago'`_ |
| **Fonte oficial (modelo/tabela)** | _Ex.: `fct_pedidos` (contrato ODCS vinculado)_ |
| **Regra de borda** | _Ex.: Estorno reduz receita no mês do estorno; nulos viram `0`; fuso `America/Sao_Paulo`_ |

<!-- Duplique a ficha acima para cada KPI crítico (referência de camada semântica no ../../PLAYBOOK.md). -->

## Regras de Validação

- Toda linha nova da matriz exige **inspeção dos dados reais** (*data profiling*) da origem antes de escrever o STTM.
- Mapeamento campo a campo (partindo do destino): [`_templates/sttm-template.csv`](./_templates/sttm-template.csv).
- Contrato versionado de saída e qualidade: [`_templates/data-contract-template.yaml`](./_templates/data-contract-template.yaml).
- Rode `just check` para validar o CSV e a estrutura do contrato ODCS v3.2.0.
