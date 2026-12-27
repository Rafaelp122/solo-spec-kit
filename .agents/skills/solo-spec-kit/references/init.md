# Setup e Enquadramento por Etapas (`init`)

Princípio: **uma etapa por turno com *hard stop*** — arquivos de etapas futuras **não existem** até a etapa anterior ser revisada e marcada como `Aprovado` pelo usuário. Teto pré-código leve: 15–30 min (protótipo/CLI/spike), 1–3 h (web/backend), 1–2 dias intercalados (cliente externo + dados/BI).

## Protocolo das 4 Paradas Obrigatórias

### Parada 1 — Visão (`just new vision`)

1. Verifique se é projeto novo (*greenfield*) ou existente (*brownfield*). Em *brownfield*, **não** sobrescreva o `README.md` existente; siga [PLAYBOOK.md](../../../../PLAYBOOK.md#adoção-em-projeto-existente-brownfield).
2. Conduza **1 rodada curta de perguntas (máx. 3–4)** antes de preencher:
   - Qual dor concreta (fato passado recente) este projeto resolve e quem sofre com ela?
   - Há cliente externo (se sim, Gates 1, 4 e 6 exigem aceite explícito)?
   - Qual é o critério mensurável de sucesso (e existe baseline real ou ainda não foi medido)?
   - O que fica explicitamente **fora da v1** (*Non-Goals*) e qual o teto de custo/tempo semanal?
3. Execute `just new vision` (cria **apenas** `docs/01-VISION.md`).
4. Preencha **somente o que o usuário confirmou** (foco no problema, **nunca** em stack/solução). Marque o que faltar como `[ABERTO]`.
5. Se houver cliente externo ou necessidade de entrevista, sugira `just new discovery` *(opcional)*.
6. Apresente os itens do Gate 1 ([checklists/quality-gates.md](../../../../checklists/quality-gates.md#gate-1--enquadramento)) e **PARE**. Aguarde aprovação explícita antes de mudar `Status` para `Aprovado` ou criar a Etapa 2.

*(Para protótipo/CLI descartável ou spike curto, o usuário pode parar na Parada 1 e ir direto para `spike.yml` ou `just new spec`.)*

### Parada 2 — Domínio e Arquitetura (`just new domain`)

1. Só execute após `docs/01-VISION.md` estar com `- **Status:** \`Aprovado\`` (nunca passe `--force` sem autorização explícita do usuário).
2. Antes de travar módulos e termos, sugira um **mini esboço visual** (EventStorming ou Domain Storytelling solo, no papel ou Excalidraw) para expor eventos, exceções e colisões semânticas.
3. Pergunte sobre fronteiras externas, colisões de nomes e RNFs reais de sobrevivência (custo, segurança, confiabilidade, desempenho, manutenção).
4. Execute `just new domain` (cria `docs/02-GLOSSARY.md` e `docs/04-ARCHITECTURE.md`).
5. Preencha apenas o que foi confirmado (`[ABERTO]` para o resto) e atualize [AGENTS.md](../../../../AGENTS.md) com nome, stack, comandos e 5–8 guardrails seguindo [guardrails.md](./guardrails.md).
6. Se o projeto for de Dados/BI, mencione `just new data` (e `just new contract "<tabela>"` **somente após profiling real**).
7. Apresente os itens do Gate 2 e **PARE**. Aguarde aprovação explícita antes de marcar `Aprovado` nos dois arquivos.

### Parada 3 — Recorte (`just new roadmap`)

1. Só execute após `docs/02-GLOSSARY.md` e `docs/04-ARCHITECTURE.md` estarem `Aprovado` (nunca use `--force` sem autorização).
2. Execute `just new roadmap` (cria `docs/03-ROADMAP.md`).
3. Monte espinha dorsal, linha de corte do MVP e Icebox. **Atenção:** Spike técnico e criação de contratos/documentos **não** são fatias verticais — separe-os como `spike.yml` ou pré-requisito da fatia ponta a ponta.
4. Apresente os itens do Gate 3 e **PARE**. Aguarde aprovação explícita.

### Parada 4 — Primeira Fatia ou Spike

- Se houver premissa arriscada ou perguntas bloqueantes (`P-XX`), abra primeiro um `spike.yml` **antes** de detalhar specs ou ADRs de implementação.
- Para fatia vertical de 1–3 dias, abra `vertical-slice.yml` (ou crie `just new spec "Nome"` se a regra não couber na Issue).
- Rode `just status` e `just check` ao encerrar cada parada.

## Proibições explícitas

- **Proibido** encadear `just new vision && just new domain && just new roadmap` (ou criar spec/ADR) no mesmo turno sem pedido explícito do usuário.
- **Proibido** inventar baseline, meta numérica, público-alvo, *Non-Goals* ou termos de domínio para "não deixar vazio".
- **Proibido** usar `--force` para burlar portão de etapa sem consentimento explícito.
- **Proibido** detalhar spec de implementação/CLI ou contrato final de dados antes de concluir o spike de perguntas bloqueantes (`P-XX`).
