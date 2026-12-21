set positional-arguments := true

# Ativa módulo opcional de Dados/BI (cópia aditiva de extras/data/).
add-data *args:
    python3 scripts/solo_kit.py add-data "$@"

# Ativa roteiro opcional de entrevista e observação (extras/discovery/).
add-discovery *args:
    python3 scripts/solo_kit.py add-discovery "$@"

# Ativa template opcional de tabela de decisão DMN (extras/dmn/).
add-dmn *args:
    python3 scripts/solo_kit.py add-dmn "$@"

# Cria novo ADR numerado e atualiza docs/adr/README.md.
new-adr title:
    python3 scripts/solo_kit.py new-adr "$1"

# Cria nova spec Just-in-Time a partir de docs/specs/_template-feature.md.
new-spec name:
    python3 scripts/solo_kit.py new-spec "$1"

# Cria nova tabela de decisão DMN (rode `just add-dmn` antes).
new-dmn name:
    python3 scripts/solo_kit.py new-dmn "$1"

# Executa a suíte de testes unitários do solo_kit (stdlib pura).
test:
    python3 -m unittest discover -s tests -v

# Valida links internos, âncoras, higiene textual, CSV STTM, ODCS básico, índice de ADRs e skills.
check *args:
    python3 scripts/solo_kit.py check "$@"
