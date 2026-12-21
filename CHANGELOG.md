# Changelog

Todas as mudanças relevantes do `solo-spec-kit` são registradas aqui.

## v0.3 — Núcleo único anti-burocracia + `extras/` (2026-12-21)

### Mudanças incompatíveis (*Breaking Changes*)
- Removidos os comandos destrutivos de poda via regex (`init-proto`, `init-product`, `init-data`). Em vez de apagar arquivos após copiar o template, a raiz traz um núcleo único e enxuto e os módulos nichados ficam em `extras/` (ativação aditiva via `just add-data`, `just add-discovery` e `just add-dmn`).

### Adicionado
- Exemplo Web/Backend ponta a ponta em `docs/examples/mini-api-cupons/` (incluindo *delta spec*, contrato OpenAPI v3.1 mínimo e `unittest`).
- Formulário [`.github/ISSUE_TEMPLATE/bug.yml`](./.github/ISSUE_TEMPLATE/bug.yml) e bloco opcional de **Mudança / Delta** em [`docs/specs/_template-feature.md`](./docs/specs/_template-feature.md) (inspirado no `OpenSpec`).
- Governança pública: `LICENSE` (MIT), `CONTRIBUTING.md`, `CHANGELOG.md` e CI mínimo (`.github/workflows/check.yml`).
- Suíte de testes automatizados em `stdlib` pura (`tests/test_solo_kit.py`, rodando via `just test` ou `python3 -m unittest discover -s tests -v`).
- Validador da Wiki separado em `.github/scripts/check_wiki.py` (fora do script copiado para projetos de usuários).

### Corrigido e Simplificado
- `scripts/solo_kit.py` reescrito em **stdlib pura** (zero dependência de `PyYAML`, reduzido de 818 para 450 linhas, −45%).
- Corrigido suporte a blocos cercados por `~~~` em `strip_non_prose` e âncoras de headings duplicados (`#titulo-1`) em `collect_anchors`.
- `e/ou` virou erro em `docs/specs/`, `docs/01-VISION.md` e `docs/02-GLOSSARY.md` e aviso (`WARN`) na prosa geral (bloqueável com `--strict-prose`).
- Checagem `ODCS v3.2.0` passou a ser transparente sem `PyYAML` (detecta traps comuns e delega schema completo ao `datacontract lint` quando instalado).
- Exemplo `mini-pedidos` movido para `extras/data/example-mini-pedidos/` com correções (`import pytest`, testes de valor negativo/ID vazio, remoção de termo vago `"rápida"` e sintaxe `schema[].properties[].quality[]`).
- `README.md`, `AGENTS.md`, `PLAYBOOK.md` (~65 L) e `checklists/quality-gates.md` enxugados (nota precisa sobre `MADR v4.0.0`, `CLAUDE.md`/`.claude/skills/` e leitura proporcional em bugfixes).

## v0.2 — Automação `solo_kit.py`, Issue Forms e Runbook
- Adicionado `scripts/solo_kit.py`, Issue Forms YAML, Runbook mínimo, skill única `solo-spec-kit`, referência `guardrails.md` e templates `ODCS v3.2.0`.

## v0.1 — Estrutura inicial
- Estrutura base *Docs-as-Code* em PT-BR com 6 etapas e Wiki externa.
