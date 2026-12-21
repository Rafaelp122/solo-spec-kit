# solo-spec-kit (v0.2)

Template GitHub (*Docs-as-Code*) em PT-BR para descoberta, especificação *Just-in-Time* e decisões arquiteturais em **projetos solo** — tanto software/web quanto pipelines de dados/BI. Funciona especialmente bem como **harness de contexto para agentes de IA**, mantendo regras curtas (1–2 telas por arquivo) e verificação automática leve (`just check`). A teoria e as referências de normas ficam isoladas no [`PLAYBOOK.md`](./PLAYBOOK.md).

> **Novo na área?** Consulte o [Guia de Termos na Wiki](https://github.com/Rafaelp122/solo-spec-kit/wiki) *(não é copiado ao usar o template)* e o exemplo completo em [`docs/examples/mini-pedidos/`](./docs/examples/mini-pedidos/README.md).

## 1. Escolha seu Perfil de Rigor

Após clicar em **"Use this template"**, escolha o nível abaixo (o comando poda arquivos, links e skills automaticamente com trava de segurança — sem apagar alterações não commitadas em `docs/`):

| Perfil | Quando usar | Arquivos ativos | Teto pré-código |
| --- | --- | --- | --- |
| **Nível 1 — Protótipo / Spike** *(opcional)* | Para spike de 30 min, um `README.md` curto basta. Use este perfil só se quiser `AGENTS.md`, Issue Forms e `just check` prontos. | [`docs/01-VISION.md`](./docs/01-VISION.md) + Issue Forms ([`vertical-slice.yml`](./.github/ISSUE_TEMPLATE/vertical-slice.yml) / [`spike.yml`](./.github/ISSUE_TEMPLATE/spike.yml)) | 30–60 min |
| **Nível 2 — Produto Solo / Portfólio** | SaaS, app web/backend contínuo ou projeto de portfólio | Nível 1 + [`docs/02-GLOSSARY.md`](./docs/02-GLOSSARY.md), [`docs/03-ROADMAP.md`](./docs/03-ROADMAP.md), [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md) (inclui Runbook mínimo), [`docs/adr/`](./docs/adr/README.md) e [`docs/specs/`](./docs/specs/_template-feature.md) | 3–5 h (1 fim de semana) |
| **Nível 3 — Cliente Externo ou Dados / BI** | Freelance, automação para negócio, Data Warehouse ou BI | Nível 2 + [`docs/discovery/interview-script.md`](./docs/discovery/interview-script.md), [`docs/data/`](./docs/data/bus-matrix.md) (Bus Matrix, STTM, ODCS v3.2.0) e aceite formal nos Gates 1, 4 e 6 | 1–2 dias intercalados |

> **Projeto já existente (*Brownfield*)?** Não rode `init-*` nem sobrescreva seu `README.md`. Siga o roteiro incremental em [`PLAYBOOK.md`](./PLAYBOOK.md#adoção-em-projeto-existente-brownfield).

> **Dados sem cliente externo?** Use o Nível 2 e traga só `docs/data/` do Nível 3, sem roteiro de discovery e sem aceite formal nos Gates. É o modo enxuto para pipeline com dado público e prazo curto, como um lakehouse de portfólio: visão, glossário, STTM, contrato de dados e ADRs, sem burocracia de cliente.

## 2. Fluxo das 6 Etapas (Duas Velocidades)

```mermaid
flowchart LR
    subgraph V1["Uma vez por iniciativa"]
        E1["1. Enquadramento\n01-VISION.md"] --> E2["2. Domínio\n02-GLOSSARY.md\n04-ARCHITECTURE.md"]
        E2 --> E3["3. Recorte\n03-ROADMAP.md"]
    end
    subgraph V2["Iterativo por fatia vertical"]
        E4["4. Spec Just-in-Time\nIssue / specs/"] --> E5["5. Decisões\nadr/"]
        E5 --> E6["6. Verificação Viva\nTestes + just check"]
        E6 -. "próxima fatia" .-> E4
    end
    E3 --> E4
```

## 3. Como Iniciar e Verificar

Com `just` instalado *(sem `just`, troque `just <receita>` por `python3 scripts/solo_kit.py <subcomando>`)*:

```bash
# 1. Simule e aplique UM perfil (trava se houver alterações não commitadas em docs/):
just init-proto --dry-run    # prévia do Nível 1 (use --force só se quiser sobrescrever)
# just init-proto            # Nível 1: mantém 01-VISION.md, checklist enxuto, Issue/PR templates
# just init-product          # Nível 2: remove docs/data, docs/discovery e docs/examples
# just init-data             # Nível 3: mantém todos os módulos (remove docs/examples; use --keep-examples para manter)

# 2. Crie artefatos sob demanda:
just new-adr "Autenticacao JWT"     # cria docs/adr/NNNN-slug.md e já atualiza docs/adr/README.md
just new-spec "Calculo de Frete"    # cria docs/specs/calculo-de-frete.md
just new-dmn "Politica de Desconto" # cria docs/specs/politica-de-desconto-rules.md

# 3. Verifique integridade (links, âncoras, e/ou, CSV STTM, ODCS v3.2.0, índice de ADRs e skills):
just check
```

*(Opcional, uma única vez no GitHub)* crie as labels usadas pelos Issue Forms:

```bash
gh label create slice --description "Fatia vertical ponta a ponta (1–3 dias)" --color 0e8a16
gh label create spike --description "Investigação técnica timeboxed" --color fbca04
```

## 4. Mapa do Repositório

| Caminho | Uso |
| --- | --- |
| [`AGENTS.md`](./AGENTS.md) | Regras sempre ativas para agentes de IA e roteamento das skills |
| [`.agents/skills/`](./.agents/skills/solo-init/SKILL.md) | 6 skills enxutas: `solo-init`, `solo-issue`, `solo-spec`, `solo-adr`, `solo-data-contract`, `solo-docs-sync` |
| [`scripts/solo_kit.py`](./scripts/solo_kit.py) | CLI local de inicialização segura, geradores e `check` offline |
| [`PLAYBOOK.md`](./PLAYBOOK.md) | Guia das 6 etapas, *Brownfield*, cola de comandos e referências de normas |
| [`docs/01-VISION.md`](./docs/01-VISION.md) | Problema, métricas de sucesso, É/Não É/Faz/Não Faz e Non-Goals |
| [`docs/02-GLOSSARY.md`](./docs/02-GLOSSARY.md) | Linguagem Ubíqua viva (1 frase por termo e colisões semânticas) |
| [`docs/03-ROADMAP.md`](./docs/03-ROADMAP.md) | Story Map textual, corte do MVP e Icebox (status vive nas Issues) |
| [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md) | Diagrama Mermaid, fronteiras, RNFs de sobrevivência e Runbook mínimo |
| [`docs/adr/`](./docs/adr/README.md) | Regra dos 3 meses e template `MADR v4.0.0` (índice atualizado via `just new-adr`) |
| [`docs/specs/`](./docs/specs/_template-feature.md) | Specs *Just-in-Time* (6 padrões EARS + Gherkin) e tabela [`DMN`](./docs/specs/_template-rules-dmn.md) |
| [`docs/data/`](./docs/data/bus-matrix.md) | *Opcional:* Matriz Bus/KPIs, [`sttm-template.csv`](./docs/data/sttm-template.csv) e [`ODCS v3.2.0`](./docs/data/data-contract-template.yaml) |
| [`docs/discovery/`](./docs/discovery/interview-script.md) | *Opcional:* roteiro de entrevista e observação (45 min) |
| [`docs/examples/mini-pedidos/`](./docs/examples/mini-pedidos/README.md) | Exemplo completo ponta a ponta (removido automaticamente no `just init-*`) |
| [`checklists/quality-gates.md`](./checklists/quality-gates.md) | Portões binários (Gates 1–6), 6 padrões EARS, regras de redação e INVEST |
| [`.github/ISSUE_TEMPLATE/`](./.github/ISSUE_TEMPLATE/vertical-slice.yml) | Issue Forms YAML (`vertical-slice.yml`, `spike.yml`, `config.yml`) |
| [`.github/PULL_REQUEST_TEMPLATE.md`](./.github/PULL_REQUEST_TEMPLATE.md) | Checklist curto de fechamento (Gate 6) em PRs |

## 5. Uso com Agentes de IA

O formato [`AGENTS.md`](./AGENTS.md) e as skills em `.agents/skills/` seguem o padrão aberto suportado em versões recentes de **Antigravity, Codex, Gemini CLI, Cursor e Copilot CLI**. Em versões mais antigas ou configurações específicas, crie um arquivo-ponte curto (`GEMINI.md`, `.cursor/rules/` ou `.github/copilot-instructions.md`) instruindo o agente a seguir `AGENTS.md`.

Ao rodar `just init-*`, o script remove automaticamente as skills e referências dos módulos que não se aplicam ao seu perfil e substitui este `README.md` por um stub limpo do seu projeto (mantendo os comandos e a teoria no [`PLAYBOOK.md`](./PLAYBOOK.md)).

## 6. Fora do Escopo (v0.2)

Este template **não** inclui rituais ágeis de equipe, código de aplicação, *boilerplates* de framework, padrões táticos de DDD nem pipelines complexas de CI/CD.
