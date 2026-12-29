set positional-arguments := true

[private]
default: help

# Exibe ajuda organizada por categoria (comandos, subcomandos e flags).
[group('Ajuda')]
@help:
    printf '%s\n' \
      'solo-spec-kit v0.5 — Ajuda por Categoria' \
      '' \
      'Etapas iniciais (1 por turno — revise e marque Aprovado entre elas):' \
      '  just new vision [--dry-run]                       Cria docs/01-VISION.md (Rascunho)' \
      '  just new domain [--dry-run] [--force]            Cria 02-GLOSSARY + 04-ARCHITECTURE (exige Visão Aprovada)' \
      '  just new roadmap [--dry-run] [--force]           Cria docs/03-ROADMAP.md (exige Glossário e Arq. Aprovados)' \
      '' \
      'Sob demanda (por fatia, decisão ou entrevista):' \
      '  just new spec "Nome" [--dry-run]                 Cria spec EARS + Gherkin + Delta em docs/specs/' \
      '  just new adr "Título" [--status S] [--motivador M] [--dry-run]' \
      '                                                   Cria ADR em docs/adr/ (e README.md na 1ª vez)' \
      '  just new dmn "Política" [--dry-run]              Cria tabela de decisão DMN em docs/specs/' \
      '  just new discovery [--dry-run]                   Cria roteiro de entrevista (45 min)' \
      '' \
      'Dados / BI (opcional):' \
      '  just new data [--dry-run]                        Cria docs/data/bus-matrix.md' \
      '  just new contract "Tabela" [--dry-run]           Cria par neutro STTM + ODCS v3.2.0' \
      '' \
      'Inspeção e verificação:' \
      '  just status                                      Resume etapas, ADRs, P-XX, [ABERTO] e dados' \
      '  just check [--strict-prose] [--strict-odcs] [--strict-open]' \
      '                                                   Valida links, âncoras, e/ou, STTM, ODCS, ADRs e skills' \
      '  just kit-test                                    Testa o utilitário solo_kit (não substitui testes do app)' \
      '' \
      'Nota: domain/roadmap travam (exit 2) sem etapa anterior Aprovada; demais `just new` só avisam.' \
      'Sem just: troque "just <cmd>" por "python3 scripts/solo_kit.py <cmd>".' \
      'Lista agrupada de receitas: just --list'

# Cria 1 artefato sob demanda: vision | domain | roadmap | spec | adr | data | contract | discovery | dmn
[group('Criação')]
new *args:
    python3 scripts/solo_kit.py new "$@"

# Resume status das etapas, ADRs, perguntas P-XX, lacunas [ABERTO] e contratos de dados.
[group('Verificação')]
status:
    python3 scripts/solo_kit.py status

# Valida links, âncoras, e/ou, STTM, ODCS básico, índice de ADRs e skills (apenas do que já existe).
[group('Verificação')]
check *args:
    python3 scripts/solo_kit.py check "$@"

# Executa a suíte unitária do utilitário solo_kit (stdlib pura; não substitui testes do app).
[group('Verificação')]
kit-test:
    python3 -m unittest scripts/test_solo_kit.py -v
