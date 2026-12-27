# AGENTS.md

<!-- Instruções sempre ativas para agentes de IA (Antigravity, Codex, Gemini CLI, Cursor, Copilot CLI e Claude Code). -->
<!-- Mantenha este arquivo em ~1 tela. Substitua os campos de contexto ao iniciar seu projeto. -->

## Contexto do Projeto

- **Nome:** `[ABERTO]`
- **Cliente externo?** `[ABERTO — não | sim (Gates 1, 4 e 6 exigem aceite explícito)]`
- **Stack principal:** `[ABERTO]`
- **Comandos principais:** `just status`, `just check` *(adicione testes/lint do app aqui quando houver código)*

## Fonte da Verdade (Docs-as-Code sob demanda)

Os documentos em `docs/` **não nascem prontos** — são criados um por vez com `just new <artefato>`. Antes de implementar feature nova, mudar regra de negócio ou decisão arquitetural, leia apenas os arquivos relevantes que já existirem *(não leia tudo em bugfix trivial; se `docs/data/bus-matrix.md` existir, consulte-o antes de alterar KPI ou grão)*:

- [README.md](./README.md) — visão geral e comandos iniciais
- [PLAYBOOK.md](./PLAYBOOK.md) — guia enxuto das 6 etapas, *Brownfield* e cola de comandos
- `docs/01-VISION.md` — problema, métricas e **Non-Goals** (`just new vision`)
- `docs/02-GLOSSARY.md` + `docs/04-ARCHITECTURE.md` — Linguagem Ubíqua, fronteiras, RNFs e Runbook (`just new domain`)
- `docs/03-ROADMAP.md` — espinha dorsal, corte do MVP e Icebox (`just new roadmap`; status vive nas Issues)
- `docs/adr/README.md` — índice de decisões (`just new adr "Título"`, regra dos 3 meses)
- `docs/specs/` — specs *Just-in-Time* e DMN (`just new spec "Nome"` / `just new dmn "Política"`)
- `docs/data/` — Matriz Bus, STTM e contratos `ODCS v3.2.0` (`just new data` / `just new contract "Tabela"`)
- [checklists/quality-gates.md](./checklists/quality-gates.md) — guia de consulta dos Gates 1–6, EARS, redação e INVEST
- [.github/ISSUE_TEMPLATE/](./.github/ISSUE_TEMPLATE/vertical-slice.yml) — `vertical-slice.yml`, `spike.yml`, `bug.yml` e [PR Template](./.github/PULL_REQUEST_TEMPLATE.md)

## Regras Obrigatórias para Agentes

1. **Uma etapa por turno (*hard stop*):** ao iniciar um projeto, execute **apenas** a etapa atual (`just new vision` → **pare** → aguarde aceite explícito → `just new domain` → **pare** → `just new roadmap` → **pare**). Nunca encadeie múltiplos `just new` no mesmo turno sem pedido explícito.
2. **Zero invenção:** nunca invente dores, baselines, métricas, públicos, *Non-Goals*, termos ou metas numéricas. Marque lacunas como `[ABERTO]` e pergunte ao usuário.
3. **Respeite travas e `Non-Goals`:** nunca passe `--force` em `just new` para pular etapa sem consentimento explícito; se um pedido contrariar *Fora da v1* em `docs/01-VISION.md`, pare e confirme.
4. **Use a Linguagem Ubíqua e escrita verificável:** adote os termos de `docs/02-GLOSSARY.md` sem sinônimos; evite termos vagos, quebre `e/ou` em duas regras e nomeie o sujeito ([checklists/quality-gates.md](./checklists/quality-gates.md)).
5. **ADRs são *append-only*:** aplique a regra dos 3 meses; nunca apague ou reescreva ADR `Accepted` — marque `Superseded by NNNN` e crie outro.
6. **Docs vivas no mesmo commit:** prefira `just new`, `just status` e `just check` (sem `just`, use `python3 scripts/solo_kit.py <subcomando>`). Ao mudar regra, termo, fronteira, env var, deploy/backup ou decisão, atualize a doc correspondente junto com código e testes.
7. **Anti-burocracia:** não adicione rituais de equipe, múltiplas personas ou padrões táticos de DDD sem pedido explícito.

## Guardrails de Arquitetura e Governança (do Projeto)

<!-- Preencha com 5–8 restrições binárias deste projeto (ver references/guardrails.md). -->
<!-- Violou 2x? Transforme em check automático (linter, teste ou receita `just verify`). -->

- **Fronteiras e contratos:** `[ABERTO]`
- **Ações que exigem confirmação:** `[ABERTO]`
- **Dados sensíveis / segurança:** `[ABERTO]`
- **Verificação obrigatória:** `[ABERTO]`

## Quando Usar a Skill `solo-spec-kit`

Para iniciar projeto (4 paradas), customizar guardrails, criar Issues/specs/DMN/ADRs, contratos `ODCS v3.2.0` ou fechar PR (Gate 6), carregue [`.agents/skills/solo-spec-kit/SKILL.md`](./.agents/skills/solo-spec-kit/SKILL.md) — ela roteia para a referência única do cenário.
