# solo-spec-kit (v0.5)

Template GitHub enxuto (*Docs-as-Code*) em PT-BR para iniciar e evoluir **projetos solo** — **uma etapa por vez**, com geração sob demanda via `just new` e *hard stop* para agentes de IA.

- **Zero poluição inicial:** `docs/` não nasce pré-populada, não há `extras/` nem exemplos fictícios na branch `main`.
- **Zero dependências externas:** `scripts/solo_kit.py` e `scripts/test_solo_kit.py` usam apenas `stdlib` do Python 3.12.
- **Uma etapa por vez:** cada doc nasce com `Status: Rascunho` e lacunas `[ABERTO]`; `domain` e `roadmap` exigem a etapa anterior `Aprovado` (escape via `--force` para protótipo/spike).

> **Exemplos completos (branch `examples`):** [Web / Backend — `mini-api-cupons`](https://github.com/Rafaelp122/solo-spec-kit/tree/examples/docs/examples/mini-api-cupons) · [Dados / BI — `mini-pedidos`](https://github.com/Rafaelp122/solo-spec-kit/tree/examples/extras/data/example-mini-pedidos).

## Fluxo das 6 Etapas

```mermaid
flowchart LR
    subgraph V1["Uma vez por iniciativa (1 etapa por turno)"]
        E1["1. Visão\njust new vision"] -->|"Aprovado"| E2["2. Domínio e RNFs\njust new domain"]
        E2 -->|"Aprovado"| E3["3. Recorte\njust new roadmap"]
    end
    subgraph V2["Sob demanda por fatia / mudança / bug"]
        E4["4. Spec / DMN / Bug\nIssue ou just new spec"] --> E5["5. Decisões\njust new adr (3 meses)"]
        E5 --> E6["6. Verificação Viva\nTestes + just check"]
        E6 -. "próxima entrega" .-> E4
    end
    E3 --> E4
```

## Como Começar

Clique em **"Use this template"** no GitHub (para repo existente, siga [`PLAYBOOK.md`](./PLAYBOOK.md#adoção-em-projeto-existente-brownfield)) e rode `just` para ver todos os comandos por categoria:

```bash
just                  # ajuda completa por categoria (subcomandos e flags)
just new vision       # inicia Etapa 1 (docs/01-VISION.md) — pare e revise antes de avançar
just status           # resume etapas, ADRs, P-XX, [ABERTO] e contratos de dados
just check            # valida apenas o que já existe
```

*(Sem `just`, troque `just <cmd>` por `python3 scripts/solo_kit.py <cmd>`. Opcional no GitHub: crie labels `slice` e `spike` com `gh label create`.)*

## Mapa do Repositório

| Caminho | Uso |
| --- | --- |
| [`AGENTS.md`](./AGENTS.md) | Regras curtas (~1 tela) com *hard stop* para Antigravity, Codex, Gemini CLI, Cursor, Copilot CLI e Claude Code |
| [`.agents/skills/solo-spec-kit/`](./.agents/skills/solo-spec-kit/SKILL.md) | Skill única com `references/` sob demanda e `templates/` em branco |
| [`PLAYBOOK.md`](./PLAYBOOK.md) | Calibração, *Brownfield*, pós-v1 e referências essenciais (sobrevive após trocar o `README.md`) |
| [`checklists/quality-gates.md`](./checklists/quality-gates.md) | Guia binário dos Gates 1–6, EARS, regras de redação e INVEST |
| [`.github/`](./.github/ISSUE_TEMPLATE/vertical-slice.yml) | Issue Forms (`vertical-slice`, `spike`, `bug`), PR Template (Gate 6) e CI mínimo |
| [`scripts/`](./scripts/solo_kit.py) | `solo_kit.py` + `test_solo_kit.py` (`just kit-test`; `tests/` fica livre para o app) |

## Fora do Escopo e Licença

Não inclui rituais de equipe, múltiplas personas de IA, boilerplates de frameworks, padrões táticos de DDD nem pipelines complexas de CI/CD. Licença [MIT](./LICENSE).
