set positional-arguments := true

# Nível 1 (Protótipo / Spike) — opcional; use --dry-run para simular ou --force se já editou docs/.
init-proto *args:
    python3 scripts/solo_kit.py init proto "$@"

# Nível 2 (Produto Solo / Portfólio) — remove docs/data, docs/discovery e docs/examples, ajustando links e skills.
init-product *args:
    python3 scripts/solo_kit.py init product "$@"

# Nível 3 (Cliente Externo / Dados & BI) — mantém todos os módulos e remove apenas docs/examples (salvo --keep-examples).
init-data *args:
    python3 scripts/solo_kit.py init data "$@"

# Cria novo ADR numerado e atualiza docs/adr/README.md.
new-adr title:
    python3 scripts/solo_kit.py new-adr "$1"

# Cria nova spec Just-in-Time a partir de docs/specs/_template-feature.md.
new-spec name:
    python3 scripts/solo_kit.py new-spec "$1"

# Cria nova tabela de decisão (DMN) a partir de docs/specs/_template-rules-dmn.md.
new-dmn name:
    python3 scripts/solo_kit.py new-dmn "$1"

# Valida links internos, higiene textual, CSV STTM, contratos ODCS, índice de ADRs, skills (e --wiki opcional).
check *args:
    python3 scripts/solo_kit.py check "$@"
