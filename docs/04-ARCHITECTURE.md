# Arquitetura Macro, Metas de Qualidade e Runbook

<!-- Mantenha em 1–2 telas. Detalhes de decisões caras vão em ./adr/. -->

## Diagrama de Contexto e Módulos

<!-- Substitua os nós abaixo pelos seus módulos internos e sistemas externos reais. -->

```mermaid
flowchart LR
    U["Usuário"] --> APP["Módulo Core"]
    APP --> DB[("Banco de Dados")]
    APP --> EXT["API / Sistema Externo"]
    PIPE["Pipeline / Job"] --> DB
```

## Mapa de Fronteiras e Integrações

<!-- Registre apenas fronteiras reais entre módulos, APIs, filas ou pipelines de dados. -->

| Origem → Destino | Direção | Modo | Tipo de Contrato | Link / Local do Contrato |
| --- | --- | --- | --- | --- |
| _Ex.: Web → API Core_ | _Entrada_ | _Síncrono (HTTP)_ | _OpenAPI v3.1_ | _ex.: `openapi.yaml`_ |
| _Ex.: ERP → DW_ | _Entrada_ | _Lote (diário)_ | _ODCS v3.2.0_ | _ex.: `./data/data-contract-template.yaml`_ |
| | | | | |

<!-- Modos comuns: Síncrono (HTTP/RPC) | Evento/Fila (AsyncAPI v3.x) | Lote/ETL (ODCS v3.2.0 / STTM) -->

## Requisitos Não Funcionais de Sobrevivência (RNFs)

<!-- Foque no que realmente dói solo: custo, segurança/LGPD, backup, latência mínima e manutenção. -->
<!-- Formato Condição → Meta verificável. Evite palavras vagas como "rápido" ou "escalável". -->

| ID | Categoria | Condição / Estímulo | Meta Verificável | Como Validar |
| --- | --- | --- | --- | --- |
| `RNF-01` | _Custo_ | Operação normal da v1 | Infra + APIs ≤ R$ ___/mês | Fatura / alerta de orçamento |
| `RNF-02` | _Segurança_ | Requisição não autenticada ou acesso entre contas | 100% bloqueado (HTTP 401/403) + dados pessoais conforme LGPD | Teste automatizado |
| `RNF-03` | _Confiabilidade_ | Falha de banco ou erro destrutivo | Backup diário; perda máx. ≤ 24 h (RPO); retorno ≤ 2 h (RTO) | Teste de restauração |
| `RNF-04` | _Desempenho_ | Fluxo principal com volume real da v1 | p95 ≤ ___ ms para ___ req/min (ou batch ≤ ___ min) | Teste/medição local |
| `RNF-05` | _Manutenção_ | Mudança de regra ou retorno após 90 dias | Setup local ≤ 10 min; testes críticos em ≤ 60 s | Execução em máquina limpa |

## Operação e Runbook Mínimo

<!-- Preencha antes do primeiro deploy. Nunca coloque valores de segredos aqui — apenas nomes de variáveis. -->

- **Ambiente / Deploy:** <!-- onde roda e como publicar (comando ou workflow) -->
- **Variáveis de ambiente obrigatórias:** <!-- ex.: DATABASE_URL, APP_SECRET_KEY -->
- **Backup e restauração:** <!-- frequência, comando de restore e data do último teste real -->
- **Logs, erros e alerta de custo:** <!-- onde olhar quando quebrar e limite de alerta mensal -->

## Decisões Estruturais (ADRs)

<!-- Não duplique decisões aqui: linke para ./adr/README.md. -->

- Índice de ADRs: [docs/adr/README.md](./adr/README.md)
- Glossário e fronteiras de linguagem: [docs/02-GLOSSARY.md](./02-GLOSSARY.md)
- Referência de qualidade: [checklists/quality-gates.md](../checklists/quality-gates.md)
