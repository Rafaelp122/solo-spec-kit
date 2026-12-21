# Especificação *Just-in-Time*, *Delta* e DMN (`spec`)

Princípio: especifique **apenas a fatia que vai codificar agora**. Zero texto vago, zero passos de tela e zero perguntas bloqueantes ignoradas.

## Escolha do formato

| Situação | Como criar | Template |
| --- | --- | --- |
| Fluxo simples que cabe na Issue | Direto em `vertical-slice.yml` | — |
| Fluxo não trivial ou mudança em feature existente (*delta*) | `just new-spec "Nome"` | [docs/specs/_template-feature.md](../../../../docs/specs/_template-feature.md) |
| Lógica combinatória densa (preço, imposto, elegibilidade, comissão) | `just add-dmn` (1×) + `just new-dmn "Política"` | `extras/dmn/_template-rules-dmn.md` |

## Passo a passo

1. **Alinhe termos:** confira [docs/02-GLOSSARY.md](../../../../docs/02-GLOSSARY.md) e marque termos novos ou alterados para atualização no mesmo commit.
2. **Para `feature` / *delta*:**
   - Redija 1 obrigação atômica por linha usando os **padrões EARS** e respeitando as regras de escrita (lista única de palavras vagas e `e/ou` em [checklists/quality-gates.md](../../../../checklists/quality-gates.md)).
   - Escreva exemplos concretos em **Gherkin PT-BR** (caminho feliz + borda/falha), descrevendo comportamento de negócio, nunca cliques ou telas.
   - Se estiver **alterando feature já entregue**, preencha o bloco opcional **`## Mudança / Delta`** (*comportamento anterior → novo → compatibilidade/migração*, inspirado no `OpenSpec`), sem reescrever toda a história antiga.
   - Liste dúvidas sem resposta em **Perguntas em Aberto**. Se houver bloqueio, **não** libere para código.
   - Preencha **Contrato de Interface** (HTTP/OpenAPI, flags/exit codes CLI, assinatura pública de lib ou STTM/ODCS se `docs/data/` estiver ativo).
3. **Para `rules-dmn` (após `just add-dmn`):**
   - Escreva regras declarativas curtas (`BR-001`), monte a tabela com `Hit Policy: Unique` ou `Priority` (**prefira `Priority` a `First`**), preencha `EX-01` e casos de teste mínimos.
4. **Gate 4 e verificação:** valide em [checklists/quality-gates.md](../../../../checklists/quality-gates.md) (aceite do cliente se externo) e rode `just check`.

## Erros comuns

- Aceitar adjetivos vagos ou `e/ou` em vez de quebrar em regras numéricas/testáveis.
- Escrever Gherkin acoplado a tela (*"Quando clico no botão salvar"*).
- Reescrever specs antigas inteiras em vez de registrar o *delta* da mudança.
- Deixar lacuna ou sobreposição implícita em tabela DMN (sem `EX-01` ou usando `First`).
