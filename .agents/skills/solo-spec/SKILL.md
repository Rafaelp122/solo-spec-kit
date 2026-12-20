---
name: solo-spec
description: >-
  Use when writing, reviewing, or refining feature specs, business rules, EARS
  statements, Gherkin scenarios, Example Mapping, DMN decision tables, or
  RuleSpeak invariants (especificação Just-in-Time, regras de negócio, critérios).
---

# `solo-spec` — Especificação *Just-in-Time* e Regras Densas

Princípio: especifique **apenas a fatia que vai codificar agora**. Zero prosa vaga, zero passos de tela (UI) e zero perguntas bloqueantes ignoradas.

## Escolha do template

Primeiro confirme se `docs/specs/` existe no projeto (se o perfil for Nível 1 e a pasta tiver sido removida por `just init-proto`, informe o usuário em vez de recriar sem pedir).

| Tipo de regra | Como criar | Template base |
| --- | --- | --- |
| Fluxo ou comportamento não trivial | `just new-spec "Nome da Feature"` | [docs/specs/_template-feature.md](../../../docs/specs/_template-feature.md) |
| Lógica combinatória densa (preço, imposto, elegibilidade, comissão, alçadas) | Copie o template manualmente | [docs/specs/_template-rules-dmn.md](../../../docs/specs/_template-rules-dmn.md) |

## Passo a passo

1. **Alinhe termos:** confira [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md) e marque termos novos/alterados para atualização no mesmo commit.
2. **Para `feature`:**
   - Redija regras atômicas nos **6 padrões EARS** (ver [checklists/quality-gates.md](../../../checklists/quality-gates.md)): *Ubiquitous, Event-Driven (Quando), State-Driven (Enquanto), Optional Feature (Onde), Unwanted Behaviour (Se... então), Complex*.
   - Aplique **INCOSE GtWR v4**: 1 obrigação por linha (**R1**), proíba `e/ou` (**R19** — quebre em 2 regras), evite pronomes indefinidos (**R24** — nomeie o sujeito) e elimine palavras vagas (*rápido, intuitivo, adequado, fácil, simples, robusto, escalável, otimizado, conforme apropriado, vários*).
   - Escreva exemplos concretos em **Gherkin PT-BR** (`# language: pt`, `Funcionalidade`, `Regra`, `Cenário`, `Dado`, `Quando`, `Então`) seguindo a **heurística "1922"** (descreva comportamento de negócio, nunca cliques/telas).
   - Liste dúvidas sem resposta em **Perguntas em Aberto (cartões vermelhos)**. Se houver bloqueio, **não** libere para código.
   - Preencha o **Contrato de Interface** (entrada, saída, erros e link OpenAPI/AsyncAPI/STTM).
3. **Para `rules-dmn`:**
   - Escreva invariantes declarativas curtas estilo *RuleSpeak* (`BR-001`, sem passos procedurais).
   - Monte a tabela de decisão definindo **Hit Policy**: `Unique` (sem sobreposição) ou `Priority` (**prefira `Priority` a `First`** em conflitos).
   - Preencha obrigatoriamente o **Caminho de Violação / Exceção (`EX-01`)** e casos mínimos de teste.
4. **Gate 4:** valide com [checklists/quality-gates.md](../../../checklists/quality-gates.md) (e lembre aceite do cliente se houver cliente externo).

## Erros comuns

- Aceitar adjetivos vagos ou `e/ou` em vez de quebrar em regras numéricas/testáveis.
- Escrever Gherkin acoplado a UI (*"Quando clico no botão salvar"*).
- Detalhar features de semanas futuras (*anti-Just-in-Time*).
- Deixar lacuna ou sobreposição implícita em tabela DMN (sem `EX-01` ou usando `First`).
