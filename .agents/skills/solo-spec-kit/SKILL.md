---
name: solo-spec-kit
description: >-
  Use when managing a solo software or data/BI project with solo-spec-kit:
  initializing a profile or adopting brownfield, creating/splitting vertical
  slices or spike Issues, writing Just-in-Time EARS/Gherkin specs or DMN tables,
  creating/superseding ADRs, modeling Bus Matrix/KPIs/STTM/ODCS v3.2.0 data
  contracts, or closing a slice/PR with Gate 6 and just check.
---

# `solo-spec-kit` — Gestão Enxuta de Projetos Solo

Skill única para operar todo o fluxo do repositório. Antes de agir, leia **apenas** a referência correspondente ao cenário atual:

| Cenário | Leia antes de agir |
| --- | --- |
| Iniciar projeto novo (`just init-*`), adotar em repo existente (*brownfield*), escolher perfil ou preencher docs iniciais | [references/init.md](./references/init.md) |
| Customizar `AGENTS.md` com guardrails de arquitetura, fronteiras, segurança ou governança do projeto | [references/guardrails.md](./references/guardrails.md) |
| Criar, refinar, quebrar (SPIDR/INVEST) ou publicar GitHub Issues (`vertical-slice.yml` / `spike.yml`) | [references/issue.md](./references/issue.md) |
| Especificar feature não trivial, regras EARS, cenários Gherkin ou tabela de decisão DMN | [references/spec.md](./references/spec.md) |
| Avaliar (regra dos 3 meses), criar (`just new-adr`) ou substituir (`Superseded`) um ADR | [references/adr.md](./references/adr.md) |
| Modelar dados/BI, Matriz Bus, KPIs, STTM (CSV) ou contrato `ODCS v3.2.0` | [references/data-contract.md](./references/data-contract.md) |
| Finalizar fatia/PR/commit, rodar testes + `just check` e checar sincronia de docs (Gate 6) | [references/docs-sync.md](./references/docs-sync.md) |

## Regras rápidas sempre válidas

- Respeite **Non-Goals** em [docs/01-VISION.md](../../../docs/01-VISION.md) e o vocabulário em [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md) (se existir no perfil ativo).
- Prefira sempre `just` / `python3 scripts/solo_kit.py` (`init-*`, `new-adr`, `new-spec`, `new-dmn`, `check`) em vez de copiar templates na mão.
- Nunca crie ou recrie pastas removidas pelo perfil ativo (`docs/adr/`, `docs/specs/`, `docs/data/`, `docs/discovery/`) sem avisar e confirmar com o usuário.
- Consulte [checklists/quality-gates.md](../../../checklists/quality-gates.md) para os portões binários e [PLAYBOOK.md](../../../PLAYBOOK.md) para teoria e referências.
