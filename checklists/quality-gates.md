# Quality Gates e Regras de Redação

<!-- Checklists binários (passa / não passa). Com cliente externo, Gates 1, 4 e 6 exigem aceite explícito. -->

## Portões de Saída (Gates 1 a 6)

### Gate 1 — Enquadramento
- [ ] Problema, usuário-alvo e 1–3 critérios de sucesso mensuráveis estão em [`docs/01-VISION.md`](../docs/01-VISION.md).
- [ ] Há lista explícita de **Non-Goals** e restrições reais (custo, tempo/semana, prazo). *(Validar com cliente, se houver.)*

### Gate 2 — Descoberta de Domínio
- [ ] Termos centrais e colisões semânticas registrados em [`docs/02-GLOSSARY.md`](../docs/02-GLOSSARY.md).
- [ ] Módulos internos e fronteiras externas desenhados em [`docs/04-ARCHITECTURE.md`](../docs/04-ARCHITECTURE.md).

### Gate 3 — Recorte e Fatiamento
- [ ] Espinha dorsal + linha de corte do MVP definidas em [`docs/03-ROADMAP.md`](../docs/03-ROADMAP.md).
- [ ] Cada fatia do MVP atravessa ponta a ponta (1–3 dias) e passa no checklist **INVEST** abaixo.

### Gate 4 — Especificação e Contratos
- [ ] Fatia não trivial tem exemplos concretos (`Dado / Quando / Então`) sem passos de UI. *(Validar com cliente, se houver.)*
- [ ] Não restam perguntas bloqueantes abertas (cartões vermelhos); contrato de entrada/saída/erro está explícito.
- [ ] Se houver pipeline/BI: STTM preenchido partindo do destino (`Example In/Out`) e contrato ODCS v3.2.0 válido.

### Gate 5 — Arquitetura e ADRs
- [ ] RNFs de sobrevivência seguem formato *Estímulo → Métrica* (`ISO/IEC 25010:2023` / `Q42`).
- [ ] Decisões caras de reverter (regra dos 3 meses) têm ADR em `docs/adr/` com *Decision Drivers* e *Confirmation*.

### Gate 6 — Verificação e Docs Vivas
- [ ] Os exemplos da Etapa 4 viraram testes automatizados verdes (RTM viva). *(Homologar com cliente, se houver.)*
- [ ] `02-GLOSSARY.md`, `04-ARCHITECTURE.md` e ADRs foram atualizados no mesmo commit da mudança.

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

## Palavras Proibidas e Regras INCOSE GtWR v4

- **Evite termos vagos (substitua por número/condição):** _rápido, intuitivo, adequado, fácil, simples, robusto, escalável, otimizado, conforme apropriado, vários_.
- **R1:** sentença estruturada e atômica (1 obrigação por linha).
- **R19:** elimine combinadores `e/ou` (quebre em duas regras).
- **R24:** evite pronomes indefinidos (_isso, ele, aquilo_) — nomeie o sujeito.
- Separe obrigação de justificativa (racional fica em comentário ou ADR).

## Checklist INVEST (para Fatias Verticais)

- [ ] **I**ndependent — entregável sem depender de outra fatia inacabada.
- [ ] **N**egotiable — foca no resultado, não em detalhe prematuro de tela/código.
- [ ] **V**aluable — gera comportamento observável para usuário ou validação de risco.
- [ ] **E**stimable — escopo compreendido o suficiente para prever esforço.
- [ ] **S**mall / Scalable — cabe em 1–3 dias (ou use **SPIDR** para fatiar).
- [ ] **T**estable — há exemplo objetivo para provar que funciona.
