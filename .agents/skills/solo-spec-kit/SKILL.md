---
name: solo-spec-kit
description: >-
  Use when managing a solo software, API, CLI, library, or data/BI project with
  solo-spec-kit: starting a project stage-by-stage with hard stops, adopting
  brownfield, generating on-demand docs via `just new`, creating slice/spike/bug
  Issues, writing Just-in-Time EARS/Gherkin/DMN or delta specs, creating/superseding
  ADRs, defining ODCS v3.2.0/STTM data contracts, or closing a PR with Gate 6.
---

# `solo-spec-kit` — Gestão Enxuta de Projetos Solo

Skill única para operar o fluxo **uma etapa por vez**. Antes de agir, leia **apenas** a referência do cenário atual:

| Cenário | Leia antes de agir |
| --- | --- |
| Iniciar projeto novo (4 paradas com *hard stop*), *brownfield* ou docs iniciais | [references/init.md](./references/init.md) |
| Customizar `AGENTS.md` com guardrails de arquitetura, fronteiras, segurança ou governança | [references/guardrails.md](./references/guardrails.md) |
| Dados/BI: Matriz Bus, STTM (12 col.) e contratos `ODCS v3.2.0` (`just new data` / `contract`) | [references/data-contract.md](./references/data-contract.md) |
| Issues (`slice`/`spike`/`bug`), specs *Just-in-Time*/*delta*/DMN, ADRs (3 meses) ou Gate 6 | [references/workflow.md](./references/workflow.md) |

## Regras rápidas sempre válidas

- **Uma etapa por turno (*hard stop*):** nunca encadeie múltiplos `just new` no mesmo turno nem avance `domain`/`roadmap` sem `- **Status:** \`Aprovado\`` nas etapas anteriores (comandos sob demanda como `spec`/`adr`/`data`/`contract` apenas avisam se a Visão estiver pendente, para não travar *spikes*).
- **Zero invenção:** nunca invente dores, métricas, baselines, públicos, *Non-Goals* ou termos; marque lacunas como `[ABERTO]`.
- Use `just` (ou `just help` para categorias; sem `just`, `python3 scripts/solo_kit.py <cmd>`).
- Guia binário dos Gates 1–6, EARS, escrita e INVEST em [checklists/quality-gates.md](../../../checklists/quality-gates.md); calibração e *Brownfield* em [PLAYBOOK.md](../../../PLAYBOOK.md).
