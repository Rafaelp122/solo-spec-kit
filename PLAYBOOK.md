# Playbook — Guia de Bolso Solo (6 Etapas)

Guia offline curto para ficar no seu projeto mesmo depois que você trocar o `README.md` pelo README do seu app. A teoria detalhada, o dicionário de siglas e a lista completa de 65 referências vivem na [Wiki](https://github.com/Rafaelp122/solo-spec-kit/wiki).

## 4 Princípios de Calibração

- **Teto pré-código:** 15–30 min em protótipo/CLI/spike; 1–3 h em app web/backend; 1–2 dias intercalados se houver cliente externo e dados/BI.
- **Solo próprio vs. cliente externo:** sozinho, os *Quality Gates* freiam perfeccionismo e *scope creep*. Com cliente externo, **Gates 1, 4 e 6** exigem aceite explícito.
- **Fonte única de status:** `docs/03-ROADMAP.md` define espinha dorsal, corte do MVP e Icebox; o status vivo fica exclusivamente nas **GitHub Issues**.
- **Núcleo vs. exemplos:** após ativar os extras necessários, use `just clean-template` (dry-run) e `just clean-template --apply` para remover `extras/`, `docs/examples/`, `referencias/`, `CHANGELOG.md`, `CONTRIBUTING.md` e `.github/scripts/check_wiki.py`, e troque o `README.md` pelo README do seu app. `PLAYBOOK.md` e `checklists/quality-gates.md` permanecem como guias offline opcionais.

## Fluxo das 6 Etapas

| Etapa | Objetivo | Arquivo | Quando parar |
| --- | --- | --- | --- |
| **1. Enquadramento** | Dor real (fato passado), 1–3 métricas, restrições e **Non-Goals** | [`docs/01-VISION.md`](./docs/01-VISION.md) | [Gate 1](./checklists/quality-gates.md#gate-1--enquadramento) verde |
| **2. Domínio e RNFs** | Vocabulário único, fronteiras, RNFs de sobrevivência e Runbook mínimo | [`docs/02-GLOSSARY.md`](./docs/02-GLOSSARY.md) + [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md) | [Gate 2](./checklists/quality-gates.md#gate-2--descoberta-de-domínio) verde |
| **3. Recorte** | Espinha dorsal, linha de corte do MVP e fatias verticais de 1–3 dias (SPIDR/INVEST) | [`docs/03-ROADMAP.md`](./docs/03-ROADMAP.md) + [Issue Forms](./.github/ISSUE_TEMPLATE/vertical-slice.yml) | [Gate 3](./checklists/quality-gates.md#gate-3--recorte-e-fatiamento) verde |
| **4. Spec *Just-in-Time*** | Só a fatia atual: regras EARS, exemplos Gherkin ou bloco *Delta* (pós-v1) | Issue ou [`docs/specs/`](./docs/specs/_template-feature.md) | [Gate 4](./checklists/quality-gates.md#gate-4--especificação-e-contratos) verde |
| **5. Decisões (ADRs)** | Regra dos **3 meses** (vai precisar lembrar o porquê em 90 dias?) | [`docs/adr/`](./docs/adr/README.md) | [Gate 5](./checklists/quality-gates.md#gate-5--arquitetura-e-adrs) verde |
| **6. Verificação Viva** | Exemplos (e bugs) viram testes; docs atualizadas no mesmo PR | Suíte de testes + [PR Template](./.github/PULL_REQUEST_TEMPLATE.md) | [Gate 6](./checklists/quality-gates.md#gate-6--verificação-e-docs-vivas) + `just check` |

> **Pós-v1:** reporte falhas com [`bug.yml`](./.github/ISSUE_TEMPLATE/bug.yml) (reprodução mínima + teste de regressão). Para alterar feature já entregue sem reescrever specs antigas, use o bloco **Mudança / Delta** de [`_template-feature.md`](./docs/specs/_template-feature.md) (inspirado no `OpenSpec`).

## Adoção em Projeto Existente (*Brownfield*)

1. Copie apenas `AGENTS.md`, `.agents/skills/`, `scripts/solo_kit.py`, `justfile` (ou mescle receitas), `checklists/quality-gates.md`, `.github/PULL_REQUEST_TEMPLATE.md` e `.github/ISSUE_TEMPLATE/`. *(Não sobrescreva seu `README.md`.)*
2. Crie `docs/01-VISION.md`, `docs/02-GLOSSARY.md` e `docs/04-ARCHITECTURE.md` conforme precisar.
3. Preencha primeiro **Non-Goals**, **10 termos já usados no código**, o **Runbook mínimo** e **5–8 guardrails** no `AGENTS.md`.
4. Documente apenas as fatias e fronteiras que você tocar daqui para frente (evite paridade cega em migrações).

## Cola de Comandos (`just` / `python3 scripts/solo_kit.py`)

```bash
# Ativar extras sob demanda (cópia aditiva — nunca sobrescreve; aceita --dry-run)
just add-data                     # Dados/BI: Bus Matrix, STTM, ODCS v3.2.0 + ref. na skill
just add-discovery                # Roteiro de entrevista e observação (45 min)
just add-dmn                      # Template de tabela de decisão (DMN)

# Geradores
just new-adr "Autenticacao JWT" --status Proposed --motivador "RNF-01"
just new-spec "Calculo de Frete"  # cria docs/specs/calculo-de-frete.md
just new-dmn "Politica Desconto"  # cria docs/specs/politica-desconto-rules.md (após add-dmn)

# Limpeza pós-template e status (Python stdlib pura — zero PyYAML)
just clean-template               # dry-run: lista artefatos exclusivos do template
just clean-template --apply       # remove extras/, exemplos, CHANGELOG/CONTRIBUTING do kit e check_wiki.py
just status                       # resumo de ADRs, perguntas P-XX e placeholders
just test                         # testes do utilitário solo_kit (não substitui testes do app)
just check                        # links, âncoras, e/ou, placeholders, STTM, ODCS básico, ADRs e skills
just check --strict-prose         # também falha em avisos de 'e/ou' na prosa geral
just check --strict-placeholders  # também falha em '[preencher]' ou '_preencher_'
just check --strict-odcs          # exige `datacontract` CLI para validação ODCS oficial
```

## Referências Essenciais

*(Lista completa com 65 links de normas e artigos na [Wiki — Referências Curadas](https://github.com/Rafaelp122/solo-spec-kit/wiki/Referencias-Curadas).)*

- **Visão & Discovery:** [Lean Inception](https://caroli.org/lean-inception-3/) · [The Mom Test](https://www.momtestbook.com/) · [User Interviews 101 (NN/g)](https://www.nngroup.com/articles/user-interviews/)
- **Fatiamento & BDD:** [Story Mapping (Patton)](https://jpattonassociates.com/story-mapping-quick-ref/) · [SPIDR](https://www.mountaingoatsoftware.com/agile/five-simple-but-powerful-ways-to-split-user-stories) · [INVEST (Bill Wake)](https://xp123.com/invest-in-good-stories-and-smart-tasks/) · [Gherkin Reference](https://cucumber.io/docs/gherkin/reference/)
- **Requisitos & Regras:** [EARS (Alistair Mavin)](https://alistairmavin.com/ears/) · [OMG DMN v1.6](https://www.omg.org/spec/DMN/)
- **Arquitetura & ADRs:** [MADR v4.0.0](https://adr.github.io/madr/) · [arc42 Q42](https://quality.arc42.org/) · [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html)
- **Contratos:** [OpenAPI v3.1](https://spec.openapis.org/oas/v3.1.0) · [ODCS (Bitol)](https://bitol.io/odcs/) · [MetricFlow (dbt)](https://docs.getdbt.com/docs/build/about-metricflow)
- **SDD & Agentes:** [AGENTS.md](https://agents.md/) · [Agent Skills](https://agentskills.io/) · [OpenSpec](https://github.com/Fission-AI/OpenSpec)
