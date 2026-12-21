---
name: solo-data-contract
description: >-
  Use when designing or editing data pipelines, ETL/ELT mappings, BI/DW models,
  Bus Matrix, KPIs, STTM CSV files, or ODCS v3.2.0 YAML data contracts
  (contrato de dados, mapeamento origem-destino).
---

# `solo-data-contract` — Dados, BI, STTM e `ODCS v3.2.0`

Princípio: comece sempre pelas **decisões de negócio** e pelo **esquema de destino**, nunca por uma "lista de campos da origem".

## Verificação inicial

Confirme se `docs/data/` existe. Se tiver sido removido por `just init-proto` ou `just init-product`, **informe o usuário** antes de recriar a pasta (confirme se o projeto passou para Nível 3).

## Passo a passo

1. **Alinhe decisões e dados reais:**
   - Em entrevistas de BI ([docs/discovery/interview-script.md](../../../docs/discovery/interview-script.md)), pergunte qual decisão o indicador destrava, nunca "quais campos você quer".
   - Exija ou execute inspeção dos dados reais (*data profiling*: nulos, duplicados, códigos estranhos, fuso horário) antes de fechar regras de transformação.
2. **Matriz Bus e KPIs — [docs/data/bus-matrix.md](../../../docs/data/bus-matrix.md):**
   - Declare o **Grão exato** (*1 linha representa...*) em toda tabela fato antes de listar dimensões (`X`) e mantenha o mesmo grão no STTM e no contrato YAML.
   - Defina cada KPI uma única vez: tipo (`simples`, `derivada`, `razão`, `cumulativa`), fórmula exata, grão, filtros obrigatórios, fonte oficial e **regra de borda** (nulos, fuso, estornos).
3. **STTM — [docs/data/sttm-template.csv](../../../docs/data/sttm-template.csv):**
   - **Parta sempre do destino** (`target_table`, `target_column`), cobrindo **todas** as colunas do contrato com as 12 colunas exatas do cabeçalho.
   - Inclua `default_if_null` consistente com `nullable` e `transformation_rule`, **`example_in` e `example_out`** reais (ex.: `15990` → `159.90`) e `owner_status`.
   - Use aspas duplas em campos com vírgula (ex.: `"DECIMAL(12,2)"`).
4. **Contrato de dados — [docs/data/data-contract-template.yaml](../../../docs/data/data-contract-template.yaml):**
   - Use **`ODCS v3.2.0`** (`apiVersion: v3.2.0`, `kind: DataContract`). **Não** use a antiga `datacontract-specification.com` (descontinuada).
   - Mantenha `team` como **objeto** com `name` e `members` (lista), **não** como array.
   - **Regras de coluna** (`nullValues`, `invalidValues` com `arguments.validValues`) ficam dentro de **`schema[].properties[].quality[]`** — **nunca** use `column:` no nível de `schema[].quality[]` (regras de tabela como SQL ficam em `schema[].quality[]`).
   - Declare SLAs em `slaProperties` (`latency` / `availability`).
5. **Valide com `just check`:**
   - Executa validação CSV estrita (12 colunas e cabeçalho exato) + regras estruturais `ODCS v3.2.0` offline (e roda `datacontract lint` automaticamente se a CLI estiver no `PATH`).
   - Use `just check --strict-odcs` quando quiser exigir validação contra o JSON Schema oficial via `datacontract` CLI.

## Erros comuns

- Começar o STTM pela origem e omitir colunas obrigatórias do destino (ou usar grão diferente da Matriz Bus).
- Deixar `"DECIMAL(12,2)"` sem aspas (quebra o CSV em 13 colunas).
- Escrever `column:` em `schema[].quality[]`, `team:` como lista YAML ou `default_if_null` contradizendo `validValues`.
- Definir KPI sem declarar grão ou regra de borda (gera totais duplicados ou divergentes).
