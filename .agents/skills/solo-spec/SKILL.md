---
name: solo-spec
description: >-
  Use when writing, reviewing, or refining feature specs, business rules, EARS
  statements, Gherkin scenarios, DMN decision tables, or declarative business
  rules (especificação Just-in-Time, regras de negócio, critérios).
---

# `solo-spec` — Especificação *Just-in-Time* e Regras Densas

Princípio: especifique **apenas a fatia que vai codificar agora**. Zero texto vago, zero passos de tela e zero perguntas bloqueantes ignoradas.

## Escolha do template

Primeiro confirme se `docs/specs/` existe no projeto (se o perfil for Nível 1 e a pasta tiver sido removida por `just init-proto`, informe o usuário em vez de recriar sem pedir).

| Tipo de regra | Como criar | Template base |
| --- | --- | --- |
| Fluxo ou comportamento não trivial | `just new-spec "Nome da Feature"` | [docs/specs/_template-feature.md](../../../docs/specs/_template-feature.md) |
| Lógica combinatória densa (preço, imposto, elegibilidade, comissão, alçadas) | `just new-dmn "Nome da Política"` | [docs/specs/_template-rules-dmn.md](../../../docs/specs/_template-rules-dmn.md) |

*(Sem `just`, use `python3 scripts/solo_kit.py new-spec ...` ou `new-dmn ...`.)*

## Passo a passo

1. **Alinhe termos:** confira [docs/02-GLOSSARY.md](../../../docs/02-GLOSSARY.md) e marque termos novos ou alterados para atualização no mesmo commit.
2. **Para `feature`:**
   - Redija regras atômicas nos **6 padrões EARS** (ver [checklists/quality-gates.md](../../../checklists/quality-gates.md)): *Ubiquitous (Sempre), Event-Driven (Quando), State-Driven (Enquanto), Optional Feature (Onde), Unwanted Behaviour (Se... então), Complex (Enquanto... quando)*.
   - Aplique as regras de redação: 1 obrigação por linha, proíba `e/ou` (quebre em 2 regras), evite pronomes indefinidos (*isso, ele, aquilo* — nomeie o sujeito) e elimine palavras vagas (*rápido, intuitivo, adequado, fácil, simples, robusto, escalável, otimizado, conforme apropriado, vários*).
   - Escreva exemplos concretos em **Gherkin PT-BR** (`# language: pt`, `Funcionalidade`, `Regra`, `Cenário`, `Dado`, `Quando`, `Então`) descrevendo comportamento de negócio, nunca cliques ou telas.
   - Liste dúvidas sem resposta em **Perguntas em Aberto**. Se houver bloqueio, **não** libere para código.
   - Preencha o **Contrato de Interface** (entrada, saída, erros e link OpenAPI/AsyncAPI/STTM).
3. **Para `rules-dmn`:**
   - Escreva regras declarativas curtas (`BR-001`, sem passos de código ou tela).
   - Monte a tabela de decisão definindo **Hit Policy**: `Unique` (sem sobreposição) ou `Priority` (**prefira `Priority` a `First`** em conflitos).
   - Preencha obrigatoriamente o **Caminho de Violação / Exceção (`EX-01`)** e casos mínimos de teste.
4. **Gate 4 e verificação:** valide com [checklists/quality-gates.md](../../../checklists/quality-gates.md) (lembre aceite do cliente se houver cliente externo) e rode `just check`.

## Erros comuns

- Aceitar adjetivos vagos ou `e/ou` em vez de quebrar em regras numéricas/testáveis.
- Escrever Gherkin acoplado a tela (*"Quando clico no botão salvar"*).
- Detalhar features de semanas futuras.
- Deixar lacuna ou sobreposição implícita em tabela DMN (sem `EX-01` ou usando `First`).
