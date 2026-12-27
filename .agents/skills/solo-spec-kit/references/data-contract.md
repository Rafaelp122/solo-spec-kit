# Dados, BI, STTM e `ODCS v3.2.0` (`data-contract`)

Princípio: comece sempre pelas **decisões de negócio** e pelo **esquema de destino**, nunca por uma "lista de campos da origem".

## Verificação inicial

Confirme se `docs/data/bus-matrix.md` existe. Se ainda não tiver sido criado, rode `just new data` após confirmar com o usuário que o projeto precisa do módulo de dados/BI.

## Passo a passo

1. **Alinhe decisões e dados reais:**
   - Em entrevistas de BI (`docs/discovery/interview-script.md`, criado via `just new discovery`), pergunte qual decisão o indicador destrava, nunca "quais campos você quer".
   - Exija ou execute inspeção dos dados reais (*data profiling*: nulos, duplicados, códigos estranhos, fuso horário) antes de fechar regras de transformação.
2. **Matriz Bus e KPIs — `docs/data/bus-matrix.md`:**
   - Declare o **Grão exato** (*1 linha representa...*) em toda tabela fato antes de listar dimensões (`X`) e mantenha o mesmo grão no STTM e no contrato YAML.
   - Defina cada KPI uma única vez: tipo (`simples`, `derivada`, `razão`, `cumulativa`), fórmula exata, grão, filtros obrigatórios, fonte oficial e **regra de borda** (nulos, fuso, estornos).
3. **Crie cada par STTM + contrato sob demanda:**
   - Rode `just new contract "<nome_da_tabela>"`. O comando cria `docs/data/sttm-<slug>.csv` (apenas o cabeçalho de 12 colunas RFC 4180) e `docs/data/contracts/<slug>.odcs.yaml` (esqueleto neutro `ODCS v3.2.0`).
4. **STTM — `docs/data/sttm-<slug>.csv`:**
   - **Parta sempre do destino** (`target_table`, `target_column`), cobrindo **todas** as colunas do contrato com as 12 colunas exatas do cabeçalho.
   - Inclua `default_if_null` consistente com `nullable` e `transformation_rule`, **`example_in` e `example_out`** reais e `owner_status`.
   - Use aspas duplas em campos com vírgula (ex.: `"DECIMAL(12,2)"`).
5. **Contrato de dados — `docs/data/contracts/<slug>.odcs.yaml`:**
   - Use **`ODCS v3.2.0`** (`apiVersion: v3.2.0`, `kind: DataContract`). **Não** use a antiga `datacontract-specification.com` (descontinuada).
   - Mantenha `team` como **objeto** com `name` e `members` (lista), **não** como array.
   - **Regras de coluna** (`nullValues`, `invalidValues` com `arguments.validValues`) ficam dentro de **`schema[].properties[].quality[]`** — **nunca** use `column:` no nível de `schema[].quality[]` (regras de tabela como SQL ficam em `schema[].quality[]`).
   - Declare SLAs em `slaProperties` (`latency` / `availability`).
6. **Valide com `just check`:**
   - Executa validação CSV estrita (12 colunas RFC 4180), checagens estruturais básicas de `ODCS v3.2.0` offline e delega para `datacontract lint` automaticamente se a CLI estiver no `PATH`.
   - Use `just check --strict-odcs` quando quiser exigir validação oficial contra o JSON Schema via `datacontract` CLI.

## Erros comuns

- Começar o STTM pela origem e omitir colunas obrigatórias do destino (ou usar grão diferente da Matriz Bus).
- Deixar `"DECIMAL(12,2)"` sem aspas (quebra o CSV em 13 colunas).
- Escrever `column:` em `schema[].quality[]`, `team:` como lista YAML ou `default_if_null` contradizendo `validValues`.
- Definir KPI sem declarar grão ou regra de borda (gera totais duplicados ou divergentes).
- Preencher contrato final antes do *data profiling* real da origem.
