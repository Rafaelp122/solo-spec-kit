---
name: solo-init
description: >-
  Use when initializing a new project from solo-spec-kit, adopting it in an
  existing repo (brownfield), choosing a rigor level (Nível 1, 2, or 3), filling
  AGENTS.md or initial docs (VISION, GLOSSARY, ROADMAP, ARCHITECTURE), or
  running just init-proto/init-product/init-data.
---

# `solo-init` — Setup e Enquadramento Inicial

Princípio: **teto pré-código rígido** (30–60 min no Nível 1; 1 fim de semana no Nível 2; 1–2 dias intercalados no Nível 3). Não transforme o início do projeto em burocracia.

## Passo a passo

1. **Verifique se o projeto é novo ou existente (*brownfield*):**
   - **Se já houver código em andamento:** **não** rode `just init-*` nem sobrescreva `README.md`. Siga o roteiro incremental em [PLAYBOOK.md](../../../PLAYBOOK.md#adoção-em-projeto-existente-brownfield).
   - **Se for projeto novo:** siga os passos abaixo.
2. **Identifique o perfil** (pergunte se não estiver claro):
   - **Nível 1 — Protótipo / Spike** *(opcional)*: se for só validar uma ideia em 30 min, avise que um `README.md` curto basta; use Nível 1 se o usuário quiser `AGENTS.md`, Issue Forms e `just check`.
   - **Nível 2 — Produto Solo / Portfólio:** SaaS, app web/backend contínuo ou portfólio.
   - **Nível 3 — Cliente Externo ou Dados / ETL:** freelance, automação para negócio, DW ou BI.
   - Pergunte também se há **cliente externo** (se sim, Gates 1, 4 e 6 exigem aceite explícito).
3. **Simule e aplique o perfil pelo `justfile`:**
   - Rode primeiro com `--dry-run` (ex.: `just init-proto --dry-run`) e peça confirmação explicando que `init-*` poda arquivos/skills fora do perfil e substitui o `README.md` por um stub do projeto (os comandos e a teoria permanecem em `PLAYBOOK.md`).
   - O script trava automaticamente se houver alterações não commitadas em `docs/` (não use `--force` sem autorização explícita do usuário).
   - Sem `just`, use `python3 scripts/solo_kit.py init <proto|product|data> [--dry-run]`.
4. **Atualize [AGENTS.md](../../../AGENTS.md)** preenchendo nome, cliente externo, stack e comandos (o perfil ativo e os links já são ajustados pelo script).
5. **Conduza rodadas curtas de perguntas** (máx. 3–4 por vez) para preencher apenas os templates do nível ativo:
   - Sempre: [docs/01-VISION.md](../../../docs/01-VISION.md) (dor real, 1–3 métricas com situação atual, É/Não É/Faz/Não Faz, **Non-Goals** e restrições reais).
   - Níveis 2 e 3: [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md) (10–20 termos), [docs/03-ROADMAP.md](../../../docs/03-ROADMAP.md) (espinha dorsal, corte do MVP e Icebox — sem coluna de status) e [docs/04-ARCHITECTURE.md](../../../docs/04-ARCHITECTURE.md) (Mermaid, fronteiras, RNFs `Condição → Meta` e **Operação e Runbook Mínimo**).
   - Nível 3: aponte [docs/discovery/interview-script.md](../../../docs/discovery/interview-script.md) para entrevistas; para dados/BI, use `solo-data-contract`.
6. **Valide os portões** em [checklists/quality-gates.md](../../../checklists/quality-gates.md) (Gate 1 no Nível 1; Gates 1–3 nos Níveis 2 e 3) e rode `just check`.

## Erros comuns

- Rodar `just init-*` em repositório existente (*brownfield*) ou passar `--force` sem confirmação.
- Deixar `Non-Goals` vazio (empurra *scope creep* para o código).
- Escrever metas de "milhões de usuários" em vez de custo, LGPD, backup (`RPO`/`RTO`) e manutenção real.
- Esquecer de preencher *Operação e Runbook Mínimo* antes do primeiro deploy.
