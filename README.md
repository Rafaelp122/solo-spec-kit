# solo-spec-kit

Template GitHub (*Docs-as-Code*) em PT-BR para descoberta, especificação *Just-in-Time* e decisões arquiteturais em **projetos solo** — tanto software/web quanto pipelines de dados/BI. Cada arquivo preenchível cabe em 1–2 telas com instruções curtas em comentários HTML; a teoria e as referências da pesquisa ficam isoladas no [`PLAYBOOK.md`](./PLAYBOOK.md).

> **Novo na área?** Consulte o [Guia de Termos na Wiki](https://github.com/Rafaelp122/solo-spec-kit/wiki) *(não é copiado ao usar o template)*.

## 1. Escolha seu Perfil de Rigor

Após clicar em **"Use this template"**, escolha o nível abaixo e apague o que não for usar:

| Perfil | Quando usar | Arquivos obrigatórios | Teto pré-código |
| --- | --- | --- | --- |
| **Nível 1 — Protótipo / Spike** | Validação de ideia, ferramenta pessoal rápida ou estudo técnico | [`docs/01-VISION.md`](./docs/01-VISION.md) + Issues ([`vertical-slice.md`](./.github/ISSUE_TEMPLATE/vertical-slice.md) / [`spike.md`](./.github/ISSUE_TEMPLATE/spike.md)) | 30–60 min |
| **Nível 2 — Produto Solo / Portfólio** | SaaS, app web/backend contínuo ou projeto de portfólio | Nível 1 + [`docs/02-GLOSSARY.md`](./docs/02-GLOSSARY.md), [`docs/03-ROADMAP.md`](./docs/03-ROADMAP.md), [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md), [`docs/adr/`](./docs/adr/README.md) e [`docs/specs/`](./docs/specs/_template-feature.md) (sob demanda) | 3–5 h (1 fim de semana) |
| **Nível 3 — Cliente Externo ou Dados / ETL** | Freelance, automação para negócio, Data Warehouse ou BI | Nível 2 + [`docs/discovery/interview-script.md`](./docs/discovery/interview-script.md), [`docs/data/`](./docs/data/bus-matrix.md) (Bus Matrix, STTM, ODCS v3.2.0) e aceite formal nos Gates 1, 4 e 6 | 1–2 dias intercalados |

## 2. Fluxo das 6 Etapas (Duas Velocidades)

```mermaid
flowchart LR
    subgraph V1["Uma vez por iniciativa"]
        E1["1. Enquadramento\n01-VISION.md"] --> E2["2. Domínio\n02-GLOSSARY.md\n04-ARCHITECTURE.md"]
        E2 --> E3["3. Recorte\n03-ROADMAP.md"]
    end
    subgraph V2["Iterativo por fatia vertical"]
        E4["4. Spec Just-in-Time\nIssue / specs/"] --> E5["5. Decisões\nadr/ (MADR v4.0.0)"]
        E5 --> E6["6. Verificação Viva\nTestes + Docs"]
        E6 -. "próxima fatia" .-> E4
    end
    E3 --> E4
```

## 3. Como Iniciar (3 Comandos)

Com `just` instalado *(ou use a alternativa manual abaixo)*:

```bash
# 1. Escolha UM perfil logo após criar o repositório a partir do template:
just init-proto      # Nível 1: mantém 01-VISION.md, checklists/ e .github/
# just init-product  # Nível 2: remove docs/data/ e docs/discovery/
# just init-data     # Nível 3: mantém todos os módulos e mostra o checklist

# 2. Ao surgir uma decisão cara (regra dos 3 meses), crie um ADR:
just new-adr "Autenticacao JWT"

# 3. Para fluxos não triviais que não cabem numa Issue, crie uma spec Just-in-Time:
just new-spec "Calculo de Frete"
```

*Sem `just` (ex.: Nível 2):*

```bash
rm -rf docs/data docs/discovery
cp docs/adr/0000-template.md docs/adr/0001-autenticacao-jwt.md
cp docs/specs/_template-feature.md docs/specs/minha-fatia.md
```

## 4. Mapa do Repositório

| Caminho | Uso |
| --- | --- |
| [`AGENTS.md`](./AGENTS.md) | Regras sempre ativas para agentes de IA e roteamento das skills |
| [`.agents/skills/`](./.agents/skills/solo-init/SKILL.md) | 6 skills enxutas: `solo-init`, `solo-issue`, `solo-spec`, `solo-adr`, `solo-data-contract`, `solo-docs-sync` |
| [`PLAYBOOK.md`](./PLAYBOOK.md) | Guia enxuto das 6 etapas + referências curadas da pesquisa |
| [`docs/01-VISION.md`](./docs/01-VISION.md) | Problema, métricas de sucesso, É/Não É/Faz/Não Faz e Non-Goals |
| [`docs/02-GLOSSARY.md`](./docs/02-GLOSSARY.md) | Linguagem Ubíqua viva (1 frase por termo + colisões) |
| [`docs/03-ROADMAP.md`](./docs/03-ROADMAP.md) | Story Map textual, MVP (*Walking Skeleton*), SPIDR e Icebox |
| [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md) | Diagrama Mermaid, fronteiras e RNFs (`ISO/IEC 25010:2023` / Q42) |
| [`docs/adr/`](./docs/adr/README.md) | Regra dos 3 meses e template `MADR v4.0.0` (≤ 35 linhas) |
| [`docs/specs/`](./docs/specs/_template-feature.md) | Specs *Just-in-Time* (EARS + Gherkin) e tabela de decisão [`DMN`](./docs/specs/_template-rules-dmn.md) |
| [`docs/data/`](./docs/data/bus-matrix.md) | *Opcional:* Matriz Bus/KPIs, [`sttm-template.csv`](./docs/data/sttm-template.csv) e [`ODCS v3.2.0`](./docs/data/data-contract-template.yaml) |
| [`docs/discovery/`](./docs/discovery/interview-script.md) | *Opcional:* roteiro de 45 min (NN/g, *The Mom Test*, *Contextual Inquiry*) |
| [`checklists/quality-gates.md`](./checklists/quality-gates.md) | Portões binários (Gates 1–6), 6 padrões EARS, INCOSE GtWR v4 e INVEST |
| [`.github/ISSUE_TEMPLATE/`](./.github/ISSUE_TEMPLATE/vertical-slice.md) | Templates de Issue para fatia vertical e [`spike.md`](./.github/ISSUE_TEMPLATE/spike.md) |

## 5. Uso com Agentes de IA

O [`AGENTS.md`](./AGENTS.md) é lido automaticamente por Antigravity, Codex, Gemini CLI, Cursor e Copilot CLI. As skills em `.agents/skills/` cobrem inicialização (`solo-init`), Issues (`solo-issue`), specs/DMN (`solo-spec`), ADRs (`solo-adr`), dados/ODCS (`solo-data-contract`) e fechamento Gate 6 (`solo-docs-sync`) — e usam o [`justfile`](./justfile) intacto.

## 6. Fora do Escopo (v0.1)

Este template **não** inclui rituais ágeis de equipe, código de aplicação, *boilerplates* de framework, padrões táticos de DDD nem automações complexas de CI/CD.
