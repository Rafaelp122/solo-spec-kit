# Matriz Bus e Catálogo de KPIs

<!-- Módulo opcional de dados/BI (Kimball Bus Matrix + estilo MetricFlow). Apague docs/data/ se não usar. -->

## Matriz Bus Simplificada (Processos × Dimensões Conformadas)

<!-- Uma linha por processo de negócio (com grão exato). Marque X apenas nas dimensões conformadas usadas. -->

| Processo de Negócio | Tabela Fato | Grão (1 linha representa...) | `dim_tempo` | `dim_cliente` | `dim_produto` | `dim_canal` |
| --- | --- | --- | :---: | :---: | :---: | :---: |
| _Ex.: Fechamento de Pedido_ | `fct_pedidos` | _1 item vendido por pedido_ | X | X | X | X |
| | | | | | | |
| | | | | | | |

## Catálogo de KPIs (Definição Única — estilo MetricFlow)

<!-- Defina cada métrica uma única vez para evitar números conflitantes entre painéis e planilhas. -->

| Campo | Definição |
| --- | --- |
| **Nome do KPI** | _Ex.: Receita Líquida Mensal_ |
| **Tipo** | `simples` / `derivada` / `razão` / `cumulativa` |
| **Fórmula exata** | _Ex.: `SUM(valor_bruto - desconto - imposto)`_ |
| **Grão** | _Ex.: Mês (`data_competencia`) × `canal`_ |
| **Filtros obrigatórios** | _Ex.: `status = 'pago'` e `is_teste = false`_ |
| **Fonte oficial (modelo/tabela)** | _Ex.: `fct_pedidos` (contrato ODCS vinculado)_ |
| **Regra de borda** | _Ex.: Estorno reduz receita no mês do estorno; nulos viram `0`; fuso `America/Sao_Paulo`_ |

<!-- Duplique a ficha acima para cada KPI crítico (ou versione o cálculo em YAML com dbt MetricFlow). -->

## Regras de Validação

- Toda linha nova da matriz exige **data profiling** real da origem antes de escrever o STTM.
- Mapeamento campo a campo: [`sttm-template.csv`](./sttm-template.csv).
- Contrato versionado de saída/qualidade: [`data-contract-template.yaml`](./data-contract-template.yaml).
