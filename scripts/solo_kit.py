#!/usr/bin/env python3
"""Utilitário do solo-spec-kit (stdlib pura): geradores, extras aditivos e check."""

from __future__ import annotations

import argparse
import csv
import datetime
import pathlib
import re
import shutil
import subprocess
import sys
import unicodedata

EXPECTED_STTM_HEADER = [
    "target_table",
    "target_column",
    "data_type",
    "nullable",
    "source_system",
    "source_table",
    "source_column",
    "transformation_rule",
    "default_if_null",
    "example_in",
    "example_out",
    "owner_status",
]

IGNORED_DIRS = {".git", "referencias", "__pycache__", ".venv", "node_modules"}

ADDITIVE_MODULES: dict[str, list[tuple[str, str]]] = {
    "data": [
        ("extras/data/bus-matrix.md", "docs/data/bus-matrix.md"),
        ("extras/data/_templates/data-contract-template.yaml", "docs/data/_templates/data-contract-template.yaml"),
        ("extras/data/_templates/sttm-template.csv", "docs/data/_templates/sttm-template.csv"),
        ("extras/data/data-contract.md", ".agents/skills/solo-spec-kit/references/data-contract.md"),
    ],
    "discovery": [
        ("extras/discovery/interview-script.md", "docs/discovery/interview-script.md"),
    ],
    "dmn": [
        ("extras/dmn/_template-rules-dmn.md", "docs/specs/_template-rules-dmn.md"),
    ],
}

STRICT_PROSE_PATHS = {"docs/01-VISION.md", "docs/02-GLOSSARY.md"}

TEMPLATE_ONLY_PATHS = (
    "extras",
    "docs/examples",
    "referencias",
    ".github/scripts/check_wiki.py",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
)

PLACEHOLDER_RE = re.compile(r"\[preencher[^\]]*\]|_preencher_", flags=re.IGNORECASE)
OPEN_QUESTION_RE = re.compile(r"^\s*-\s*\[\s\]\s*\*\*P-\d+", flags=re.MULTILINE)


def slugify(text: str, fallback: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", norm).strip("-") or fallback


def heading_slug(heading_text: str) -> str:
    raw = heading_text.strip().lower()
    raw = re.sub(r"[^\w\s-]", "", raw)
    return re.sub(r"\s", "-", raw)


def iter_non_fenced_lines(text: str) -> list[str]:
    """Substitui linhas dentro de blocos cercados (``` ou ~~~) por vazio, preservando números de linha."""
    out: list[str] = []
    fence_char: str | None = None
    fence_len = 0
    for line in text.splitlines():
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m:
            marker = m.group(1)
            if fence_char is None:
                fence_char, fence_len = marker[0], len(marker)
                out.append("")
                continue
            if marker[0] == fence_char and len(marker) >= fence_len and line.strip() == marker:
                fence_char, fence_len = None, 0
                out.append("")
                continue
        out.append("" if fence_char is not None else line)
    return out


def strip_non_prose(text: str) -> str:
    """Remove cercas de código (``` e ~~~), comentários HTML e code spans preservando linhas."""
    prose = "\n".join(iter_non_fenced_lines(text))
    prose = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), prose, flags=re.DOTALL)
    prose = re.sub(r"`[^`\n]+`", "", prose)
    return prose


def collect_md_files(root: pathlib.Path) -> list[pathlib.Path]:
    return [
        p
        for p in sorted(root.rglob("*.md"))
        if not (set(p.relative_to(root).parts) & IGNORED_DIRS)
    ]


def collect_anchors(md_file: pathlib.Path) -> set[str]:
    anchors: set[str] = set()
    seen: dict[str, int] = {}
    for line in iter_non_fenced_lines(md_file.read_text(encoding="utf-8")):
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if not m:
            continue
        base = heading_slug(m.group(2))
        count = seen.get(base, 0)
        seen[base] = count + 1
        anchors.add(base if count == 0 else f"{base}-{count}")
    return anchors


def cmd_add(module: str, dry_run: bool) -> int:
    root = pathlib.Path.cwd()
    mappings = ADDITIVE_MODULES[module]
    copied = 0
    for src_rel, dst_rel in mappings:
        src = root / src_rel
        dst = root / dst_rel
        if not src.is_file():
            sys.exit(f"Erro: origem não encontrada em {src_rel}.")
        if dst.exists():
            print(f"Pulado (já existe): {dst_rel}")
            continue
        if dry_run:
            print(f"[dry-run] copiaria: {src_rel} -> {dst_rel}")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            print(f"Copiado: {dst_rel}")
        copied += 1
    if not dry_run:
        if copied == 0:
            print(f"Módulo '{module}' já estava totalmente ativo.")
        elif module == "data":
            print("Próximo passo: rode `just check` (e opcionalmente `just add-discovery` se houver cliente externo).")
        elif module == "dmn":
            print('Próximo passo: crie uma tabela com `just new-dmn "Nome da Política"`.')
    return 0


def cmd_new_adr(title: str, *, status: str = "Proposed", motivador: str = "_preencher_") -> int:
    root = pathlib.Path.cwd()
    clean = title.strip()
    if not clean:
        sys.exit("Erro: informe um título não vazio.")
    clean_motivador = motivador.strip() or "_preencher_"
    adr_dir = root / "docs/adr"
    template = adr_dir / "0000-template.md"
    if not template.is_file():
        sys.exit("Erro: template não encontrado em docs/adr/0000-template.md.")

    nums = [
        int(m.group(1))
        for p in adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md")
        if p.name != "0000-template.md" and (m := re.match(r"^(\d{4})-", p.name))
    ]
    next_num = f"{max(nums, default=0) + 1:04d}"
    target = adr_dir / f"{next_num}-{slugify(clean, 'decisao')}.md"
    if target.exists():
        sys.exit(f"Erro: arquivo já existe: {target.relative_to(root)}")

    today = datetime.date.today().isoformat()
    text = template.read_text(encoding="utf-8")
    text = text.replace("[NNNN]", next_num, 1).replace("[Título curto da decisão]", clean, 1).replace("AAAA-MM-DD", today, 1)
    if status != "Proposed":
        text = text.replace("- **Status:** `Proposed`", f"- **Status:** `{status}`", 1)
    target.write_text(text, encoding="utf-8")
    print(f"Criado: {target.relative_to(root)}")

    index_file = adr_dir / "README.md"
    if index_file.is_file():
        idx_lines = index_file.read_text(encoding="utf-8").splitlines()
        new_row = f"| `{next_num}` | [{clean}](./{target.name}) | `{status}` | {today} | {clean_motivador} |"
        cleaned: list[str] = []
        insert_at = len(idx_lines)
        in_table = False
        for line in idx_lines:
            if line.startswith("| `0000` |"):
                in_table = True
                cleaned.append(line)
                insert_at = len(cleaned)
                continue
            if in_table and line.startswith("|"):
                cleaned.append(line)
                insert_at = len(cleaned)
                continue
            in_table = False
            cleaned.append(line)
        cleaned.insert(insert_at, new_row)
        index_file.write_text("\n".join(cleaned) + "\n", encoding="utf-8")
        print(f"Índice atualizado: {index_file.relative_to(root)}")
    return 0


def create_from_spec_template(template_name: str, name: str, suffix: str, placeholders: tuple[str, ...], hint: str = "") -> int:
    root = pathlib.Path.cwd()
    clean = name.strip()
    if not clean:
        sys.exit("Erro: informe um nome não vazio.")
    specs_dir = root / "docs/specs"
    template = specs_dir / template_name
    if not template.is_file():
        extra = f" {hint}" if hint else ""
        sys.exit(f"Erro: template não encontrado em docs/specs/{template_name}.{extra}")
    target = specs_dir / f"{slugify(clean, 'feature')}{suffix}.md"
    if target.exists():
        sys.exit(f"Erro: arquivo já existe: {target.relative_to(root)}")
    text = template.read_text(encoding="utf-8")
    for ph in placeholders:
        text = text.replace(ph, clean, 1)
    target.write_text(text, encoding="utf-8")
    print(f"Criado: {target.relative_to(root)}")
    return 0


def check_markdown_links(root: pathlib.Path, errors: list[str]) -> None:
    md_files = collect_md_files(root)
    anchor_cache = {p.resolve(): collect_anchors(p) for p in md_files}
    for md in md_files:
        prose = strip_non_prose(md.read_text(encoding="utf-8"))
        for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", prose):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, anchor = target.split("#", 1) if "#" in target else (target, None)
            resolved = md.resolve() if not path_part else (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"[link] {md.relative_to(root)} -> '{target}' (arquivo não encontrado)")
            elif anchor and resolved.suffix == ".md" and anchor not in anchor_cache.get(resolved, set()):
                errors.append(f"[ancora] {md.relative_to(root)} -> '{target}' (âncora '#{anchor}' inexistente)")


def check_forbidden_connectors(root: pathlib.Path, errors: list[str], warnings: list[str], strict_prose: bool) -> None:
    for md in collect_md_files(root):
        rel = md.relative_to(root).as_posix()
        is_strict = rel in STRICT_PROSE_PATHS or rel.startswith("docs/specs/")
        prose = strip_non_prose(md.read_text(encoding="utf-8"))
        for lineno, line in enumerate(prose.splitlines(), 1):
            if re.search(r"\be/ou\b", line, flags=re.IGNORECASE):
                msg = f"[texto:e/ou] {rel}:{lineno}: {line.strip()[:100]}"
                if is_strict or strict_prose:
                    errors.append(msg)
                else:
                    warnings.append(msg)


def _data_dirs(root: pathlib.Path) -> list[pathlib.Path]:
    return [d for d in (root / "docs/data", root / "extras/data") if d.is_dir()]


def check_sttm_csvs(root: pathlib.Path, errors: list[str]) -> None:
    for data_dir in _data_dirs(root):
        for csv_path in sorted(data_dir.rglob("*sttm*.csv")):
            rel = csv_path.relative_to(root)
            try:
                with csv_path.open(newline="", encoding="utf-8") as fh:
                    rows = list(csv.reader(fh, strict=True))
            except csv.Error as exc:
                errors.append(f"[sttm] {rel}: CSV inválido ({exc})")
                continue
            if not rows or rows[0] != EXPECTED_STTM_HEADER:
                cols = len(rows[0]) if rows else 0
                errors.append(f"[sttm] {rel}: cabeçalho divergente ({cols} colunas; esperado 12 colunas RFC 4180)")
                continue
            for idx, row in enumerate(rows[1:], 2):
                if len(row) != 12:
                    errors.append(f"[sttm] {rel}:{idx}: {len(row)} colunas (esperado 12)")


def _check_odcs_basic(text: str, rel: pathlib.Path, errors: list[str]) -> None:
    lines = [l.split("#", 1)[0].rstrip() for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if any(re.match(r"^dataContractSpecification\s*:", l) for l in lines):
        errors.append(f"[odcs] {rel}: usa formato legado descontinuado 'dataContractSpecification:' — migre para ODCS v3.2.0")
    if not any(re.match(r"^apiVersion\s*:\s*['\"]?v3\.2\.0['\"]?\s*$", l) for l in lines):
        errors.append(f"[odcs] {rel}: apiVersion deve ser 'v3.2.0'")
    if not any(re.match(r"^kind\s*:\s*['\"]?DataContract['\"]?\s*$", l) for l in lines):
        errors.append(f"[odcs] {rel}: kind deve ser 'DataContract'")

    in_team = False
    in_schema = False
    schema_quality_indent: int | None = None
    for idx, line in enumerate(lines, 1):
        indent = len(line) - len(line.lstrip())
        stripped = line.strip()
        if indent == 0:
            in_team = stripped.startswith("team:")
            in_schema = stripped.startswith("schema:")
            schema_quality_indent = None
            continue
        if in_team and stripped.startswith("- ") and indent <= 2:
            errors.append(f"[odcs] {rel}: 'team' deve ser objeto com 'name' e 'members', não lista YAML")
            in_team = False
        if in_schema:
            if re.match(r"^quality\s*:", stripped) and indent <= 4:
                schema_quality_indent = indent
            elif schema_quality_indent is not None:
                if indent <= schema_quality_indent:
                    schema_quality_indent = None
                elif re.match(r"^(-\s+)?column\s*:", stripped):
                    errors.append(f"[odcs] {rel}: uso de 'column:' em schema[].quality[] (mova para properties[].quality[])")


def check_odcs_contracts(root: pathlib.Path, errors: list[str], infos: list[str], strict_odcs: bool) -> None:
    contracts: list[pathlib.Path] = []
    for data_dir in _data_dirs(root):
        contracts.extend(data_dir.rglob("*data-contract*.yaml"))
        contracts.extend(data_dir.rglob("*.odcs.yaml"))
    contracts = sorted(set(contracts))
    if not contracts:
        return

    datacontract_bin = shutil.which("datacontract")
    if not datacontract_bin:
        if strict_odcs:
            errors.append("[odcs] --strict-odcs exige 'datacontract' CLI no PATH.")
        else:
            infos.append("INFO: datacontract CLI ausente — checagens básicas ODCS offline concluídas (schema completo requer 'datacontract lint').")

    for path in contracts:
        rel = path.relative_to(root)
        _check_odcs_basic(path.read_text(encoding="utf-8"), rel, errors)
        if datacontract_bin:
            proc = subprocess.run([datacontract_bin, "lint", str(path)], capture_output=True, text=True, check=False)
            if proc.returncode != 0:
                errors.append(f"[odcs:lint] {rel}: {(proc.stdout + proc.stderr).strip()}")


def check_adr_index(root: pathlib.Path, errors: list[str]) -> None:
    adr_dir = root / "docs/adr"
    index_file = adr_dir / "README.md"
    if not index_file.is_file():
        return
    index_text = index_file.read_text(encoding="utf-8")
    for p in sorted(adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md")):
        if p.name != "0000-template.md" and p.name not in index_text:
            errors.append(f"[adr] {p.relative_to(root)} não está listado em docs/adr/README.md")


def parse_skill_frontmatter(text: str) -> dict[str, str] | None:
    """Parser minimalista de frontmatter YAML (stdlib) para chaves planas e blocos dobrados."""
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, flags=re.DOTALL)
    if not m:
        return None
    meta: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []
    for raw_line in m.group(1).splitlines():
        if current_key and (raw_line.startswith((" ", "\t")) or not raw_line.strip()):
            buf.append(raw_line.strip())
            continue
        if current_key:
            meta[current_key] = " ".join(part for part in buf if part).strip()
            current_key, buf = None, []
        kv = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", raw_line)
        if not kv:
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if val in (">-", ">", "|-", "|"):
            current_key, buf = key, []
        else:
            meta[key] = val.strip("'\"")
    if current_key:
        meta[current_key] = " ".join(part for part in buf if part).strip()
    return meta


def check_skills(root: pathlib.Path, errors: list[str]) -> None:
    skills_dir = root / ".agents/skills"
    if not skills_dir.is_dir():
        return
    for skill_file in sorted(skills_dir.glob("*/SKILL.md")):
        rel = skill_file.relative_to(root)
        meta = parse_skill_frontmatter(skill_file.read_text(encoding="utf-8"))
        if not meta or not meta.get("name") or not meta.get("description"):
            errors.append(f"[skill] {rel}: frontmatter exige 'name' e 'description'")
            continue
        if meta["name"] != skill_file.parent.name:
            errors.append(f"[skill] {rel}: name '{meta['name']}' difere da pasta '{skill_file.parent.name}'")


def check_placeholders(root: pathlib.Path, errors: list[str], warnings: list[str], strict_placeholders: bool) -> None:
    for md in collect_md_files(root):
        rel = md.relative_to(root).as_posix()
        if rel.startswith(("extras/", "docs/examples/", ".agents/")) or rel in (
            "docs/adr/0000-template.md",
            "CHANGELOG.md",
            "CONTRIBUTING.md",
        ):
            continue
        prose = "\n".join(iter_non_fenced_lines(md.read_text(encoding="utf-8")))
        prose = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), prose, flags=re.DOTALL)
        for lineno, line in enumerate(prose.splitlines(), 1):
            if PLACEHOLDER_RE.search(line):
                msg = f"[placeholder] {rel}:{lineno}: {line.strip()[:100]}"
                if strict_placeholders:
                    errors.append(msg)
                else:
                    warnings.append(msg)


def _count_adrs_by_status(root: pathlib.Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    adr_dir = root / "docs/adr"
    if not adr_dir.is_dir():
        return counts
    for p in sorted(adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md")):
        if p.name == "0000-template.md":
            continue
        text = p.read_text(encoding="utf-8")
        m = re.search(r"^\s*-\s*\*\*Status:\*\*\s*`([^`]+)`", text, flags=re.MULTILINE)
        status = m.group(1) if m else "Desconhecido"
        counts[status] = counts.get(status, 0) + 1
    return counts


def cmd_status() -> int:
    root = pathlib.Path.cwd()
    adr_counts = _count_adrs_by_status(root)
    adr_summary = ", ".join(f"{k}={v}" for k, v in sorted(adr_counts.items())) or "nenhum"

    open_questions = 0
    specs_dir = root / "docs/specs"
    if specs_dir.is_dir():
        for spec in sorted(specs_dir.glob("*.md")):
            if spec.name.startswith("_"):
                continue
            open_questions += len(OPEN_QUESTION_RE.findall(spec.read_text(encoding="utf-8")))

    ph_errors: list[str] = []
    ph_warnings: list[str] = []
    check_placeholders(root, ph_errors, ph_warnings, strict_placeholders=False)

    print(f"ADRs: {adr_summary}")
    print(f"Perguntas abertas (P-XX) em docs/specs/: {open_questions}")
    print(f"Placeholders pendentes ([preencher] / _preencher_): {len(ph_warnings)}")
    print(f"Template extras/ presente: {'sim' if (root / 'extras').is_dir() else 'não'}")
    print(f"Módulo docs/data/ ativo: {'sim' if (root / 'docs/data').is_dir() else 'não'}")
    return 0


def cmd_clean_template(*, apply: bool) -> int:
    root = pathlib.Path.cwd()
    found = [rel for rel in TEMPLATE_ONLY_PATHS if (root / rel).exists()]
    if not found:
        print("Nenhum artefato exclusivo do template encontrado.")
        return 0

    for rel in found:
        target = root / rel
        if not apply:
            print(f"[dry-run] removeria: {rel}")
            continue
        if target.is_dir():
            shutil.rmtree(target)
        else:
            target.unlink()
        print(f"Removido: {rel}")

    if apply:
        scripts_dir = root / ".github/scripts"
        if scripts_dir.is_dir() and not any(scripts_dir.iterdir()):
            scripts_dir.rmdir()
            print("Removido diretório vazio: .github/scripts")
        readme = root / "README.md"
        if readme.is_file() and re.search(r"docs/examples|extras/", readme.read_text(encoding="utf-8")):
            print("LEMBRETE: substitua README.md pelo README do seu projeto antes de rodar `just check`.")
        print("Mantidos como guias opcionais: PLAYBOOK.md e checklists/ (remova manualmente se não usar).")
    else:
        if "extras" in found:
            print(
                "AVISO: se precisar de Dados/BI, Discovery ou DMN, rode `just add-data`, "
                "`just add-discovery` ou `just add-dmn` antes de `--apply`."
            )
        print("Nenhum arquivo removido. Rode com `--apply` para executar a limpeza.")
    return 0


def cmd_check(strict_prose: bool, strict_odcs: bool, strict_placeholders: bool = False) -> int:
    root = pathlib.Path.cwd()
    errors: list[str] = []
    warnings: list[str] = []
    infos: list[str] = []

    check_markdown_links(root, errors)
    check_forbidden_connectors(root, errors, warnings, strict_prose=strict_prose)
    check_placeholders(root, errors, warnings, strict_placeholders=strict_placeholders)
    check_sttm_csvs(root, errors)
    check_odcs_contracts(root, errors, infos, strict_odcs=strict_odcs)
    check_adr_index(root, errors)
    check_skills(root, errors)

    for info in infos:
        print(info)
    for warn in warnings:
        print(f"WARN: {warn}")
    if errors:
        print(f"\nFALHOU ({len(errors)} problema(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("OK: repositório aprovado em todas as verificações.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Automação e verificação do solo-spec-kit (stdlib pura).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name, help_text in (
        ("add-data", "Copia módulo opcional de Dados/BI (extras/data/) para docs/data/ e skill."),
        ("add-discovery", "Copia roteiro de entrevista (extras/discovery/) para docs/discovery/."),
        ("add-dmn", "Copia template DMN (extras/dmn/) para docs/specs/."),
    ):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("--dry-run", action="store_true", help="Mostra o que seria copiado sem alterar arquivos.")

    p_adr = sub.add_parser("new-adr", help="Cria novo ADR numerado e atualiza docs/adr/README.md.")
    p_adr.add_argument("title")
    p_adr.add_argument("--status", default="Proposed", choices=("Proposed", "Accepted", "Rejected"))
    p_adr.add_argument("--motivador", default="_preencher_", help="RNF ou requisito para o índice de ADRs.")

    p_spec = sub.add_parser("new-spec", help="Cria nova spec Just-in-Time.")
    p_spec.add_argument("name")

    p_dmn = sub.add_parser("new-dmn", help="Cria nova tabela de decisão (exige `add-dmn` antes).")
    p_dmn.add_argument("name")

    sub.add_parser("status", help="Exibe resumo de ADRs, perguntas abertas e placeholders.")

    p_clean = sub.add_parser(
        "clean-template",
        help="Remove artefatos exclusivos do template (dry-run por padrão; use --apply para remover).",
    )
    p_clean.add_argument("--apply", action="store_true", help="Executa a remoção efetiva dos artefatos listados.")

    p_check = sub.add_parser(
        "check",
        help="Valida links, âncoras, e/ou, placeholders, STTM CSV, ODCS básico, ADRs e skills.",
    )
    p_check.add_argument("--strict-prose", action="store_true", help="Falha também em avisos de 'e/ou' fora de specs/visão/glossário.")
    p_check.add_argument("--strict-odcs", action="store_true", help="Exige 'datacontract' CLI instalada no PATH.")
    p_check.add_argument("--strict-placeholders", action="store_true", help="Falha em '[preencher]' ou '_preencher_' fora de exemplos/templates.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.cmd.startswith("add-"):
        return cmd_add(args.cmd.removeprefix("add-"), dry_run=args.dry_run)
    if args.cmd == "new-adr":
        return cmd_new_adr(args.title, status=args.status, motivador=args.motivador)
    if args.cmd == "new-spec":
        return create_from_spec_template("_template-feature.md", args.name, "", ("[Nome da Feature]", "[Nome da fatia]"))
    if args.cmd == "new-dmn":
        return create_from_spec_template(
            "_template-rules-dmn.md", args.name, "-rules", ("[Nome da Política]",), hint="Rode `just add-dmn` primeiro."
        )
    if args.cmd == "status":
        return cmd_status()
    if args.cmd == "clean-template":
        return cmd_clean_template(apply=args.apply)
    if args.cmd == "check":
        return cmd_check(
            strict_prose=args.strict_prose,
            strict_odcs=args.strict_odcs,
            strict_placeholders=args.strict_placeholders,
        )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
