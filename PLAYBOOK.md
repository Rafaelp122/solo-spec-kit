# Playbook — Guia de Bolso (6 Etapas Solo)

Este guia concentra o **como, porquê, créditos metodológicos e referências** por trás dos templates em [`docs/`](./docs/). Os arquivos preenchíveis permanecem em português direto e curtos; volte aqui quando precisar de técnica, critério de parada ou referência formal.

> **Novo na área?** Consulte o [Guia de Termos na Wiki](https://github.com/Rafaelp122/solo-spec-kit/wiki) para explicações simples de cada sigla e método *(a Wiki não entra no seu projeto ao usar o template)*.

## Princípios de Calibração Solo

Três riscos dominam projetos solo: **escopo infinito (*scope creep*)**, **engenharia excessiva precoce** e **amnésia arquitetural** (voltar ao código 90 dias depois sem lembrar o porquê de uma regra ou decisão).

- **Duas frentes complementares:** nas **fronteiras externas** (APIs, ETL/BI, obrigações legais), use contratos explícitos e versionados (*Spec-Driven*: `OpenAPI`, `AsyncAPI`, `ODCS v3.2.0`). No **interior de cada módulo**, use glossário vivo e exemplos executáveis (*Living Documentation*).
- **Solo próprio vs. solo para cliente:** se você é o único dono, os *Quality Gates* freiam seu perfeccionismo. Se desenvolve sozinho para um **cliente ou negócio externo**, os **Gates 1, 4 e 6** exigem validação explícita de quem conhece o domínio.
- **Teto pré-código:** nunca gaste mais de um fim de semana nas Etapas 1–3 antes de colocar a primeira fatia vertical rodando.
- **Fonte única de status:** `docs/03-ROADMAP.md` define espinha dorsal, corte do MVP e Icebox; o status vivo de cada fatia fica exclusivamente nas **GitHub Issues** (nunca duplique status em dois lugares).

---

## Etapa 1 — Enquadramento

- **Objetivo (30–60 min):** fixar dor real, usuário-alvo, 1–3 critérios de sucesso mensuráveis, restrições solo (custo, tempo/semana, prazo) e lista explícita de **Non-Goals**.
- **Quando parar:** [Gate 1 — Enquadramento](./checklists/quality-gates.md#gate-1--enquadramento) verde.
- **Técnica principal:** **Solo:** preencher Visão enxuta + matriz É / Não É / Faz / Não Faz (`Lean Inception` ENFN + `Volere Blastoff` / *Fit Criterion* + `PRD Topicary`). **Com cliente:** 1 conversa anti-viés (*The Mom Test* / `NN/g`) usando [`docs/discovery/interview-script.md`](./docs/discovery/interview-script.md) + aceite explícito dos Non-Goals.
- **Arquivo correspondente:** [`docs/01-VISION.md`](./docs/01-VISION.md).
- **Armadilha a evitar:** tratar *Non-Goals* como sugestão — ideia boa fora do foco vai para *Fora da v1* ou *Icebox*, não para a entrega atual.

## Etapa 2 — Descoberta de Domínio

- **Objetivo (1–2 h):** alinhar vocabulário único (sem colisões semânticas), identificar fronteiras/módulos e mapear integrações, RNFs de sobrevivência e operação mínima.
- **Quando parar:** [Gate 2 — Descoberta de Domínio](./checklists/quality-gates.md#gate-2--descoberta-de-domínio) verde (10–20 termos iniciais + diagrama macro simples).
- **Técnica principal:** **Solo:** mini *EventStorming* ou *Domain Storytelling* no papel/Excalidraw + esboço de fronteiras inspirado no *Bounded Context Canvas* (ferramenta opcional de glossário na IDE: `Contextive`). **Com cliente:** *Domain Storytelling* guiado + observação real (*Contextual Inquiry / Shadowing*) para expor planilhas paralelas e *workarounds*.
- **Arquivos correspondentes:** [`docs/02-GLOSSARY.md`](./docs/02-GLOSSARY.md) e [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md) (inclui *Operação e Runbook Mínimo* antes do primeiro deploy).
- **Armadilha a evitar:** projetar para escala imaginária — escreva RNFs reais de sobrevivência (teto de custo mensal, segurança/LGPD, backup RPO/RTO, manutenção semanal). Base conceitual: `ISO/IEC 25010:2023` e `arc42 Q42`.

## Etapa 3 — Recorte e Fatiamento

- **Objetivo (30–45 min):** desenhar a espinha dorsal da jornada, traçar a linha de corte do **MVP (*Walking Skeleton*)** e quebrar cada entrega em fatias verticais de 1–3 dias.
- **Quando parar:** [Gate 3 — Recorte e Fatiamento](./checklists/quality-gates.md#gate-3--recorte-e-fatiamento) verde (cada fatia do MVP passa no **INVEST**).
- **Técnica principal:** **Solo:** *User Story Mapping* textual + **SPIDR** (*Spike, Paths, Interfaces, Data, Rules*) + heurística 80/20 da *Humanizing Work*. **Com cliente:** validar a linha de corte do MVP priorizando resultados observáveis, não listas de telas.
- **Arquivos correspondentes:** [`docs/03-ROADMAP.md`](./docs/03-ROADMAP.md) e Issue Forms em [`.github/ISSUE_TEMPLATE/`](./.github/ISSUE_TEMPLATE/vertical-slice.yml).
- **Armadilha a evitar:** fatiar por camada técnica (só banco, só backend) em vez de ponta a ponta; se a incerteza travar a estimativa, abra um [`spike.yml`](./.github/ISSUE_TEMPLATE/spike.yml) com timebox rígido.

## Etapa 4 — Especificação e Contratos (*Just-in-Time*)

- **Objetivo (15–30 min por fatia):** detalhar **somente a fatia que você vai codificar agora** com regras sem ambiguidade, exemplos concretos e contrato de entrada/saída/erro.
- **Quando parar:** [Gate 4 — Especificação e Contratos](./checklists/quality-gates.md#gate-4--especificação-e-contratos) verde (zero perguntas bloqueantes e zero palavras vagas).
- **Técnica principal:** **Solo:** *Example Mapping* (cartões de regra / exemplos / perguntas bloqueantes — "cartões vermelhos") → 6 padrões `EARS` + `Gherkin` (`Rule`/`Scenario`, heurística *"1922"* sem passos de UI) + higiene inspirada no `INCOSE GtWR v4` (**R1** frase atômica, **R19** evitar `e/ou`, **R24** evitar pronomes indefinidos). Para regras combinatórias densas, tabela `DMN` + invariantes no estilo `RuleSpeak®`. **Com cliente:** revisar exemplos `Dado / Quando / Então` (ou `example_in` / `example_out` em ETL/BI) antes de codificar.
- **Arquivos correspondentes:** [`.github/ISSUE_TEMPLATE/vertical-slice.yml`](./.github/ISSUE_TEMPLATE/vertical-slice.yml), [`docs/specs/_template-feature.md`](./docs/specs/_template-feature.md), [`docs/specs/_template-rules-dmn.md`](./docs/specs/_template-rules-dmn.md) e [`docs/data/`](./docs/data/bus-matrix.md).
- **Armadilha a evitar:** escrever especificações monolíticas para fatias futuras que ainda vão mudar.

## Etapa 5 — Arquitetura e Decisões (ADRs)

- **Objetivo (10 min quando surgir decisão estrutural):** registrar *trade-offs* difíceis de reverter com rastreabilidade direta aos *Decision Drivers* (RNFs ou requisitos).
- **Quando parar:** [Gate 5 — Arquitetura e ADRs](./checklists/quality-gates.md#gate-5--arquitetura-e-adrs) verde.
- **Técnica principal:** **Solo:** regra dos **"3 meses"** (vai precisar lembrar o porquê em 90 dias?) → `MADR v4.0.0` mínimo com mínimo de 2 opções e seção *Confirmation*. **Com cliente:** compartilhar o ADR curto quando a decisão afetar custo recorrente, prazo, segurança ou dependência de fornecedor.
- **Arquivos correspondentes:** [`docs/adr/README.md`](./docs/adr/README.md), [`docs/adr/0000-template.md`](./docs/adr/0000-template.md) e [`docs/04-ARCHITECTURE.md`](./docs/04-ARCHITECTURE.md).
- **Armadilha a evitar:** abrir ADR para escolha trivial ou reescrever um ADR `Accepted` (marque como `Superseded` e crie outro).

## Etapa 6 — Verificação e Docs Vivas

- **Objetivo (contínuo):** transformar os exemplos da Etapa 4 em **testes automatizados** (sua matriz de rastreabilidade viva — *RTM viva*) e manter glossário, arquitetura (incluindo Runbook mínimo) e ADRs sincronizados no mesmo commit/PR.
- **Quando parar:** [Gate 6 — Verificação e Docs Vivas](./checklists/quality-gates.md#gate-6--verificação-e-docs-vivas) verde + `just check` passando.
- **Técnica principal:** **Solo:** suíte automatizada cobrindo os cenários Gherkin / linhas da tabela DMN / `example_in`-`example_out` do STTM + checklist de [`.github/PULL_REQUEST_TEMPLATE.md`](./.github/PULL_REQUEST_TEMPLATE.md). **Com cliente:** homologação (UAT) usando exatamente os exemplos aprovados na Etapa 4.
- **Arquivos correspondentes:** [`checklists/quality-gates.md`](./checklists/quality-gates.md), [`scripts/solo_kit.py`](./scripts/solo_kit.py) e a própria suíte de testes do projeto.
- **Armadilha a evitar:** manter planilha manual de rastreabilidade separada do repositório — ela apodrece na primeira semana.

---

## Adoção em Projeto Existente (*Brownfield*)

Se o repositório já tem código em andamento, **não** rode `just init-*` nem substitua seu `README.md`:

1. Copie apenas `AGENTS.md`, `.agents/skills/`, `scripts/solo_kit.py`, `justfile` (ou mescle as receitas), `checklists/quality-gates.md`, `.github/PULL_REQUEST_TEMPLATE.md` e os Issue Forms `.yml`.
2. Crie `docs/01-VISION.md`, `docs/02-GLOSSARY.md` e `docs/04-ARCHITECTURE.md` (adicione `docs/adr/`, `docs/specs/` ou `docs/data/` conforme precisar).
3. Preencha primeiro **Non-Goals**, **10 termos existentes no código**, o **Runbook mínimo** (deploy, variáveis, backup) e **5–8 guardrails** no `AGENTS.md` (veja [guardrails.md](./.agents/skills/solo-spec-kit/references/guardrails.md)).
4. Não tente documentar todo o passado: documente regras, specs e ADRs **apenas** nas fatias e fronteiras que você tocar a partir de agora.
5. Evite paridade funcional cega (*Feature Parity*) em migrações — triangule observação real, código e validação de negócio para descartar regras obsoletas antes de migrar.

---

## Cola de Comandos (`just` / `scripts/solo_kit.py`)

Mantida aqui para continuar acessível mesmo depois que `just init-*` substituir o `README.md` pelo stub do seu projeto:

```bash
# Perfis (sem `just`, troque por `python3 scripts/solo_kit.py init <proto|product|data> ...`)
just init-proto --dry-run    # prévia do Nível 1 (exige --force se docs/ tiver mudanças não commitadas)
just init-product            # Nível 2: remove docs/data, docs/discovery, docs/examples e poda links/skills
just init-data               # Nível 3: mantém todos os módulos (use --keep-examples para manter exemplos)

# Geradores
just new-adr "Título"        # cria docs/adr/NNNN-slug.md e atualiza docs/adr/README.md
just new-spec "Nome"         # cria docs/specs/<slug>.md (EARS + Gherkin)
just new-dmn "Política"      # cria docs/specs/<slug>-rules.md (tabela DMN)

# Verificação offline (links, âncoras, e/ou, CSV STTM RFC 4180, ODCS v3.2.0, índice de ADRs, skills)
just check
just check --strict-odcs     # exige `datacontract` CLI instalada para validação JSON Schema oficial
just check --wiki <caminho>  # valida também links e caminhos do repo citados no clone local da Wiki
```

---

## Notas Rápidas para Módulos Opcionais

- **Dados / ETL / BI (`docs/data/`):**
  - Comece pelas **decisões de negócio** (`Kimball Design Tip #110`), nunca pedindo "lista de campos".
  - Faça *data profiling* na origem antes de fechar regras de transformação.
  - No **STTM** ([`sttm-template.csv`](./docs/data/sttm-template.csv), padrão `RFC 4180`), parta sempre do **destino** para não omitir colunas obrigatórias sem origem evidente.
  - Use **`ODCS v3.2.0`** ([`data-contract-template.yaml`](./docs/data/data-contract-template.yaml)): coloque regras de coluna (`nullValues`, `invalidValues` + `arguments.validValues`) em `schema[].properties[].quality[]` (não use `column:` no nível da tabela). A antiga *Data Contract Specification* (`datacontract-specification.com`) foi oficialmente descontinuada (*deprecated*) em favor do ODCS.
  - KPIs em `bus-matrix.md` seguem a lógica de definição única inspirada em `MetricFlow` (dbt).
- **Regras Densas (`docs/specs/_template-rules-dmn.md`):**
  - Em tabelas **DMN** (`OMG DMN v1.6`), prefira *Hit Policy* `Priority` a `First` para manter ordenação explícita contra conflitos.
  - Os kits gratuitos do **RuleSpeak®** cobrem EN/ES/DE/FR/NL/NO/PL (sem versão oficial em PT na pesquisa de referência); adapte as frases declarativas mantendo sujeito explícito e obrigação única.
- **Exemplo completo:** consulte [`docs/examples/mini-pedidos/README.md`](./docs/examples/mini-pedidos/README.md) para ver Visão, Glossário, Spec/Gherkin, ADR e teste automatizado conectados no mesmo domínio do exemplo `fct_pedidos`.

---

## Referências Curadas

Todas as URLs abaixo foram copiadas literalmente da pesquisa base (`Engenharia de Requisitos e DDD.pdf`).

### 1. Fundamentos, Normas e Frameworks Pragmáticos
- ISO/IEC/IEEE 29148:2018 — [IEEE SA](https://standards.ieee.org/standard/29148-2018.html) · [Guia Explicado (Modern Requirements)](https://www.modernrequirements.com/blogs/iso-29148-explained/) · [Templates (ReqView)](https://www.reqview.com/doc/iso-iec-ieee-29148-templates/)
- ISO/IEC 25010:2023 — [Catálogo ISO](https://www.iso.org/standard/78176.html) · [9 Características (Sonar)](https://www.sonarsource.com/resources/library/iso-iec-25010-explained/)
- IREB CPRE — [Syllabus Elicitação PT-BR v3.2 (PDF)](https://cockpit-v1.ireb.org/media/pages/downloads/cpre-requirements-elicitation-syllabus/d5b351525b-1737633295/cpre_elicitation_syllabus_br_3.2.pdf) · [Handbook Elicitation EN v2.1 (PDF)](https://isqi.org/media/a6/13/47/1710861874/CPRE_advanced_level_elicitation_handbook_EN_v2.1.pdf) · [Syllabus RE@Agile EN v2.3 (PDF)](https://hub.ireb.org/media/pages/resources/cpre-re-agile-syllabus/d287ba502e-1787039983/syllabus_cpre_al_re@agile_en_2.3.pdf)
- IIBA / BABOK — [The Business Analysis Standard](https://go.iiba.org/The-Standard) · [Glossário BABOK v3 PT-BR](https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/portuguese-portugues/)
- Volere, req42, arc42 Q42 e REQ4ARC — [Volere Template EN](https://www.volere.org/templates/volere-requirements-specification-template/) · [Volere PT-BR v14 (PDF)](https://www.volere.org/wp-content/uploads/2018/12/template14_ptbra.pdf) · [Volere Getting Started (PDF)](https://www.volere.org/wp-content/uploads/2018/12/VolereGettingStarted.pdf) · [req42](https://req42.de/en/req42-at-a-glance) · [arc42 Quality Model (Q42)](https://quality.arc42.org/) · [arc42 Seção 10](https://docs.arc42.org/section-10/) · [Currículo iSAQB REQ4ARC](https://public.isaqb.org/curriculum-req4arc/curriculum-req4arc-en.html)
- Visão & PRD — [Lean Inception (Caroli)](https://caroli.org/lean-inception-3/) · [PRD Template (Topicary)](https://www.topicary.com/blog/prd-template)

### 2. Descoberta de Domínio e DDD Estratégico
- DDD Crew — [DDD Starter Modelling Process](https://github.com/ddd-crew/ddd-starter-modelling-process) · [Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas) · [EventStorming Glossary & Cheat Sheet](https://github.com/ddd-crew/eventstorming-glossary-cheat-sheet)
- Domain Storytelling — [Quick Start Guide](https://domainstorytelling.org/quick-start-guide)
- Linguagem Ubíqua & Glossário Vivo — [Eric Evans DDD Reference](https://www.domainlanguage.com/ddd/reference) · [Ubiquitous Language (Martin Fowler)](https://martinfowler.com/bliki/UbiquitousLanguage.html) · [Living Glossary (Peter Hilton)](https://hilton.org.uk/blog/living-glossary) · [Contextive (GitHub)](https://github.com/dev-cycles/contextive) · [Amostra PT-BR Aprenda DDD (PDF)](https://altabooks.com.br/wp-content/uploads/2024/03/AMOSTRA_AprendaDomainDrivenDesign.pdf)

### 3. Discovery com Clientes e Usuários
- Entrevistas & Observação — [User Interviews 101 (NN/g)](https://www.nngroup.com/articles/user-interviews/) · [Contextual Inquiry (NN/g)](https://www.nngroup.com/articles/contextual-inquiry/) · [The Mom Test](https://www.momtestbook.com/)

### 4. Fatiamento Vertical, BDD, EARS e Regras
- Story Mapping & Fatiamento — [Story Mapping Quick Ref (Patton)](https://jpattonassociates.com/story-mapping-quick-ref/) · [Story Mapping PT-BR (Gov.br)](https://www.gov.br/governodigital/pt-br/estrategias-e-governanca-digital/startupgovbr/guia-gps/pages/5-saiba-mais/praticas-de-engenharia-de-software/user-story-mapping-conceitos) · [SPIDR (Mountain Goat)](https://www.mountaingoatsoftware.com/agile/five-simple-but-powerful-ways-to-split-user-stories) · [Humanizing Work Story Splitting](https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/) · [INVEST & SMART (Bill Wake)](https://xp123.com/invest-in-good-stories-and-smart-tasks/)
- Example Mapping & Gherkin — [Introducing Example Mapping](https://cucumber.io/blog/bdd/example-mapping-introduction/) · [Gherkin Rules](https://cucumber.io/blog/bdd/gherkin-rules/) · [Gherkin Reference](https://cucumber.io/docs/gherkin/reference/) · [Cucumber Antipatterns](https://cucumber.io/blog/bdd/cucumber-antipatterns-part-one/)
- EARS, RuleSpeak & DMN — [EARS (Alistair Mavin)](https://alistairmavin.com/ears/) · [Business Rules Manifesto](https://www.businessrulesgroup.org/brmanifesto.htm) · [RuleSpeak](https://www.rulespeak.com/) · [OMG DMN v1.6](https://www.omg.org/spec/DMN/) · [Simulador DMN (Camunda)](https://camunda.com/dmn/simulator/)

### 5. Contratos de API, Dados e BI
- APIs & Eventos — [OpenAPI v3.1](https://spec.openapis.org/oas/v3.1.0) · [OpenAPI v3.2](https://swagger.io/specification/v3.2/) · [AsyncAPI](https://www.asyncapi.com/en)
- Contratos & STTM — [ODCS Oficial (Bitol)](https://bitol.io/odcs/) · [ODCS (GitHub)](https://github.com/bitol-io/open-data-contract-standard) · [BA Toolkit (STTM CSV)](https://github.com/prachitparikh/ba-toolkit) · [Guia STTM (Prachit Parikh)](https://prachitparikh.hashnode.dev/data-mapping-document-template) · [OpenLineage Docs](https://openlineage.io/docs/)
- Modelagem Dimensional & KPIs — [Kimball Design Tip #110](https://www.kimballgroup.com/2009/03/design-tip-110-business-requirements-gathering-dos-and-donts/) · [Enterprise DW Bus Matrix](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/enterprise-data-warehouse-bus-matrix/) · [MetricFlow (dbt)](https://docs.getdbt.com/docs/build/about-metricflow) · [Latest Metrics YAML Spec (dbt)](https://docs.getdbt.com/docs/build/latest-metrics-spec)

### 6. ADRs e Qualidade
- ADRs — [MADR v4.0.0 Oficial](https://adr.github.io/madr/) · [Templates MADR 4.0.0 (GitHub)](https://github.com/adr/madr/tree/4.0.0/template) · [Nygard (2011)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [Compêndio ADR (J. P. Henderson)](https://github.com/joelparkerhenderson/architecture-decision-record)
- Qualidade & Checklists — [INCOSE GtWR v4 Summary Sheet](https://portal.incose.org/Web/iCore/Store/StoreLayouts/Item_Detail.aspx?iProductCode=GUIDEWRITESUMM&Category=EBOOKS) · [Resumo INCOSE GtWR (Jama)](https://www.jamasoftware.com/requirements-management-guide/writing-requirements/incose-requirements-writing-guide/) · [Checklists Karl Wiegers (Process Impact)](https://www.processimpact.com/pubs.html)
