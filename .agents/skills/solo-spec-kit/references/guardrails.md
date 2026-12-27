# Guardrails de Arquitetura e Governança (`guardrails`)

Princípio: o **`AGENTS.md` é um índice de restrições curtas (50–80 linhas), não um manual**. Guardrail que só existe em texto vira sugestão; guardrail que também quebra um comando (`just check`, linter ou teste) vira garantia real.

## Passo a passo ao iniciar ou adaptar um projeto

1. **Faça no máximo 3–4 perguntas curtas** para extrair só o que muda o código:
   - Quais são as **fronteiras proibidas** entre camadas/módulos (ex.: HTTP não chama SQL direto; domínio não importa framework)?
   - Quais **ações exigem confirmação explícita** (ex.: nova dependência, auth/permissões, `DROP`/`TRUNCATE`, deploy/custo cloud)?
   - Há **dados sensíveis / LGPD** ou restrição de contrato (ex.: DTO obrigatório na borda, STTM/ODCS antes de alterar coluna)?
   - Quais **comandos de verificação** precisam passar antes de concluir uma tarefa (lint, typecheck, testes, `just check`)?
2. **Distribua cada regra no lugar certo (para não inchar o `AGENTS.md`):**

| Tipo de regra / informação | Onde colocar |
| --- | --- |
| Restrição binária sempre ativa (*"nunca X"*, *"confirme antes de Y"*) | [AGENTS.md](../../../../AGENTS.md) (máx. 5–8 linhas) |
| Diagrama de módulos, fronteiras, RNFs e Runbook mínimo | `docs/04-ARCHITECTURE.md` |
| Porquê e *trade-off* de uma escolha cara | `docs/adr/NNNN-*.md` (apenas cite o ID no `AGENTS.md`) |
| Regra de negócio de uma fatia ou tabela | `docs/specs/` ou `docs/data/` |
| Padrões extensos de uma stack/framework específico | Nova skill em `.agents/skills/<stack>/` |
| Estilo, tipagem, imports e validação de contrato | Linter / teste / `just verify` |

3. **Preencha a seção `## Guardrails de Arquitetura e Governança` em [AGENTS.md](../../../../AGENTS.md)** adaptando um dos modelos abaixo (apague o que não se aplicar).
4. **Transforme em trava executável no `justfile`:** mantenha `just check` para as docs do kit e, quando houver código, adicione uma receita `verify` combinando checks da stack + `just check` (ex.: `ruff check && mypy . && pytest && just check`).

## Modelos prontos para adaptar

### Backend / API (ex.: Python + Postgres)

```markdown
- **Fronteiras:** camada HTTP não acessa ORM/SQL direto; lógica de negócio fica nos serviços/domínio (ver `docs/04-ARCHITECTURE.md`).
- **Contratos na borda:** entradas e saídas usam schemas/DTOs tipados; não retorne `dict` solto nem modelo de banco direto.
- **Banco e migrations:** nunca edite migration já aplicada; nunca monte SQL por concatenação ou interpolação de string.
- **Segurança / LGPD:** toda query de recurso de usuário/tenant filtra pelo escopo autenticado; nunca logue token, senha, CPF ou e-mail.
- **Confirmação obrigatória:** adicionar dependência nova, alterar auth/permissões, rodar comando destrutivo (`DROP`, `TRUNCATE`, `DELETE` amplo) ou mudar infra/deploy.
- **Verificação:** antes de concluir, rode `<lint>`, `<typecheck>`, `<testes>` e `just check`.
```

### CLI / Biblioteca / SDK

```markdown
- **API pública estável:** não altere flags, exit codes, assinaturas públicas ou formato de saída sem atualizar docs/testes e sinalizar *breaking change* (SemVer).
- **Saída limpa:** resultados vão para `stdout`, erros e avisos para `stderr`, retornando códigos de saída explícitos (0 = ok, ≠ 0 = erro).
- **Zero dependências desnecessárias:** prefira `stdlib` no núcleo; confirme antes de adicionar dependência nova.
- **Segurança:** nunca leia/grave segredos em logs ou mensagens de erro; valide entradas de caminho/arquivo para evitar sobrescrita acidental.
- **Verificação:** rode `<lint>`, `<typecheck>`, `<testes>` (incluindo `--help` / smoke test) e `just check`.
```

### Dados / ETL / BI (`docs/data/` ativo via `just new data`)

```markdown
- **Destino primeiro:** nenhuma coluna nova entra no pipeline sem constar em `docs/data/sttm-<slug>.csv` e em `docs/data/contracts/<slug>.odcs.yaml`.
- **Contratos versionados:** renomear/remover coluna ou mudar grão/tipo exige bump de versão no contrato e confirmação explícita.
- **Idempotência:** toda carga deve poder ser reexecutada sem duplicar linhas (grão declarado em `docs/data/bus-matrix.md`).
- **Dados sensíveis:** proibido commitar CSV, dump ou amostra real com dados pessoais; testes usam dados sintéticos.
- **Confirmação obrigatória:** sobrescrever/dropar tabela em produção, alterar janela/SLA de carga ou criar custo recorrente novo em cloud.
- **Verificação:** rode os testes de transformação, `just check --strict-odcs` (se `datacontract` CLI existir) e confira `example_in`/`example_out`.
```

## Manutenção e o que evitar

- **Violou 2 vezes?** Não escreva um parágrafo maior no `AGENTS.md` — transforme a regra em check automático (linter, teste de importação ou teste de contrato).
- **Evite:** copiar regras de formatação que o linter já impõe, frases vagas (*"código limpo e escalável"*), segredos/URLs privadas ou repetir instruções que já vivem na skill `solo-spec-kit`.
