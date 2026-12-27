# Exemplo Completo (Web / Backend) — Aplicação de Cupom (`mini-api-cupons`)

Este diretório mostra, em um mini-domínio clássico de API REST, como o `solo-spec-kit` conecta **visão → vocabulário → spec (+ *delta spec*) → teste automatizado → ADR → contrato OpenAPI** sem burocracia.

> **Outro domínio?** Veja o exemplo de Dados/BI em [`extras/data/example-mini-pedidos/`](../../../extras/data/example-mini-pedidos/README.md). Quando começar seu próprio projeto, use `just clean-template` (dry-run) e `just clean-template --apply`.

## Percurso do Exemplo

1. **Enquadramento (Visão):** [`01-vision-snippet.md`](./01-vision-snippet.md) — dor, 2 métricas com baseline/meta e 3 Non-Goals.
2. **Linguagem única (Glossário):** [`02-glossary-snippet.md`](./02-glossary-snippet.md) — 4 termos e 1 colisão semântica real (`Cupom`).
3. **Especificação + *Delta* + Teste:** [`spec-aplicar-cupom.md`](./spec-aplicar-cupom.md) — regras EARS, cenários Gherkin PT-BR, exemplo de *delta spec* pós-v1 e teste `unittest` equivalente.
4. **Decisão cara (ADR):** [`0001-rejeitar-cupom-expirado-no-checkout.md`](./0001-rejeitar-cupom-expirado-no-checkout.md) — por que rejeitar com HTTP `422` em vez de ignorar o cupom silenciosamente.
5. **Contrato de fronteira:** [`openapi-snippet.yaml`](./openapi-snippet.yaml) — contrato mínimo OpenAPI v3.1 para `POST /cupons/aplicar`.
