# solo-spec-kit (v0.3)

Template GitHub (*Docs-as-Code*) em PT-BR para iniciar e evoluir **projetos solo** — Web/Backend, Fullstack, CLIs, Bibliotecas e (opcionalmente) Dados/BI — sem burocracia de equipe e com um **harness leve para agentes de IA**.

- **Núcleo único e enxuto** na raiz: comece a codificar em **15–30 min** (protótipo/CLI) ou **1–3 h** (produto contínuo), sem rodar script destrutivo de poda.
- **Zero dependências externas** no núcleo: `scripts/solo_kit.py` e `tests/` usam apenas `stdlib` do Python 3.12.
- **Módulos especializados em [`extras/`](./extras/README.md):** ative Dados/BI (`ODCS v3.2.0` + STTM), Discovery ou tabelas DMN sob demanda com cópia aditiva.

> **Exemplos completos ponta a ponta:** [Web / Backend — `mini-api-cupons`](./docs/examples/mini-api-cupons/README.md) · [Dados / BI — `mini-pedidos`](./extras/data/example-mini-pedidos/README.md) · [Guia de Termos na Wiki](https://github.com/Rafaelp122/solo-spec-kit/wiki) *(não é copiada ao usar o template)*.

## 1. Fluxo das 6 Etapas

```mermaid
flowchart LR
    subgraph V1["Uma vez por iniciativa"]
        E1["1. Enquadramento\n01-VISION.md"] --> E2["2. Domínio e RNFs\n02-GLOSSARY.md\n04-ARCHITECTURE.md"]
        E2 --> E3["3. Recorte\n03-ROADMAP.md"]
    end
    subgraph V2["Por fatia / mudança / bug"]
        E4["4. Spec / Delta / Bug\nIssue ou specs/"] --> E5["5. Decisões\nadr/ (3 meses)"]
        E5 --> E6["6. Verificação Viva\nTestes + just check"]
        E6 -. "próxima entrega" .-> E4
    end
    E3 --> E4
```

## 2. Como Começar

Clique em **"Use this template"** no GitHub (ou siga o roteiro *Brownfield* no [`PLAYBOOK.md`](./PLAYBOOK.md#adoção-em-projeto-existente-brownfield)) e use os comandos com `just` *(sem `just`, troque `just <receita>` por `python3 scripts/solo_kit.py <subcomando>`)*:

```bash
# 1. (Opcional) Ative extras de forma aditiva (aceita --dry-run):
just add-data                     # Dados/BI: Bus Matrix, STTM, ODCS v3.2.0 + ref. na skill
just add-discovery                # Roteiro de entrevista e observação (45 min)
just add-dmn                      # Template de tabela de decisão (DMN)

# 2. Crie artefatos sob demanda:
just new-adr "Autenticacao JWT" --status Proposed --motivador "RNF-01"
just new-spec "Calculo de Frete"  # cria docs/specs/calculo-de-frete.md (EARS + Gherkin + Delta)

# 3. Verifique integridade e status (stdlib pura — zero pip install):
just status                       # resumo de ADRs, perguntas P-XX e placeholders
just test                         # suíte unittest do solo_kit (não substitui testes do app)
just check                        # links, âncoras, e/ou, placeholders, STTM, ODCS básico, ADRs e skills
just check --strict-placeholders  # falha se restar '[preencher]' ou '_preencher_'
```

*(Ao iniciar seu projeto novo, remova os artefatos exclusivos do template — `extras/`, `docs/examples/`, `referencias/`, `CHANGELOG.md`, `CONTRIBUTING.md` e `.github/scripts/check_wiki.py` — com `just clean-template` (dry-run) seguido de `just clean-template --apply`, e substitua este `README.md` pelo README do seu app.)*

*(Opcional, uma única vez no GitHub)* crie as labels usadas pelos Issue Forms:

```bash
gh label create slice --description "Fatia vertical ponta a ponta (1–3 dias)" --color 0e8a16
gh label create spike --description "Investigação técnica timeboxed" --color fbca04
```

## 3. Mapa do Repositório

| Caminho | Uso |
| --- | --- |
| [`AGENTS.md`](./AGENTS.md) | Regras sempre ativas para agentes de IA (curtas, ~1 tela) |
| [`.agents/skills/solo-spec-kit/`](./.agents/skills/solo-spec-kit/SKILL.md) | 1 skill única com guias sob demanda em `references/` |
| [`PLAYBOOK.md`](./PLAYBOOK.md) | Guia offline enxuto das 6 etapas, *Brownfield* e cola de comandos |
| [`docs/01-VISION.md`](./docs/01-VISION.md) | Problema, métricas, **Non-Goals** e aprofundamento opcional (ENFN / Premissas) |
| [`docs/02-GLOSSARY.md`](./docs/02-GLOSSARY.md) | Linguagem Ubíqua viva (1 frase por termo e colisões semânticas) |
| [`docs/03-ROADMAP.md`](./docs/03-ROADMAP.md) | Espinha dorsal, corte do MVP e Icebox (status vive nas Issues) |
| [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md) | Diagrama Mermaid, fronteiras, RNFs (Web, CLI/Lib, Dados) e Runbook mínimo |
| [`docs/adr/`](./docs/adr/README.md) | Regra dos 3 meses e template adaptado de `MADR v4.0.0` |
| [`docs/specs/`](./docs/specs/_template-feature.md) | Specs *Just-in-Time* (EARS + Gherkin + bloco *Delta* pós-v1) |
| [`extras/`](./extras/README.md) | Módulos opt-in: `data/` (ODCS v3.2.0, STTM, Bus Matrix), `discovery/` e `dmn/` |
| [`docs/examples/mini-api-cupons/`](./docs/examples/mini-api-cupons/README.md) | Exemplo completo Web/Backend (OpenAPI + Gherkin + *Delta* + `unittest` + ADR) |
| [`checklists/quality-gates.md`](./checklists/quality-gates.md) | Portões binários (Gates 1–6), 6 padrões EARS, regras de redação e INVEST |
| [`.github/ISSUE_TEMPLATE/`](./.github/ISSUE_TEMPLATE/vertical-slice.yml) | Issue Forms YAML (`vertical-slice.yml`, `spike.yml`, `bug.yml`) |
| [`.github/PULL_REQUEST_TEMPLATE.md`](./.github/PULL_REQUEST_TEMPLATE.md) | Checklist curto de fechamento (Gate 6) em PRs |
| [`scripts/solo_kit.py`](./scripts/solo_kit.py) + [`tests/`](./tests/test_solo_kit.py) | CLI local e testes `unittest` em Python `stdlib` pura |

## 4. Compatibilidade com Agentes de IA

[`AGENTS.md`](./AGENTS.md) e `.agents/skills/solo-spec-kit/` seguem os padrões abertos adotados por **Antigravity, Codex, Gemini CLI, Cursor e Copilot CLI**. No **Claude Code**, `AGENTS.md` funciona como fallback quando não existe `CLAUDE.md` (se você usar `CLAUDE.md` ou `.claude/skills/`, basta criar um ponteiro curto ou symlink para `AGENTS.md` e `.agents/skills/`).

## 5. Fora do Escopo

Este template **não** inclui rituais ágeis de equipe, múltiplas personas de IA, código/boilerplates de frameworks, padrões táticos de DDD nem pipelines complexas de CI/CD.

## 6. Licença e Contribuições

Distribuído sob licença [MIT](./LICENSE). Contribuições enxutas são bem-vindas — veja [`CONTRIBUTING.md`](./CONTRIBUTING.md) e o histórico em [`CHANGELOG.md`](./CHANGELOG.md).
