# Arquitetura Macro, Metas de Qualidade e Runbook

<!-- Mantenha em 1–2 telas. Detalhes de decisões caras vão em ./adr/. -->

## Diagrama de Contexto e Módulos

```mermaid
flowchart LR
    U["Usuário / Cliente"] --> APP["Módulo Core (API / Web / CLI / Lib)"]
    APP --> DB[("Persistência / Arquivo")]
    APP --> EXT["Sistema Externo (se houver)"]
```

## Mapa de Fronteiras e Integrações

<!-- Registre apenas fronteiras reais entre módulos, APIs públicas, CLIs, filas ou pipelines. -->

| Origem → Destino | Direção | Modo | Tipo de Contrato | Link / Local do Contrato |
| --- | --- | --- | --- | --- |
| _Ex.: Frontend → API Core_ | _Entrada_ | _Síncrono (HTTP)_ | _OpenAPI v3.1_ | _ex.: `openapi.yaml`_ |
| _Ex.: Usuário → CLI_ | _Entrada_ | _Flags / stdin / stdout_ | _Exit codes + `--help`_ | _ex.: `README.md`_ |
| _Ex.: ERP → DW (extra `data/`)_ | _Entrada_ | _Lote (diário)_ | _ODCS v3.2.0_ | _ex.: `docs/data/contracts/*.odcs.yaml` (modelo em `docs/data/_templates/data-contract-template.yaml`)_ |
| | | | | |

## Requisitos Não Funcionais de Sobrevivência (RNFs)

<!-- Adapte ao seu domínio (Web/API, CLI, Biblioteca ou Dados/ETL) no formato Condição → Meta verificável. -->

| ID | Categoria | Condição / Estímulo | Meta Verificável | Como Validar |
| --- | --- | --- | --- | --- |
| `RNF-01` | _Custo_ | Operação normal da v1 | Infra + APIs ≤ R$ ___/mês | Fatura / alerta de orçamento |
| `RNF-02` | _Segurança_ | Acesso indevido ou segredo exposto | Web/API: 100% bloqueado (401/403) + LGPD; CLI/Lib: zero segredos em logs/repo | Teste automatizado |
| `RNF-03` | _Confiabilidade_ | Falha de banco, arquivo ou release quebrado | Web/Dados: backup diário (RPO ≤ 24 h / RTO ≤ 2 h); Lib/CLI: rollback/SemVer sem quebrar API | Teste de restore ou CI |
| `RNF-04` | _Desempenho_ | Fluxo principal com volume real da v1 | p95 ≤ ___ ms (API) ou comando ≤ ___ s (CLI) ou carga ≤ ___ min (ETL) | Teste/medição local |
| `RNF-05` | _Manutenção_ | Retorno após 90 dias | Setup local ≤ 10 min; testes críticos em ≤ 60 s | Execução em máquina limpa |

## Operação e Runbook Mínimo

<!-- Preencha antes do primeiro deploy ou publicação de pacote. Nunca grave valores de segredos aqui — apenas nomes de variáveis. -->

- **Ambiente / Deploy / Release:** <!-- onde roda e como publicar (API, CLI, pacote PyPI/npm ou pipeline) -->
- **Variáveis de ambiente obrigatórias:** <!-- ex.: DATABASE_URL, APP_SECRET_KEY (ou "nenhuma") -->
- **Backup, restauração ou rollback:** <!-- comando de restore/rollback e data do último teste real -->
- **Logs, erros e alerta de custo:** <!-- onde olhar quando quebrar e limite de alerta mensal -->

## Decisões Estruturais (ADRs)

- Índice de ADRs: [docs/adr/README.md](./adr/README.md)
- Glossário e fronteiras de linguagem: [docs/02-GLOSSARY.md](./02-GLOSSARY.md)
- Referência de qualidade: [checklists/quality-gates.md](../checklists/quality-gates.md)
