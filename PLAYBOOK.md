# Playbook — Guia de Bolso Solo

Notas offline que permanecem no projeto mesmo depois que você substituir o `README.md` pelo README do seu app.

## Calibração

- **Teto pré-código:** 15–30 min em protótipo/CLI/spike; 1–3 h em app web/backend; 1–2 dias intercalados com cliente externo e dados/BI.
- **Solo próprio vs. cliente externo:** sozinho, os *Quality Gates* freiam perfeccionismo e *scope creep*. Com cliente externo, **Gates 1, 4 e 6** exigem aceite explícito.
- **Fonte única de status:** `docs/03-ROADMAP.md` define espinha dorsal, corte do MVP e Icebox; o status de execução vive exclusivamente nas **GitHub Issues**.

## Adoção em Projeto Existente (*Brownfield*)

1. Copie `AGENTS.md`, `.agents/`, `scripts/solo_kit.py`, `justfile` (ou mescle receitas), `checklists/quality-gates.md`, `.github/PULL_REQUEST_TEMPLATE.md` e `.github/ISSUE_TEMPLATE/`. *(Não sobrescreva seu `README.md` nem `tests/`.)*
2. Gere apenas os docs que for usar via `just new <artefato>`.
3. Preencha primeiro **Non-Goals**, **10 termos já usados no código**, **Runbook mínimo**, **ADRs retroativos** (apenas decisões difíceis de reverter — regra dos 3 meses) e **5–8 guardrails** no `AGENTS.md`.
4. Documente somente as fatias e fronteiras que tocar daqui para frente (evite paridade cega em migrações).

## Pós-v1

- Reporte falhas com [`bug.yml`](./.github/ISSUE_TEMPLATE/bug.yml) (reprodução mínima + teste de regressão).
- Para alterar feature já entregue sem reescrever specs antigas, use o bloco **Mudança / Delta** gerado por `just new spec`.

## Onde Consultar

- **Comandos e flags:** `just` (ou `just help`) — sem `just`, use `python3 scripts/solo_kit.py --help`.
- **Gates 1–6, EARS, escrita e INVEST:** [`checklists/quality-gates.md`](./checklists/quality-gates.md).
- **Regras para agentes de IA:** [`AGENTS.md`](./AGENTS.md) e `.agents/skills/solo-spec-kit/`.

## Referências Essenciais

- **Visão & Discovery:** [Lean Inception](https://caroli.org/lean-inception-3/) · [The Mom Test](https://www.momtestbook.com/) · [User Interviews 101 (NN/g)](https://www.nngroup.com/articles/user-interviews/)
- **Fatiamento & BDD:** [Story Mapping (Patton)](https://jpattonassociates.com/story-mapping-quick-ref/) · [SPIDR](https://www.mountaingoatsoftware.com/agile/five-simple-but-powerful-ways-to-split-user-stories) · [INVEST (Bill Wake)](https://xp123.com/invest-in-good-stories-and-smart-tasks/) · [Gherkin Reference](https://cucumber.io/docs/gherkin/reference/)
- **Requisitos & Regras:** [EARS (Alistair Mavin)](https://alistairmavin.com/ears/) · [OMG DMN v1.6](https://www.omg.org/spec/DMN/)
- **Arquitetura & ADRs:** [MADR v4.0.0](https://adr.github.io/madr/) · [arc42 Q42](https://quality.arc42.org/) · [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html)
- **Contratos:** [OpenAPI v3.1](https://spec.openapis.org/oas/v3.1.0) · [ODCS (Bitol)](https://bitol.io/odcs/) · [MetricFlow (dbt)](https://docs.getdbt.com/docs/build/about-metricflow)
- **SDD & Agentes:** [AGENTS.md](https://agents.md/) · [Agent Skills](https://agentskills.io/) · [OpenSpec](https://github.com/Fission-AI/OpenSpec)
