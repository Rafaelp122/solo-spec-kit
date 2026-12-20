set positional-arguments := true

# Nível 1 (Protótipo / Spike): mantém 01-VISION.md, checklists/ e .github/.
init-proto:
    rm -rf docs/02-GLOSSARY.md docs/03-ROADMAP.md docs/04-ARCHITECTURE.md docs/adr docs/specs docs/data docs/discovery
    @echo "Perfil Nível 1 (Protótipo / Spike) pronto."
    @echo "Próximo passo: preencha docs/01-VISION.md e abra Issues com .github/ISSUE_TEMPLATE/."

# Nível 2 (Produto Solo / Portfólio): remove apenas módulos opcionais (docs/data e docs/discovery).
init-product:
    rm -rf docs/data docs/discovery
    @echo "Perfil Nível 2 (Produto Solo / Portfólio) pronto."
    @echo "Próximo passo: preencha docs/01-VISION.md a docs/04-ARCHITECTURE.md (teto: 1 fim de semana)."

# Nível 3 (Cliente Externo ou Dados / ETL): mantém todos os módulos sem apagar arquivos.
init-data:
    @echo "Perfil Nível 3 (Cliente Externo / Dados & ETL) ativo — nenhum arquivo removido."
    @echo "Checklist inicial:"
    @echo "  1. Entrevista/observação: docs/discovery/interview-script.md"
    @echo "  2. Escopo e Non-Goals:    docs/01-VISION.md (validar Gate 1)"
    @echo "  3. Dados e KPIs:          docs/data/bus-matrix.md, sttm-template.csv, data-contract-template.yaml"
    @echo "  4. Aceite formal:         Gates 1, 4 e 6 em checklists/quality-gates.md"

# Cria um novo ADR numerado a partir de docs/adr/0000-template.md.
new-adr title:
    #!/usr/bin/env python3
    import datetime, pathlib, re, sys, unicodedata

    title = sys.argv[1].strip()
    if not title:
        sys.exit("Erro: informe um título não vazio.")
    adr_dir = pathlib.Path("docs/adr")
    template = adr_dir / "0000-template.md"
    if not template.is_file():
        sys.exit(f"Erro: template não encontrado em {template}.")
    nums = [int(m.group(1)) for p in adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md") if (m := re.match(r"^(\d{4})-", p.name))]
    next_num = f"{max(nums, default=0) + 1:04d}"
    norm = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", norm).strip("-") or "decisao"
    target = adr_dir / f"{next_num}-{slug}.md"
    if target.exists():
        sys.exit(f"Erro: arquivo já existe: {target}")
    text = template.read_text(encoding="utf-8")
    text = text.replace("[NNNN]", next_num, 1)
    text = text.replace("[Título curto da decisão]", title, 1)
    text = text.replace("AAAA-MM-DD", datetime.date.today().isoformat(), 1)
    target.write_text(text, encoding="utf-8")
    print(f"Criado: {target}")

# Cria uma nova spec Just-in-Time a partir de docs/specs/_template-feature.md.
new-spec name:
    #!/usr/bin/env python3
    import pathlib, re, sys, unicodedata

    name = sys.argv[1].strip()
    if not name:
        sys.exit("Erro: informe um nome não vazio.")
    specs_dir = pathlib.Path("docs/specs")
    template = specs_dir / "_template-feature.md"
    if not template.is_file():
        sys.exit(f"Erro: template não encontrado em {template}.")
    norm = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", norm).strip("-") or "feature"
    target = specs_dir / f"{slug}.md"
    if target.exists():
        sys.exit(f"Erro: arquivo já existe: {target}")
    text = template.read_text(encoding="utf-8")
    text = text.replace("[Nome da Feature]", name, 1)
    text = text.replace("[Nome da fatia]", name, 1)
    target.write_text(text, encoding="utf-8")
    print(f"Criado: {target}")
