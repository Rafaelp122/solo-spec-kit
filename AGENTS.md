# AGENTS.md

<!-- Instruções sempre ativas para agentes de IA (Antigravity, Codex, Gemini CLI, Cursor, Copilot CLI). -->
<!-- Após criar seu projeto com "Use this template", preencha o bloco abaixo (mantenha este arquivo em 1 tela). -->

## Contexto do Projeto

- **Nome:** `[preencher]`
- **Perfil ativo:** `[Nível 1 — Protótipo/Spike | Nível 2 — Produto Solo | Nível 3 — Cliente Externo ou Dados/BI]`
- **Cliente externo?** `[não | sim — Gates 1, 4 e 6 exigem aceite explícito]`
- **Stack principal:** `[ex.: Python / TypeScript / Postgres / dbt]`
- **Comandos principais:** `[ex.: teste, lint, build — preencher quando houver código]`

## Fonte da Verdade (Docs-as-Code)

Consulte os arquivos que existirem no perfil ativo antes de propor ou editar código:

- [README.md](./README.md) — visão geral e comandos iniciais
- [PLAYBOOK.md](./PLAYBOOK.md) — guia das 6 etapas, *Brownfield*, cola de comandos e referências
- [docs/01-VISION.md](./docs/01-VISION.md) — problema, métricas, É/Não É/Faz/Não Faz e **Non-Goals**
- [docs/02-GLOSSARY.md](./docs/02-GLOSSARY.md) — Linguagem Ubíqua (termos oficiais e sinônimos proibidos)
- [docs/03-ROADMAP.md](./docs/03-ROADMAP.md) — espinha dorsal, corte do MVP e Icebox *(status vive nas Issues)*
- [docs/04-ARCHITECTURE.md](./docs/04-ARCHITECTURE.md) — módulos, fronteiras, RNFs e Runbook mínimo
- [docs/adr/README.md](./docs/adr/README.md) — índice de decisões (regra dos 3 meses)
- [docs/specs/](./docs/specs/_template-feature.md) — specs *Just-in-Time* (6 padrões EARS + Gherkin) e [DMN](./docs/specs/_template-rules-dmn.md)
- [docs/data/](./docs/data/bus-matrix.md) — *(Nível 3 / BI)* Matriz Bus, KPIs, STTM e contrato `ODCS v3.2.0`
- [docs/discovery/interview-script.md](./docs/discovery/interview-script.md) — *(Nível 3)* roteiro de entrevista e observação
- [checklists/quality-gates.md](./checklists/quality-gates.md) — Gates 1–6, 6 padrões EARS, regras de redação e INVEST
- [.github/ISSUE_TEMPLATE/](./.github/ISSUE_TEMPLATE/vertical-slice.yml) — Issue Forms (`vertical-slice.yml`, `spike.yml`) e [PR Template](./.github/PULL_REQUEST_TEMPLATE.md)
- [justfile](./justfile) — prefira `just init-*`, `just new-adr`, `just new-spec`, `just new-dmn` e `just check`

## Regras Obrigatórias para Agentes

1. **Respeite `Non-Goals`:** se um pedido contrariar a seção *Fora da v1* em [docs/01-VISION.md](./docs/01-VISION.md), pare e peça confirmação antes de implementar.
2. **Use a Linguagem Ubíqua:** adote exatamente os termos de [docs/02-GLOSSARY.md](./docs/02-GLOSSARY.md) em código, Issues, specs e testes; não invente sinônimos.
3. **Sem termos vagos nem `e/ou`:** substitua *rápido, intuitivo, adequado, fácil, escalável* por números ou condições verificáveis; quebre `e/ou` em duas regras e nomeie o sujeito (evite *isso, ele, aquilo*).
4. **ADRs são *append-only*:** aplique a regra dos 3 meses antes de criar; nunca apague ou reescreva um ADR `Accepted` — marque como `Superseded by NNNN` e crie outro.
5. **Use o `justfile` / `scripts/solo_kit.py`:** prefira `just init-*`, `just new-adr "Titulo"`, `just new-spec "Nome"`, `just new-dmn "Politica"` e `just check` (sem `just`, rode `python3 scripts/solo_kit.py <subcomando>`).
6. **Docs vivas no mesmo commit:** ao mudar regra, termo, fronteira, deploy/backup ou decisão, atualize a documentação correspondente junto com o código e os testes; rode `just check`.
7. **Mantenha os Non-Goals do kit:** não adicione rituais ágeis de equipe nem padrões táticos de DDD sem pedido explícito do usuário.
8. **Tom didático quando pedido:** se o usuário disser que é novo no assunto ou perguntar um termo, explique em PT-BR simples (e indique a [Wiki](https://github.com/Rafaelp122/solo-spec-kit/wiki) quando útil).

## Guardrails de Arquitetura e Governança (do Projeto)

<!-- Preencha com 5–8 restrições binárias específicas deste projeto (ver references/guardrails.md). -->
<!-- Regra: se a IA violar 2x, transforme em check automático (linter, teste ou receita `just verify`), não em texto maior. -->

- **Fronteiras e contratos:** `[preencher — ex.: rotas não acessam SQL direto; DTOs explícitos na borda]`
- **Ações que exigem confirmação:** `[preencher — ex.: nova dependência, auth/permissões, DROP/TRUNCATE, mudança de deploy/custo]`
- **Dados sensíveis / segurança:** `[preencher — ex.: sem PII em logs ou fixtures; escopo de tenant obrigatório]`
- **Verificação obrigatória:** `[preencher — ex.: lint, typecheck, testes e just check]`

## Quando Usar a Skill `solo-spec-kit`

Para qualquer tarefa de gestão do projeto abaixo, carregue [`.agents/skills/solo-spec-kit/SKILL.md`](./.agents/skills/solo-spec-kit/SKILL.md) e leia **apenas** a referência do cenário correspondente:

| Cenário | Referência dentro da skill |
| --- | --- |
| Iniciar projeto do template, adotar em repo existente (*brownfield*), escolher nível ou preencher docs iniciais | [`init.md`](./.agents/skills/solo-spec-kit/references/init.md) |
| Customizar `AGENTS.md` com guardrails de arquitetura, fronteiras, segurança ou governança do projeto | [`guardrails.md`](./.agents/skills/solo-spec-kit/references/guardrails.md) |
| Criar, refinar ou quebrar GitHub Issues, fatias verticais ou spikes | [`issue.md`](./.agents/skills/solo-spec-kit/references/issue.md) |
| Especificar feature não trivial, regras de negócio, EARS, Gherkin ou tabela DMN | [`spec.md`](./.agents/skills/solo-spec-kit/references/spec.md) |
| Avaliar, criar ou substituir decisão arquitetural / ADR | [`adr.md`](./.agents/skills/solo-spec-kit/references/adr.md) |
| Modelar dados/BI, Matriz Bus, KPIs, STTM (CSV) ou contrato `ODCS v3.2.0` | [`data-contract.md`](./.agents/skills/solo-spec-kit/references/data-contract.md) |
| Finalizar fatia/PR/commit, checar Gate 6, testes e sincronia de docs (`just check`) | [`docs-sync.md`](./.agents/skills/solo-spec-kit/references/docs-sync.md) |
