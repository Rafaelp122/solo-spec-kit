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

- [README.md](./README.md) — perfis de rigor e fluxo em 2 velocidades
- [PLAYBOOK.md](./PLAYBOOK.md) — critérios de parada e técnicas das 6 etapas
- [docs/01-VISION.md](./docs/01-VISION.md) — problema, métricas, É/Não É/Faz/Não Faz e **Non-Goals**
- [docs/02-GLOSSARY.md](./docs/02-GLOSSARY.md) — Linguagem Ubíqua (termos oficiais e sinônimos proibidos)
- [docs/03-ROADMAP.md](./docs/03-ROADMAP.md) — espinha dorsal, MVP (*Walking Skeleton*), SPIDR e Icebox
- [docs/04-ARCHITECTURE.md](./docs/04-ARCHITECTURE.md) — módulos, fronteiras e RNFs (`ISO/IEC 25010:2023` / Q42)
- [docs/adr/README.md](./docs/adr/README.md) — índice de decisões (`MADR v4.0.0`, regra dos 3 meses)
- [docs/specs/](./docs/specs/_template-feature.md) — specs *Just-in-Time* (EARS + Gherkin) e [DMN](./docs/specs/_template-rules-dmn.md)
- [docs/data/](./docs/data/bus-matrix.md) — *(Nível 3 / BI)* Matriz Bus, KPIs, STTM e contrato `ODCS v3.2.0`
- [docs/discovery/interview-script.md](./docs/discovery/interview-script.md) — *(Nível 3)* roteiro de entrevista/observação
- [checklists/quality-gates.md](./checklists/quality-gates.md) — Gates 1–6, 6 padrões EARS, INCOSE GtWR v4 e INVEST
- [justfile](./justfile) — prefira usar `just init-*`, `just new-adr "Titulo"` e `just new-spec "Nome"`

## Regras Obrigatórias para Agentes

1. **Respeite `Non-Goals`:** se um pedido contrariar a seção *Fora da v1* em [docs/01-VISION.md](./docs/01-VISION.md), pare e peça confirmação antes de implementar.
2. **Use a Linguagem Ubíqua:** adote exatamente os termos de [docs/02-GLOSSARY.md](./docs/02-GLOSSARY.md) em código, Issues, specs e testes; não invente sinônimos.
3. **Sem termos vagos nem `e/ou`:** substitua *rápido, intuitivo, adequado, fácil, escalável* por métricas (`Q42`) ou condições verificáveis (`EARS` + `INCOSE GtWR v4`).
4. **ADRs são *append-only*:** aplique a regra dos 3 meses antes de criar; nunca apague ou reescreva um ADR `Accepted` — marque como `Superseded` e crie outro.
5. **Use o `justfile`:** não recrie templates na mão quando existir receita correspondente em [justfile](./justfile) (se `just` não estiver instalado, copie o template manualmente).
6. **Docs vivas no mesmo commit:** ao mudar regra, termo, fronteira ou decisão, atualize a documentação correspondente junto com o código e os testes.
7. **Mantenha os Non-Goals do kit:** não adicione rituais ágeis de equipe nem padrões táticos de DDD sem pedido explícito do usuário.
8. **Tom didático quando pedido:** se o usuário disser que é novo no assunto ou perguntar um termo, explique em PT-BR simples (e indique a [Wiki](https://github.com/Rafaelp122/solo-spec-kit/wiki) quando útil).

## Roteamento de Skills (`.agents/skills/`)

Carregue a skill correspondente antes de executar tarefas de documentação, Issues ou decisões:

| Pedido do usuário | Skill |
| --- | --- |
| Iniciar projeto do template, escolher nível, preencher visão/glossário/roadmap/arquitetura | [`solo-init`](./.agents/skills/solo-init/SKILL.md) |
| Criar, refinar ou quebrar GitHub Issues, fatias verticais ou spikes | [`solo-issue`](./.agents/skills/solo-issue/SKILL.md) |
| Especificar feature não trivial, regras de negócio, EARS, Gherkin ou tabela DMN | [`solo-spec`](./.agents/skills/solo-spec/SKILL.md) |
| Avaliar, criar ou substituir decisão arquitetural / ADR (MADR v4.0.0) | [`solo-adr`](./.agents/skills/solo-adr/SKILL.md) |
| Modelar dados/BI, Matriz Bus, KPIs, STTM (CSV) ou contrato `ODCS v3.2.0` | [`solo-data-contract`](./.agents/skills/solo-data-contract/SKILL.md) |
| Finalizar fatia/PR/commit, checar Gate 6, RTM viva e sincronia de docs | [`solo-docs-sync`](./.agents/skills/solo-docs-sync/SKILL.md) |
