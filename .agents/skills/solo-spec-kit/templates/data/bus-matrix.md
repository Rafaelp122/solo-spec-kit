# Matriz Bus e Catálogo de KPIs

<!-- Módulo de dados/BI criado via `just new data`. Use `just new contract "<nome>"` para criar cada par STTM + contrato ODCS v3.2.0. -->

## Matriz Bus Simplificada (Processos × Dimensões Conformadas)

<!-- Uma linha por processo de negócio (com grão exato). Marque X apenas nas dimensões conformadas usadas. -->

| Processo de Negócio | Tabela Fato | Grão (1 linha representa...) | `dim_tempo` | `dim_entidade_1` | `dim_entidade_2` |
| --- | --- | --- | :---: | :---: | :---: |
| `[ABERTO]` | | | | | |
| | | | | | |

## Catálogo de KPIs (Definição Única)

<!-- Defina cada métrica uma única vez para evitar números conflitantes entre painéis e planilhas. -->

| Campo | Definição |
| --- | --- |
| **Nome do KPI** | `[ABERTO]` |
| **Tipo** | `simples` / `derivada` / `razão` / `cumulativa` |
| **Fórmula exata** | `[ABERTO]` |
| **Grão** | `[ABERTO]` |
| **Filtros obrigatórios** | `[ABERTO]` |
| **Fonte oficial (modelo/tabela)** | `[ABERTO]` (contrato ODCS em `docs/data/contracts/`) |
| **Regra de borda** | `[ABERTO]` (nulos, fuso, estornos) |

<!-- Duplique a ficha acima para cada KPI crítico. -->

## Regras de Validação

- Toda linha nova da matriz exige **inspeção dos dados reais** (*data profiling*) da origem antes de escrever o STTM.
- Crie cada par de mapeamento + contrato com `just new contract "<nome>"` (gera `docs/data/sttm-<slug>.csv` e `docs/data/contracts/<slug>.odcs.yaml`).
- Rode `just check` para validar os CSVs STTM (12 colunas RFC 4180) e a estrutura `ODCS v3.2.0`.
