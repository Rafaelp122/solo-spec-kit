---
name: solo-spec-kit
description: >-
  Use when managing a solo software, API, CLI, library, or data/BI project with
  solo-spec-kit: starting a project or adopting brownfield, activating optional
  extras (data/discovery/dmn), creating slice/spike/bug Issues, writing
  Just-in-Time EARS/Gherkin or delta specs, creating/superseding ADRs, or
  closing a slice/PR with Gate 6 and just check.
---

# `solo-spec-kit` — Gestão Enxuta de Projetos Solo

Skill única para operar o fluxo do repositório. Antes de agir, leia **apenas** a referência do cenário atual:

| Cenário | Leia antes de agir |
| --- | --- |
| Iniciar projeto novo, adotar em repo existente (*brownfield*), ativar `extras/` ou preencher docs iniciais | [references/init.md](./references/init.md) |
| Customizar `AGENTS.md` com guardrails de arquitetura, fronteiras, segurança ou governança | [references/guardrails.md](./references/guardrails.md) |
| Criar, refinar, quebrar (SPIDR/INVEST) ou publicar Issues (`vertical-slice`, `spike`, `bug`) | [references/issue.md](./references/issue.md) |
| Especificar feature não trivial, mudança pós-v1 (*delta*), EARS, Gherkin ou DMN (se ativo) | [references/spec.md](./references/spec.md) |
| Avaliar (regra dos 3 meses), criar (`just new-adr`) ou substituir (`Superseded`) um ADR | [references/adr.md](./references/adr.md) |
| Finalizar fatia/PR/commit, rodar testes + `just check` e sincronizar docs (Gate 6) | [references/docs-sync.md](./references/docs-sync.md) |

*(Se `docs/data/` estiver ativo via `just add-data`, consulte também `references/data-contract.md`.)*

## Regras rápidas sempre válidas

- Respeite **Non-Goals** em [docs/01-VISION.md](../../../docs/01-VISION.md) e o vocabulário em [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md).
- Prefira `just` / `python3 scripts/solo_kit.py` (`add-data`, `add-discovery`, `add-dmn`, `new-adr`, `new-spec`, `new-dmn`, `test`, `check`) em vez de copiar templates na mão.
- Ative módulos de `extras/` apenas quando o projeto realmente precisar — nunca copie tudo "por garantia".
- Consulte [checklists/quality-gates.md](../../../checklists/quality-gates.md) para portões binários, EARS e regras de escrita; [PLAYBOOK.md](../../../PLAYBOOK.md) para o guia humano das 6 etapas.
