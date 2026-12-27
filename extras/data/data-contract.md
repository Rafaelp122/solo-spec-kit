# Dados, BI, STTM e `ODCS v3.2.0` (`data-contract`)

Princípio: comece sempre pelas **decisões de negócio** e pelo **esquema de destino**, nunca por uma "lista de campos da origem".

## Verificação inicial

Confirme se `docs/data/` existe. Se ainda não tiver sido ativado, rode `just add-data` (ou `python3 scripts/solo_kit.py add-data`) após confirmar com o usuário que o projeto precisa do módulo de dados/BI.

## Passo a passo

1. **Alinhe decisões e dados reais:**
   - Em entrevistas de BI (`docs/discovery/interview-script.md`, ativável via `just add-discovery`), pergunte qual decisão o indicador destrava, nunca "quais campos você quer".
   - Exija ou execute inspeção dos dados reais (*data profiling*: nulos, duplicados, códigos estranhos, fuso horário) antes de fechar regras de transformação.
2. **Matriz Bus e KPIs — `docs/data/bus-matrix.md`:**
   - Declare o **Grão exato** (*1 linha representa...*) em toda tabela fato antes de listar dimensões (`X`) e mantenha o mesmo grão no STTM e no contrato YAML.
   - Defina cada KPI uma única vez: tipo (`simples`, `derivada`, `razão`, `cumulativa`), fórmula exata, grão, filtros obrigatórios, fonte oficial e **regra de borda** (nulos, fuso, estornos).
3. **STTM — `docs/data/_templates/sttm-template.csv`:**
   - **Parta sempre do destino** (`target_table`, `target_column`), cobrindo **todas** as colunas do contrato com as 12 colunas exatas do cabeçalho.
   - Inclua `default_if_null` consistente com `nullable` e `transformation_rule`, **`example_in` e `example_out`** reais (ex.: `15990` → `159.90`) e `owner_status`.
   - Use aspas duplas em campos com vírgula (ex.: `"DECIMAL(12,2)"`).
4. **Contrato de dados — `docs/data/_templates/data-contract-template.yaml`:**
   - Use **`ODCS v3.2.0`** (`apiVersion: v3.2.0`, `kind: DataContract`). **Não** use a antiga `datacontract-specification.com` (descontinuada).
   - Para múltiplos contratos finais, crie arquivos `docs/data/contracts/*.odcs.yaml` (`just check` descobre automaticamente `*.odcs.yaml` e `*data-contract*.yaml`). Os arquivos em `_templates/` trazem o exemplo inicial `fct_pedidos` — copie para `docs/data/` ou `docs/data/contracts/` após o profiling real e remova `_templates/` quando concluir.
   - Mantenha `team` como **objeto** com `name` e `members` (lista), **não** como array.
   - **Regras de coluna** (`nullValues`, `invalidValues` com `arguments.validValues`) ficam dentro de **`schema[].properties[].quality[]`** — **nunca** use `column:` no nível de `schema[].quality[]` (regras de tabela como SQL ficam em `schema[].quality[]`).
   - Declare SLAs em `slaProperties` (`latency` / `availability`).
5. **Valide com `just check`:**
   - Executa validação CSV estrita (12 colunas RFC 4180), checagens estruturais básicas de `ODCS v3.2.0` offline e delega para `datacontract lint` automaticamente se a CLI estiver no `PATH`.
   - Use `just check --strict-odcs` quando quiser exigir validação oficial contra o JSON Schema via `datacontract` CLI.

## Erros comuns

- Começar o STTM pela origem e omitir colunas obrigatórias do destino (ou usar grão diferente da Matriz Bus).
- Deixar `"DECIMAL(12,2)"` sem aspas (quebra o CSV em 13 colunas).
- Escrever `column:` em `schema[].quality[]`, `team:` como lista YAML ou `default_if_null` contradizendo `validValues`.
- Definir KPI sem declarar grão ou regra de borda (gera totais duplicados ou divergentes).
