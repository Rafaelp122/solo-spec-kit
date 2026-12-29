# Quality Gates e Regras de Redação

<!-- Guia de consulta binário (passa / não passa) — NÃO é formulário para marcar [x] neste arquivo a cada tarefa. -->
<!-- Fonte única das tabelas EARS, regras de redação e INVEST. Com cliente externo, Gates 1, 4 e 6 exigem aceite explícito. -->
<!-- Para protótipo ou spike curto, aplique apenas Gates 1, 4 (direto na Issue) e 6. -->

## Portões de Saída (Gates 1 a 6)

### Gate 1 — Enquadramento
- [ ] Problema, usuário-alvo e 1–3 critérios de sucesso mensuráveis estão em `docs/01-VISION.md` (sem detalhes prematuros de solução/stack).
- [ ] Há lista explícita de **Non-Goals**, restrições reais (custo, tempo/semana, prazo) e zero `[ABERTO]` bloqueante (`just check --strict-open`); `- **Status:** \`Aprovado\``. *(Validar com cliente, se houver.)*

### Gate 2 — Descoberta de Domínio
- [ ] Termos centrais e colisões semânticas registrados em `docs/02-GLOSSARY.md` (`Status: Aprovado`).
- [ ] Módulos internos e fronteiras externas desenhados em `docs/04-ARCHITECTURE.md` (`Status: Aprovado`).

### Gate 3 — Recorte e Fatiamento
- [ ] Espinha dorsal e linha de corte do MVP definidas em `docs/03-ROADMAP.md` (`Status: Aprovado`; status vivo nas Issues).
- [ ] Cada fatia do MVP atravessa ponta a ponta (1–3 dias) e passa no checklist **INVEST** abaixo (Spikes e contratos ficam separados).

### Gate 4 — Especificação e Contratos
- [ ] Fatia não trivial tem exemplos concretos (`Dado / Quando / Então`) na Issue ou em `docs/specs/`, sem passos de tela. *(Validar com cliente, se houver.)*
- [ ] Não restam perguntas bloqueantes (`P-XX`) abertas; contrato de entrada, saída e erro está explícito.
- [ ] *(Se `docs/data/` ativo via `just new data`)* STTM (`docs/data/sttm-<slug>.csv`) preenchido partindo do destino (`example_in` / `example_out`) e contrato `ODCS v3.2.0` (`docs/data/contracts/<slug>.odcs.yaml`) validado via `just check`.

### Gate 5 — Arquitetura e ADRs
- [ ] Metas de qualidade (RNFs) seguem formato *Condição → Meta verificável* em `docs/04-ARCHITECTURE.md`.
- [ ] Decisões caras de reverter (regra dos 3 meses) têm ADR em `docs/adr/` com *Motivadores* e *Como Verificar*.

### Gate 6 — Verificação e Docs Vivas
- [ ] Os exemplos da Etapa 4 (ou teste de regressão em bugs) viraram testes automatizados verdes. *(Homologar com cliente, se houver.)*
- [ ] `docs/02-GLOSSARY.md`, `docs/04-ARCHITECTURE.md` (incluindo Runbook mínimo, se afetado) e ADRs foram atualizados no mesmo commit da mudança.
- [ ] `just check --strict-open` passou sem erros (ou `just check`, se houver pendência não bloqueante documentada).

---

## Tabela de Bolso — 6 Padrões EARS

| Padrão | Estrutura | Uso |
| --- | --- | --- |
| **Ubiquitous** | O sistema deve `<ação>`. | Sempre verdadeiro |
| **Event-Driven** | **Quando** `<evento>`, o sistema deve `<ação>`. | Gatilho pontual |
| **State-Driven** | **Enquanto** `<estado>`, o sistema deve `<ação>`. | Condição contínua |
| **Optional Feature** | **Onde** `<recurso opcional>`, o sistema deve `<ação>`. | Variação/flag |
| **Unwanted Behaviour** | **Se** `<erro/condição>`, **então** o sistema deve `<ação>`. | Falha/exceção |
| **Complex** | **Enquanto** `<estado>`, **quando** `<evento>`, o sistema deve `<ação>`. | Combinação |

## Regras Rápidas de Redação *(fonte única)*

- **Evite termos vagos (substitua por número ou condição):** _rápido, intuitivo, adequado, fácil, simples, robusto, escalável, otimizado, conforme apropriado, vários_.
- **Uma obrigação por linha:** quebre regras compostas em frases atômicas.
- **Sem `e/ou`:** divida em duas regras separadas (`just check` falha em `docs/01-VISION.md`, `docs/02-GLOSSARY.md`, `docs/03-ROADMAP.md`, `docs/04-ARCHITECTURE.md`, `docs/data/bus-matrix.md` e `docs/specs/`, e avisa nos demais arquivos).
- **Sem pronomes indefinidos** (_isso, ele, aquilo_): nomeie o sujeito.
- Separe obrigação de justificativa (o porquê vai em comentário ou ADR).

## Checklist INVEST (para Fatias Verticais)

- [ ] **I**ndependent — entregável sem depender de outra fatia inacabada.
- [ ] **N**egotiable — foca no resultado, não em detalhe prematuro de tela/código.
- [ ] **V**aluable — gera comportamento observável para usuário ou validação de risco.
- [ ] **E**stimable — escopo compreendido o suficiente para prever esforço.
- [ ] **S**mall / Scalable — cabe em 1–3 dias (ou use **SPIDR** para fatiar).
- [ ] **T**estable — há exemplo objetivo para provar que funciona.
