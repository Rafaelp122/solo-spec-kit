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

# Cria novo ADR numerado e atualiza docs/adr/README.md (aceita --status e --motivador).
new-adr *args:
    python3 scripts/solo_kit.py new-adr "$@"

# Cria nova spec Just-in-Time a partir de docs/specs/_template-feature.md.
new-spec name:
    python3 scripts/solo_kit.py new-spec "$1"

# Cria nova tabela de decisão DMN (rode `just add-dmn` antes).
new-dmn name:
    python3 scripts/solo_kit.py new-dmn "$1"

# Exibe resumo de ADRs, perguntas abertas e placeholders pendentes.
status:
    python3 scripts/solo_kit.py status

# Remove artefatos exclusivos do template (dry-run por padrão; passe --apply para remover).
clean-template *args:
    python3 scripts/solo_kit.py clean-template "$@"

# Executa a suíte de testes unitários do solo_kit (stdlib pura; não substitui testes do app).
test:
    python3 -m unittest discover -s tests -v

# Valida links, âncoras, e/ou, placeholders, CSV STTM, ODCS básico, índice de ADRs e skills.
check *args:
    python3 scripts/solo_kit.py check "$@"
