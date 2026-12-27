# Setup e Enquadramento Inicial (`init`)

Princípio: **teto pré-código leve** (15–30 min para protótipo/CLI/spike; 1–3 h para produto web/backend; 1–2 dias intercalados se houver cliente externo e dados/BI).

## Passo a passo

1. **Verifique se o projeto é novo (*greenfield*) ou existente (*brownfield*):**
   - **Brownfield:** não sobrescreva o `README.md` existente. Copie apenas `AGENTS.md`, `.agents/skills/`, `scripts/solo_kit.py`, `justfile` (ou mescle receitas), `checklists/quality-gates.md` e `.github/{ISSUE_TEMPLATE,PULL_REQUEST_TEMPLATE.md}`; siga [PLAYBOOK.md](../../../../PLAYBOOK.md#adoção-em-projeto-existente-brownfield).
   - **Greenfield:** o núcleo na raiz já está pronto — **não** há script de poda destrutivo.
2. **Ative `extras/` apenas se precisar (cópia aditiva e segura):**
   - Dados / ETL / BI (`ODCS v3.2.0` + STTM + Bus Matrix): `just add-data` *(instala também `references/data-contract.md`)*.
   - Cliente ou usuários externos (roteiro de entrevista): `just add-discovery`.
   - Regras combinatórias densas (tabela DMN): `just add-dmn`.
   - Depois de escolher, rode `just clean-template` (dry-run) e `just clean-template --apply` para remover `extras/`, `docs/examples/`, `referencias/`, `CHANGELOG.md`, `CONTRIBUTING.md` e `.github/scripts/check_wiki.py` mantendo `just test` e `just check` verdes.
3. **Atualize [AGENTS.md](../../../../AGENTS.md)** preenchendo nome, cliente externo, stack, comandos e 5–8 guardrails seguindo [guardrails.md](./guardrails.md).
4. **Conduza 1–2 rodadas curtas de esclarecimento antes de preencher docs (máx. 3–4 perguntas por vez):**
   - Qual dor concreta (fato passado recente) este projeto resolve e quem sofre com ela?
   - O que fica explicitamente **fora da v1** (*Non-Goals*) e qual o teto de custo/tempo semanal?
   - Qual é a **premissa mais arriscada** que estamos assumindo sem prova? *(Se for crítica, sugira validar via `spike.yml` antes de codificar.)*
   - Há cliente externo (se sim, Gates 1, 4 e 6 exigem aceite explícito)?
5. **Preencha apenas o necessário para o estágio atual:**
   - Sempre: [docs/01-VISION.md](../../../../docs/01-VISION.md) (para protótipo/spike curto, pare em *Restrições Solo*).
   - Produto contínuo: [docs/02-GLOSSARY.md](../../../../docs/02-GLOSSARY.md), [docs/03-ROADMAP.md](../../../../docs/03-ROADMAP.md) e [docs/04-ARCHITECTURE.md](../../../../docs/04-ARCHITECTURE.md) (inclua *Operação e Runbook Mínimo* antes do primeiro deploy/release).
6. **Valide os portões** em [checklists/quality-gates.md](../../../../checklists/quality-gates.md) e rode `just check`.

## Erros comuns

- Deixar `Non-Goals` vazio (abre porta para *scope creep*).
- Escrever metas de "milhões de usuários" em vez de custo, segurança, backup/rollback e manutenção real.
- Ativar `extras/data/` ou `extras/dmn/` sem necessidade imediata.
