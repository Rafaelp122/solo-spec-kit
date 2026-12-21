---
name: solo-adr
description: >-
  Use when making, documenting, reviewing, or superseding architectural decisions
  (ADRs, decisões arquiteturais, MADR, regra dos 3 meses, comparing database/auth/
  hosting/integration trade-offs).
---

# `solo-adr` — Decisões Arquiteturais

Princípio: **só crie um ADR se passar na regra dos "3 meses"**. Decisões aceitas são imutáveis (*append-only*).

## Filtro obrigatório (Regra dos "3 Meses")

Antes de criar qualquer arquivo, pergunte:

> **Daqui a 90 dias, será necessário lembrar por que esta opção foi escolhida e as outras descartadas?**

- **Não** (ex.: cor de botão, renomear variável, troca trivial reversível em minutos): **recuse criar ADR** e oriente apenas implementar.
- **Sim** (ex.: banco de dados, autenticação, multi-tenancy, cobrança, fila/arquitetura, fronteira entre módulos): siga o passo a passo abaixo.

## Passo a passo

1. **Verifique se `docs/adr/` existe** (se foi removido em perfil Nível 1 por `just init-proto`, avise o usuário em vez de recriar sem pedir).
2. **Crie pelo `justfile`:** execute `just new-adr "Titulo curto"` (ou `python3 scripts/solo_kit.py new-adr "Titulo curto"`). O comando gera `docs/adr/NNNN-slug.md` a partir de [docs/adr/0000-template.md](../../../docs/adr/0000-template.md) com data atual, numeração sequencial e **já insere a linha em [docs/adr/README.md](../../../docs/adr/README.md)**.
3. **Preencha todos os blocos com objetividade:**
   - **Status:** `Proposed` (ou `Accepted` se já validado — atualize também a coluna Status em `docs/adr/README.md`).
   - **Contexto e Problema:** 2–3 frases sobre o problema e o que forçou a decisão agora.
   - **Motivadores (Decision Drivers):** ligue aos RNFs ou requisitos reais (ex.: `RNF-01` em [docs/04-ARCHITECTURE.md](../../../docs/04-ARCHITECTURE.md) ou [docs/01-VISION.md](../../../docs/01-VISION.md)) e preencha a coluna `Motivador` no índice `docs/adr/README.md`.
   - **Opções Consideradas:** **mínimo 2** opções reais com *trade-off* honesto.
   - **Decisão e Justificativa:** escolha explícita ligada aos motivadores.
   - **Consequências:** boas **e** ruins/custos assumidos.
   - **Como Verificar (Confirmation):** como confirmar no código, teste ou revisão que a decisão continua valendo.
4. **Para substituir um ADR antigo:** **nunca** apague nem reescreva um ADR `Accepted`. Mude apenas o status do antigo para `Superseded by NNNN` (no arquivo e no índice) e crie o novo ADR referenciando o anterior.
5. **Rode `just check`** para confirmar o índice de ADRs e os links.

## Erros comuns

- Abrir ADR para escolha trivial que falha na regra dos 3 meses.
- Listar só 1 opção ou omitir consequências negativas.
- Deixar **Motivadores** ou **Como Verificar** vazios (ou esquecer de trocar `_preencher_` na coluna `Motivador` de `docs/adr/README.md`).
- Editar um ADR `Accepted` em vez de criar um novo e marcar `Superseded`.
