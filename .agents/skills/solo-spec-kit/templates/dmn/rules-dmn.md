# Regras de Decisão — [Nome da Política]

- **Status:** `Rascunho` <!-- Mude para `Aprovado` após revisão humana do Gate 4. -->

<!-- Para lógica combinatória densa (preço, imposto, elegibilidade, comissão, alçadas). Criado via `just new dmn "Nome da Política"`. -->

## Escopo e Contexto

<!-- Qual decisão de negócio esta tabela governa e quem valida alterações (cliente/domínio)? -->

- **Contexto / Módulo:** `[ABERTO]`
- **Fonte legal / comercial (se houver):**
- **Glossário:** `docs/02-GLOSSARY.md`

## Regras Declarativas

<!-- Frases curtas e independentes de tela (BR-XXX). Evite passos procedurais. -->

- **BR-001:** Um `<objeto>` deve sempre `<obrigação>` quando `<condição>`.
- **BR-002:** Um `<objeto>` não pode `<proibição>` se `<condição>`.
- **BR-003:**

## Tabela de Decisão (DMN)

<!-- Hit Policy: Unique (sem sobreposição) ou Priority (prefira Priority a First em conflitos). -->

- **Hit Policy:** `Unique` <!-- Unique | Priority (ordem explícita abaixo) -->
- **Regra de completude:** todas as combinações válidas devem cair em uma linha ou na exceção.

| # | Entrada 1 (`tipo`) | Entrada 2 (`tipo`) | Entrada 3 (`tipo`) | Saída 1 (`resultado`) | Regra / Ref. |
| --- | --- | --- | --- | --- | --- |
| 1 | `...` | `...` | `...` | `...` | `BR-001` |
| 2 | `...` | `...` | `...` | `...` | `BR-002` |
| 3 | _demais casos_ | `*` | `*` | `rejeitar / fallback` | `EX-01` |

## Caminho de Violação / Exceção

<!-- Especifique exatamente o que acontece quando uma regra é violada ou nenhuma linha casa. -->

| ID | Condição de Violação | Ação / Código de Erro | Mensagem / Log Esperado |
| --- | --- | --- | --- |
| `EX-01` | Nenhuma condição válida satisfeita | | |

## Casos de Teste Mínimos

<!-- Transforme cada linha crítica em teste automatizado (Gate 6). -->

- [ ] Linha 1 (caminho principal)
- [ ] Linha 2 (fronteira/limite)
- [ ] `EX-01` (violação/exceção)
