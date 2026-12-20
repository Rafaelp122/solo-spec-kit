---
name: solo-init
description: >-
  Use when initializing a new project from solo-spec-kit, choosing a rigor level
  (Nível 1, 2, or 3), filling AGENTS.md or initial docs (VISION, GLOSSARY, ROADMAP,
  ARCHITECTURE), or running just init-proto/init-product/init-data.
---

# `solo-init` — Setup e Enquadramento Inicial

Princípio: **teto pré-código rígido** (30–60 min no Nível 1; 1 fim de semana no Nível 2; 1–2 dias intercalados no Nível 3). Não transforme o início do projeto em burocracia.

## Passo a passo

1. **Identifique o perfil** (pergunte se não estiver claro):
   - **Nível 1 — Protótipo / Spike:** ferramenta pessoal, experimento ou validação rápida.
   - **Nível 2 — Produto Solo / Portfólio:** SaaS, app web/backend contínuo ou portfólio.
   - **Nível 3 — Cliente Externo ou Dados / ETL:** freelance, automação para negócio, DW ou BI.
   - Pergunte também se há **cliente externo** (se sim, Gates 1, 4 e 6 exigem aceite explícito).
2. **Prepare o perfil pelo `justfile`** (peça confirmação antes, pois `init-proto` e `init-product` apagam arquivos em `docs/`):
   - Nível 1: `just init-proto`
   - Nível 2: `just init-product`
   - Nível 3: `just init-data`
   - Mantenha o [justfile](../../../justfile) e `.agents/skills/` intactos. Sem `just`, siga o fallback manual do [README.md](../../../README.md).
3. **Atualize [AGENTS.md](../../../AGENTS.md)** preenchendo nome, perfil ativo, cliente externo, stack e comandos.
4. **Conduza rodadas curtas de perguntas** (máx. 3–4 por vez) para preencher apenas os templates do nível ativo:
   - Sempre: [docs/01-VISION.md](../../../docs/01-VISION.md) (dor real, 1–3 métricas com baseline, É/Não É/Faz/Não Faz, **Non-Goals** e restrições reais).
   - Níveis 2 e 3: [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md) (10–20 termos), [docs/03-ROADMAP.md](../../../docs/03-ROADMAP.md) (espinha dorsal + MVP + SPIDR + Icebox) e [docs/04-ARCHITECTURE.md](../../../docs/04-ARCHITECTURE.md) (Mermaid + fronteiras + RNFs `Estímulo → Métrica`).
   - Nível 3: aponte [docs/discovery/interview-script.md](../../../docs/discovery/interview-script.md) para entrevistas; para dados/BI, use `solo-data-contract`.
5. **Valide os portões** em [checklists/quality-gates.md](../../../checklists/quality-gates.md) (Gate 1 no Nível 1; Gates 1–3 nos Níveis 2 e 3).

## Erros comuns

- Executar `just init-proto` ou `init-product` sem avisar quais pastas de `docs/` serão apagadas.
- Deixar `Non-Goals` vazio (empurra *scope creep* para o código).
- Escrever RNFs de "milhões de usuários" em vez de custo, LGPD, backup (`RPO`/`RTO`) e manutenção real.
- Duplicar teoria do [PLAYBOOK.md](../../../PLAYBOOK.md) dentro dos templates.
