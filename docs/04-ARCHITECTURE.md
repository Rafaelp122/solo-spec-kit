# Arquitetura Macro e RNFs de Sobrevivência

<!-- Mantenha em 1–2 telas. Detalhes de decisões caras vão em ./adr/ (MADR v4.0.0). -->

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

## Requisitos Arquiteturalmente Significativos (ASRs / RNFs de Sobrevivência)

<!-- Foque no que realmente dói solo: custo, segurança/LGPD, backup, latência mínima e manutenção. -->
<!-- Formato Estímulo → Métrica (arc42 Q42). Evite palavras vagas como "rápido" ou "escalável". -->

| ID | Categoria (ISO/IEC 25010:2023) | Estímulo / Condição | Métrica Verificável (Q42) | Como Validar |
| --- | --- | --- | --- | --- |
| `RNF-01` | _Custo (Restrição)_ | Operação normal da v1 | Infra + APIs ≤ R$ ___/mês | Fatura / alerta de budget |
| `RNF-02` | _Security_ | Requisição não autenticada ou acesso entre contas | 100% bloqueado (HTTP 401/403) + dados pessoais conforme LGPD | Teste automatizado |
| `RNF-03` | _Reliability_ | Falha de banco ou erro destrutivo | Backup diário; RPO ≤ 24 h; RTO ≤ 2 h | Teste de restauração |
| `RNF-04` | _Performance Efficiency_ | Fluxo principal com volume real da v1 | p95 ≤ ___ ms para ___ req/min (ou batch ≤ ___ min) | Teste/medição local |
| `RNF-05` | _Maintainability_ | Mudança de regra ou retorno após 90 dias | Setup local ≤ 10 min; testes críticos em ≤ 60 s | Execução em máquina limpa |

## Decisões Estruturais (ADRs)

<!-- Não duplique decisões aqui: linke para ./adr/README.md. -->

- Índice de ADRs: [docs/adr/README.md](./adr/README.md)
- Glossário e fronteiras de linguagem: [docs/02-GLOSSARY.md](./02-GLOSSARY.md)
- Referência de qualidade: [checklists/quality-gates.md](../checklists/quality-gates.md)
