# Fluxo Diário — Issues, Specs, ADRs e Fechamento (`workflow`)

Referência única do dia a dia (sem repetir os próprios templates YAML/Markdown nem `checklists/quality-gates.md`). Leia apenas a seção do cenário atual.

## Issues (`vertical-slice.yml`, `spike.yml`, `bug.yml`)

- Confira `Non-Goals` em `docs/01-VISION.md` e termos em `docs/02-GLOSSARY.md` (se existirem).
- **Anti-fatia horizontal:** nunca crie Issue só de camada técnica (*"criar tabela"*, *"fazer contratos"*, *"fazer endpoint"* sem fluxo observável) chamando de fatia vertical; se passar de 3 dias, quebre com **SPIDR** / **INVEST**.
- **Publicação via `gh`:** mostre título, labels e corpo completo e **peça confirmação** antes de rodar `gh issue create`.
- O status de execução vive exclusivamente nas Issues — nunca duplique em `docs/03-ROADMAP.md`.

## Specs *Just-in-Time*, *Delta* e DMN (`just new spec` / `just new dmn`)

- Especifique **apenas** a fatia que vai codificar agora (regras EARS + Gherkin PT-BR sem passos de tela; bloco **Mudança / Delta** para alterações pós-v1).
- **Bloqueio real:** se houver perguntas `P-XX` abertas na spec, abra um `spike.yml` e **não** feche contrato de implementação/CLI antes de respondê-las.
- **DMN:** use `Hit Policy: Unique` ou `Priority` (**prefira `Priority` a `First`**), preencha `EX-01` e cubra casos de borda nos testes.

## ADRs (`just new adr`)

- **Regra dos 3 meses:** *"daqui a 90 dias, vou precisar lembrar por que escolhi esta opção e descartei as outras?"* — se **não**, recuse criar ADR e apenas implemente.
- **Execução sequencial:** nunca dispare duas chamadas a `just new adr` em paralelo (ambas atualizam `docs/adr/README.md`).
- Passe `--status Proposed|Accepted|Rejected` e `--motivador "RNF-XX"` (grava no corpo e no índice).
- ***Append-only*:** nunca apague nem reescreva ADR `Accepted`; altere apenas o status para `Superseded by NNNN` (no arquivo e no índice) e crie o novo ADR.

## Fechamento / Gate 6

1. Revise `git status` e `git diff` (ou `git diff --staged`).
2. Confirme que os exemplos da Etapa 4 (ou regressão de bug, ou `example_in`/`example_out`) viraram testes verdes; rode `just kit-test` se mexer em `scripts/solo_kit.py`.
3. Sincronize apenas as docs afetadas no mesmo commit/PR (ver `.github/PULL_REQUEST_TEMPLATE.md`).
4. Rode `just status` e `just check`.
5. Se houver cliente externo, registre aprovação ou pendência de homologação (**UAT**) com os mesmos exemplos da Etapa 4.
