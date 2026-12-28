# Arquitetura Macro, Metas de Qualidade e Runbook

- **Status:** `Rascunho` <!-- Mude para `Aprovado` após revisão humana do Gate 2 / Gate 5. -->

<!-- Mantenha em 1–2 telas. Detalhes de decisões caras vão em `docs/adr/` (`just new adr "Título"`). -->
<!-- Dica (Etapa 2): antes de travar módulos, faça um mini esboço visual (EventStorming ou Domain Storytelling solo, no papel ou Excalidraw) para expor eventos, exceções e casos de borda. -->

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
| _Ex.: Serviço A → Fila / Broker_ | _Assíncrono_ | _Evento / Mensagem_ | _AsyncAPI v3.x_ | _ex.: `asyncapi.yaml`_ |
| _Ex.: Usuário → CLI_ | _Entrada_ | _Flags / stdin / stdout_ | _Exit codes + `--help`_ | _ex.: `README.md`_ |
| _Ex.: Origem → DW (`docs/data/`)_ | _Entrada_ | _Lote (diário)_ | _ODCS v3.2.0_ | _ex.: `docs/data/contracts/<slug>.odcs.yaml`_ |
| | | | | |

## Requisitos Não Funcionais de Sobrevivência (RNFs)

<!-- Adapte ao seu domínio no formato Condição → Meta verificável. Não invente metas sem validação; use `[ABERTO]` quando necessário. -->
<!-- Referência ISO/IEC 25010:2023: além das categorias abaixo, avalie se usabilidade/interaction capability, compatibilidade, flexibilidade ou safety são críticas para o projeto. -->

| ID | Categoria | Condição / Estímulo | Meta Verificável | Como Validar |
| --- | --- | --- | --- | --- |
| `RNF-01` | _Custo_ | Operação normal da v1 | `[ABERTO]` (ex.: infra + APIs ≤ R$ X/mês) | Fatura / alerta de orçamento |
| `RNF-02` | _Segurança_ | Acesso indevido ou segredo exposto | `[ABERTO]` (ex.: 401/403 + zero segredos em logs/repo) | Teste automatizado |
| `RNF-03` | _Confiabilidade_ | Falha de banco, arquivo ou release quebrado | `[ABERTO]` (ex.: RPO/RTO ou rollback/SemVer) | Teste de restore ou CI |
| `RNF-04` | _Desempenho_ | Fluxo principal com volume real da v1 | `[ABERTO]` (ex.: p95, tempo CLI ou janela ETL) | Teste/medição local |
| `RNF-05` | _Manutenção_ | Retorno após 90 dias | `[ABERTO]` (ex.: setup local ≤ 10 min; testes críticos ≤ 60 s) | Execução em máquina limpa |

## Operação e Runbook Mínimo

<!-- Preencha antes do primeiro deploy ou publicação de pacote. Nunca grave valores de segredos aqui — apenas nomes de variáveis. -->

- **Ambiente / Deploy / Release:** `[ABERTO]`
- **Variáveis de ambiente obrigatórias:** `[ABERTO]` <!-- apenas nomes, ex.: DATABASE_URL (ou "nenhuma") -->
- **Backup, restauração ou rollback:** `[ABERTO]`
- **Logs, erros e alerta de custo:** `[ABERTO]`

## Referências

- Decisões estruturais: `docs/adr/README.md` (criado em `just new adr "Título"`)
- Glossário e fronteiras de linguagem: `docs/02-GLOSSARY.md`
- Referência de qualidade: [checklists/quality-gates.md](../checklists/quality-gates.md)
