#!/usr/bin/env python3
"""Utilitário do solo-spec-kit v0.5 (stdlib pura): geração sob demanda, status e check."""

from __future__ import annotations

import argparse
import csv
import datetime
import json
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
TEMPLATES_DIR = pathlib.Path(".agents/skills/solo-spec-kit/templates")
STRICT_PROSE_PATHS = {
    "docs/01-VISION.md",
    "docs/02-GLOSSARY.md",
    "docs/03-ROADMAP.md",
    "docs/04-ARCHITECTURE.md",
    "docs/data/bus-matrix.md",
}

STAGE_DOCS: dict[str, pathlib.Path] = {
    "vision": pathlib.Path("docs/01-VISION.md"),
    "glossary": pathlib.Path("docs/02-GLOSSARY.md"),
    "architecture": pathlib.Path("docs/04-ARCHITECTURE.md"),
    "roadmap": pathlib.Path("docs/03-ROADMAP.md"),
}

STAGE_PREREQS: dict[str, tuple[str, ...]] = {
    "domain": ("vision",),
    "roadmap": ("vision", "glossary", "architecture"),
}

STATUS_RE = re.compile(r"^\s*-\s*\*\*Status:\*\*\s*`([^`]+)`", flags=re.MULTILINE)
OPEN_QUESTION_RE = re.compile(r"^\s*-\s*\[\s\]\s*\*\*P-\d+", flags=re.MULTILINE)
OPEN_MARKER_RE = re.compile(r"\[ABERTO\b[^\]]*\]", flags=re.IGNORECASE)


def slugify(text: str, fallback: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", norm).strip("-") or fallback


def heading_slug(heading_text: str) -> str:
    raw = heading_text.strip().lower()
    raw = re.sub(r"[^\w\s-]", "", raw)
    return re.sub(r"\s", "-", raw)


def _md_cell(text: str) -> str:
    return text.replace("|", r"\|")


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


def _is_under_templates(rel_posix: str) -> bool:
    prefix = TEMPLATES_DIR.as_posix().rstrip("/") + "/"
    return rel_posix.startswith(prefix)


def collect_md_files(root: pathlib.Path) -> list[pathlib.Path]:
    result: list[pathlib.Path] = []
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root)
        if set(rel.parts) & IGNORED_DIRS:
            continue
        if _is_under_templates(rel.as_posix()):
            continue
        result.append(p)
    return result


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


def _read_doc_status(path: pathlib.Path) -> str:
    if not path.is_file():
        return "não criado"
    m = STATUS_RE.search(path.read_text(encoding="utf-8"))
    return m.group(1) if m else "sem status"


def _check_stage_prereqs(root: pathlib.Path, stage: str, *, force: bool) -> int:
    pending: list[str] = []
    for key in STAGE_PREREQS.get(stage, ()):
        rel = STAGE_DOCS[key]
        status = _read_doc_status(root / rel)
        if status.lower() != "aprovado":
            pending.append(f"{rel.as_posix()} ({status})")
    if not pending:
        return 0
    joined = ", ".join(pending)
    if force:
        print(f"AVISO: avançando '{stage}' com --force; etapa(s) pendente(s): {joined}.", file=sys.stderr)
        return 0
    print(
        f"BLOQUEADO: para criar '{stage}', aprove antes: {joined}.\n"
        "Revise com o usuário, mude `- **Status:**` para `Aprovado` ou passe `--force` "
        "(ex.: protótipo/spike curto).",
        file=sys.stderr,
    )
    return 2


def _warn_if_vision_pending(root: pathlib.Path) -> None:
    rel = STAGE_DOCS["vision"]
    status = _read_doc_status(root / rel)
    if status.lower() != "aprovado":
        print(f"AVISO: {rel.as_posix()} está '{status}' — revise Gate 1 antes de aprofundar detalhes.", file=sys.stderr)


def _create_from_template(
    root: pathlib.Path,
    src_rel: str,
    dst_rel: str | pathlib.Path,
    *,
    dry_run: bool,
    replacements: tuple[tuple[str, str, int], ...] = (),
) -> bool:
    src = root / TEMPLATES_DIR / src_rel
    dst = root / dst_rel
    rel_dst = pathlib.Path(dst_rel).as_posix()
    if not src.is_file():
        sys.exit(f"Erro: template não encontrado em {(TEMPLATES_DIR / src_rel).as_posix()}.")
    if dst.exists():
        print(f"Pulado (já existe): {rel_dst}")
        return False
    if dry_run:
        print(f"[dry-run] criaria: {rel_dst}")
        return True
    text = src.read_text(encoding="utf-8")
    for old, new, count in replacements:
        text = text.replace(old, new, count)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(text, encoding="utf-8")
    print(f"Criado: {rel_dst}")
    return True


def cmd_new_vision(*, dry_run: bool) -> int:
    root = pathlib.Path.cwd()
    created = _create_from_template(root, "01-VISION.md", STAGE_DOCS["vision"], dry_run=dry_run)
    if created and not dry_run:
        print("Próximo passo: entreviste o usuário, substitua [ABERTO] e só avance após mudar Status para `Aprovado`.")
    return 0


def cmd_new_domain(*, dry_run: bool, force: bool) -> int:
    root = pathlib.Path.cwd()
    gate = _check_stage_prereqs(root, "domain", force=force)
    if gate != 0:
        return gate
    c1 = _create_from_template(root, "02-GLOSSARY.md", STAGE_DOCS["glossary"], dry_run=dry_run)
    c2 = _create_from_template(root, "04-ARCHITECTURE.md", STAGE_DOCS["architecture"], dry_run=dry_run)
    if (c1 or c2) and not dry_run:
        print("Próximo passo: revise termos/fronteiras/RNFs e marque `Aprovado` nos dois arquivos antes de `just new roadmap`.")
    return 0


def cmd_new_roadmap(*, dry_run: bool, force: bool) -> int:
    root = pathlib.Path.cwd()
    gate = _check_stage_prereqs(root, "roadmap", force=force)
    if gate != 0:
        return gate
    created = _create_from_template(root, "03-ROADMAP.md", STAGE_DOCS["roadmap"], dry_run=dry_run)
    if created and not dry_run:
        print("Próximo passo: separe Spikes/contratos de fatias verticais (1–3 dias) e marque `Aprovado` após revisão.")
    return 0


def cmd_new_spec(name: str, *, dry_run: bool) -> int:
    root = pathlib.Path.cwd()
    clean = name.strip()
    if not clean:
        sys.exit("Erro: informe um nome não vazio.")
    dst_rel = pathlib.Path("docs/specs") / f"{slugify(clean, 'feature')}.md"
    if (root / dst_rel).exists():
        sys.exit(f"Erro: arquivo já existe: {dst_rel.as_posix()}")
    _warn_if_vision_pending(root)
    _create_from_template(
        root,
        "spec-feature.md",
        dst_rel,
        dry_run=dry_run,
        replacements=(("[Nome da Feature]", clean, 1), ("[Nome da fatia]", clean, 1)),
    )
    return 0


def cmd_new_dmn(name: str, *, dry_run: bool) -> int:
    root = pathlib.Path.cwd()
    clean = name.strip()
    if not clean:
        sys.exit("Erro: informe um nome não vazio.")
    dst_rel = pathlib.Path("docs/specs") / f"{slugify(clean, 'politica')}-rules.md"
    if (root / dst_rel).exists():
        sys.exit(f"Erro: arquivo já existe: {dst_rel.as_posix()}")
    _warn_if_vision_pending(root)
    _create_from_template(
        root,
        "dmn/rules-dmn.md",
        dst_rel,
        dry_run=dry_run,
        replacements=(("[Nome da Política]", clean, 1),),
    )
    return 0


def cmd_new_adr(title: str, *, status: str = "Proposed", motivador: str = "", dry_run: bool = False) -> int:
    root = pathlib.Path.cwd()
    clean = title.strip()
    if not clean:
        sys.exit("Erro: informe um título não vazio.")
    clean_motivador = motivador.strip()

    adr_dir = root / "docs/adr"
    template_path = root / TEMPLATES_DIR / "adr-0000.md"
    if not template_path.is_file():
        sys.exit(f"Erro: template não encontrado em {(TEMPLATES_DIR / 'adr-0000.md').as_posix()}.")

    nums = [
        int(m.group(1))
        for p in (adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md") if adr_dir.is_dir() else ())
        if p.name != "0000-template.md" and (m := re.match(r"^(\d{4})-", p.name))
    ]
    next_num = f"{max(nums, default=0) + 1:04d}"
    target = adr_dir / f"{next_num}-{slugify(clean, 'decisao')}.md"
    if target.exists():
        sys.exit(f"Erro: arquivo já existe: {target.relative_to(root).as_posix()}")

    _warn_if_vision_pending(root)
    index_rel = pathlib.Path("docs/adr/README.md")
    if dry_run:
        if not (root / index_rel).exists():
            print(f"[dry-run] criaria: {index_rel.as_posix()}")
        print(f"[dry-run] criaria: {target.relative_to(root).as_posix()}")
        return 0

    _create_from_template(root, "adr-README.md", index_rel, dry_run=False)

    today = datetime.date.today().isoformat()
    text = template_path.read_text(encoding="utf-8")
    text = text.replace("[NNNN]", next_num, 1).replace("[Título curto da decisão]", clean, 1).replace("AAAA-MM-DD", today, 1)
    if status != "Proposed":
        text = text.replace("- **Status:** `Proposed`", f"- **Status:** `{status}`", 1)
    if clean_motivador:
        text = re.sub(
            r"(## Motivadores \(Decision Drivers\)\s*(?:<!--.*?-->\s*)?)- \[ \]",
            lambda m: f"{m.group(1)}- {clean_motivador}",
            text,
            count=1,
            flags=re.DOTALL,
        )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"Criado: {target.relative_to(root).as_posix()}")

    index_file = root / index_rel
    if index_file.is_file():
        idx_lines = index_file.read_text(encoding="utf-8").splitlines()
        idx_motivador = _md_cell(clean_motivador) if clean_motivador else "[ABERTO]"
        new_row = f"| `{next_num}` | [{_md_cell(clean)}](./{target.name}) | `{status}` | {today} | {idx_motivador} |"
        cleaned: list[str] = []
        insert_at = len(idx_lines)
        in_table = False
        for line in idx_lines:
            if line.startswith("| ID | Título |"):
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
        print(f"Índice atualizado: {index_rel.as_posix()}")
    return 0


def cmd_new_data(*, dry_run: bool) -> int:
    root = pathlib.Path.cwd()
    _warn_if_vision_pending(root)
    created = _create_from_template(root, "data/bus-matrix.md", "docs/data/bus-matrix.md", dry_run=dry_run)
    if created and not dry_run:
        print('Próximo passo: faça data profiling real e crie cada contrato com `just new contract "<nome>"`.')
    return 0


def cmd_new_contract(name: str, *, dry_run: bool) -> int:
    root = pathlib.Path.cwd()
    clean = name.strip()
    if not clean:
        sys.exit("Erro: informe um nome não vazio para o dataset/tabela.")
    slug = slugify(clean, "dataset")
    table_id = slug.replace("-", "_")
    _warn_if_vision_pending(root)
    if not (root / "docs/data/bus-matrix.md").is_file():
        print("AVISO: docs/data/bus-matrix.md ainda não existe — considere rodar `just new data` antes.", file=sys.stderr)

    contract_rel = pathlib.Path("docs/data/contracts") / f"{slug}.odcs.yaml"
    sttm_rel = pathlib.Path("docs/data") / f"sttm-{slug}.csv"
    _create_from_template(
        root,
        "data/data-contract.odcs.yaml",
        contract_rel,
        dry_run=dry_run,
        replacements=(("<slug>", table_id, -1), ("<nome>", json.dumps(clean, ensure_ascii=False), 1)),
    )
    _create_from_template(root, "data/sttm.csv", sttm_rel, dry_run=dry_run)
    return 0


def cmd_new_discovery(*, dry_run: bool) -> int:
    root = pathlib.Path.cwd()
    _warn_if_vision_pending(root)
    _create_from_template(root, "discovery/interview-script.md", "docs/discovery/interview-script.md", dry_run=dry_run)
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


def _data_dir(root: pathlib.Path) -> pathlib.Path | None:
    d = root / "docs/data"
    return d if d.is_dir() else None


def check_sttm_csvs(root: pathlib.Path, errors: list[str]) -> None:
    data_dir = _data_dir(root)
    if data_dir is None:
        return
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
    for line in lines:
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
    data_dir = _data_dir(root)
    if data_dir is None:
        return
    contracts = sorted(set(list(data_dir.rglob("*data-contract*.yaml")) + list(data_dir.rglob("*.odcs.yaml"))))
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


def _extract_odcs_property_names(text: str) -> list[str]:
    """Extrai schema[].properties[].name em stdlib pura (ignora quality[] e placeholders <...>)."""
    cols: list[str] = []
    in_schema = False
    props_indent: int | None = None
    item_indent: int | None = None
    in_nested_block = False
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        stripped = raw.strip()
        if indent == 0:
            in_schema = stripped.startswith("schema:")
            props_indent = None
            item_indent = None
            in_nested_block = False
            continue
        if not in_schema:
            continue
        if props_indent is not None and indent <= props_indent:
            props_indent = None
            item_indent = None
            in_nested_block = False
        if props_indent is None:
            if re.match(r"^properties\s*:", stripped):
                props_indent = indent
            continue
        if item_indent is None and stripped.startswith("- "):
            item_indent = indent
        if item_indent is None:
            continue
        if indent == item_indent and stripped.startswith("- "):
            in_nested_block = False
            m = re.match(r"^-\s+name\s*:\s*['\"]?([^'\"#\s]+)['\"]?", stripped)
            if m and not m.group(1).startswith("<"):
                cols.append(m.group(1))
        elif indent == item_indent + 2:
            if re.match(r"^name\s*:", stripped) and not in_nested_block:
                m = re.match(r"^name\s*:\s*['\"]?([^'\"#\s]+)['\"]?", stripped)
                if m and not m.group(1).startswith("<"):
                    cols.append(m.group(1))
            elif stripped.endswith(":"):
                in_nested_block = True
            else:
                in_nested_block = False
    return cols


def check_sttm_odcs_parity(root: pathlib.Path, errors: list[str]) -> None:
    data_dir = _data_dir(root)
    if data_dir is None:
        return
    contracts_dir = data_dir / "contracts"
    if not contracts_dir.is_dir():
        return
    for odcs_path in sorted(contracts_dir.glob("*.odcs.yaml")):
        slug = odcs_path.name.removesuffix(".odcs.yaml")
        sttm_path = data_dir / f"sttm-{slug}.csv"
        if not sttm_path.is_file():
            continue
        try:
            with sttm_path.open(newline="", encoding="utf-8") as fh:
                rows = list(csv.reader(fh, strict=True))
        except csv.Error:
            continue
        if len(rows) <= 1 or rows[0] != EXPECTED_STTM_HEADER:
            continue
        sttm_cols = [
            row[1].strip()
            for row in rows[1:]
            if len(row) == 12 and row[1].strip() and not row[1].strip().startswith("<")
        ]
        odcs_cols = _extract_odcs_property_names(odcs_path.read_text(encoding="utf-8"))
        if not sttm_cols or not odcs_cols:
            continue
        sttm_rel = sttm_path.relative_to(root).as_posix()
        odcs_rel = odcs_path.relative_to(root).as_posix()
        only_sttm = sorted(set(sttm_cols) - set(odcs_cols))
        only_odcs = sorted(set(odcs_cols) - set(sttm_cols))
        if len(sttm_cols) != len(set(sttm_cols)):
            dups = sorted({c for c in sttm_cols if sttm_cols.count(c) > 1})
            errors.append(f"[parity] {sttm_rel}: target_column duplicada ({', '.join(dups)})")
        if len(odcs_cols) != len(set(odcs_cols)):
            dups = sorted({c for c in odcs_cols if odcs_cols.count(c) > 1})
            errors.append(f"[parity] {odcs_rel}: propriedade duplicada em schema[].properties ({', '.join(dups)})")
        if only_sttm or only_odcs:
            parts: list[str] = []
            if only_sttm:
                parts.append(f"só no STTM: {', '.join(only_sttm)}")
            if only_odcs:
                parts.append(f"só no ODCS: {', '.join(only_odcs)}")
            errors.append(f"[parity] {sttm_rel} <-> {odcs_rel}: colunas divergentes ({'; '.join(parts)})")


def check_adr_index(root: pathlib.Path, errors: list[str]) -> None:
    adr_dir = root / "docs/adr"
    if not adr_dir.is_dir():
        return
    adrs = [p for p in sorted(adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md")) if p.name != "0000-template.md"]
    if not adrs:
        return
    index_file = adr_dir / "README.md"
    if not index_file.is_file():
        errors.append("[adr] docs/adr/README.md ausente, mas há ADRs na pasta")
        return
    index_text = index_file.read_text(encoding="utf-8")
    idx_lines = index_text.splitlines()
    for p in adrs:
        if p.name not in index_text:
            errors.append(f"[adr] {p.relative_to(root)} não está listado em docs/adr/README.md")
            continue
        file_status = _read_doc_status(p)
        if file_status == "sem status":
            continue
        for line in idx_lines:
            if p.name in line and line.lstrip().startswith("|"):
                cols = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
                if len(cols) >= 3:
                    idx_status = cols[2].strip("`").strip()
                    if idx_status and idx_status != file_status:
                        errors.append(
                            f"[adr:status] {p.relative_to(root).as_posix()}: Status '{file_status}' "
                            f"diverge de docs/adr/README.md ('{idx_status}')"
                        )
                break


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


def _count_adrs_by_status(root: pathlib.Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    adr_dir = root / "docs/adr"
    if not adr_dir.is_dir():
        return counts
    for p in sorted(adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md")):
        if p.name == "0000-template.md":
            continue
        status = _read_doc_status(p)
        counts[status] = counts.get(status, 0) + 1
    return counts


AGENTS_OPEN_FIELD_RE = re.compile(r"[:?]\*{0,2}\s*`?\[ABERTO\b[^\]]*\]`?", flags=re.IGNORECASE)


def _find_open_markers(root: pathlib.Path) -> list[str]:
    found: list[str] = []
    targets: list[pathlib.Path] = []
    agents = root / "AGENTS.md"
    if agents.is_file():
        targets.append(agents)
    docs_dir = root / "docs"
    if docs_dir.is_dir():
        for doc in sorted(docs_dir.rglob("*.md")):
            if doc.name == "0000-template.md" or doc.name.startswith("_"):
                continue
            targets.append(doc)
    for doc in targets:
        rel = doc.relative_to(root).as_posix()
        pattern = AGENTS_OPEN_FIELD_RE if rel == "AGENTS.md" else OPEN_MARKER_RE
        prose = "\n".join(iter_non_fenced_lines(doc.read_text(encoding="utf-8")))
        prose = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), prose, flags=re.DOTALL)
        for lineno, line in enumerate(prose.splitlines(), 1):
            for _ in pattern.findall(line):
                found.append(f"{rel}:{lineno}: {line.strip()[:100]}")
    return found


def _find_pending_stage_docs(root: pathlib.Path) -> list[str]:
    pending: list[str] = []
    for rel in STAGE_DOCS.values():
        path = root / rel
        if path.is_file():
            st = _read_doc_status(path)
            if st.lower() != "aprovado":
                pending.append(f"{rel.as_posix()} (Status: '{st}')")
    specs_dir = root / "docs/specs"
    if specs_dir.is_dir():
        for spec in sorted(specs_dir.glob("*.md")):
            if spec.name.startswith("_"):
                continue
            st = _read_doc_status(spec)
            if st.lower() != "aprovado":
                pending.append(f"{spec.relative_to(root).as_posix()} (Status: '{st}')")
    return pending


def cmd_status() -> int:
    root = pathlib.Path.cwd()
    stage_summary = ", ".join(f"{k}={_read_doc_status(root / p)}" for k, p in STAGE_DOCS.items())

    adr_counts = _count_adrs_by_status(root)
    adr_summary = ", ".join(f"{k}={v}" for k, v in sorted(adr_counts.items())) or "nenhum"

    open_questions = 0
    pending_specs = 0
    specs_dir = root / "docs/specs"
    if specs_dir.is_dir():
        for spec in sorted(specs_dir.glob("*.md")):
            if spec.name.startswith("_"):
                continue
            open_questions += len(OPEN_QUESTION_RE.findall(spec.read_text(encoding="utf-8")))
            if _read_doc_status(spec).lower() != "aprovado":
                pending_specs += 1

    open_markers = len(_find_open_markers(root))

    data_dir = _data_dir(root)
    if data_dir is None:
        data_summary = "inativo"
    else:
        n_contracts = len(set(list(data_dir.rglob("*data-contract*.yaml")) + list(data_dir.rglob("*.odcs.yaml"))))
        n_sttms = len(list(data_dir.rglob("*sttm*.csv")))
        data_summary = f"ativo ({n_contracts} contrato(s) ODCS, {n_sttms} STTM(s))"

    print(f"Etapas: {stage_summary}")
    print(f"ADRs: {adr_summary}")
    print(f"Specs em Rascunho/pendentes em docs/specs/: {pending_specs}")
    print(f"Perguntas abertas (P-XX) em docs/specs/: {open_questions}")
    print(f"Lacunas [ABERTO] (docs/ e AGENTS.md): {open_markers}")
    print(f"Dados (docs/data/): {data_summary}")
    return 0


def cmd_check(*, strict_prose: bool, strict_odcs: bool, strict_open: bool = False) -> int:
    root = pathlib.Path.cwd()
    errors: list[str] = []
    warnings: list[str] = []
    infos: list[str] = []

    check_markdown_links(root, errors)
    check_forbidden_connectors(root, errors, warnings, strict_prose=strict_prose)
    check_sttm_csvs(root, errors)
    check_odcs_contracts(root, errors, infos, strict_odcs=strict_odcs)
    check_sttm_odcs_parity(root, errors)
    check_adr_index(root, errors)
    check_skills(root, errors)
    if strict_open:
        for item in _find_open_markers(root):
            errors.append(f"[aberto] {item}")
        for item in _find_pending_stage_docs(root):
            errors.append(f"[status] {item}")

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
    parser = argparse.ArgumentParser(description="Automação e verificação do solo-spec-kit v0.5 (stdlib pura).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_new = sub.add_parser("new", help="Cria 1 artefato sob demanda (sem sobrescrever existentes).")
    new_sub = p_new.add_subparsers(dest="artifact", required=True)

    p_vision = new_sub.add_parser("vision", help="Cria docs/01-VISION.md (Etapa 1).")
    p_vision.add_argument("--dry-run", action="store_true")

    p_domain = new_sub.add_parser("domain", help="Cria docs/02-GLOSSARY.md e docs/04-ARCHITECTURE.md (exige Visão Aprovada).")
    p_domain.add_argument("--dry-run", action="store_true")
    p_domain.add_argument("--force", action="store_true", help="Ignora trava de etapa (ex.: protótipo/spike).")

    p_roadmap = new_sub.add_parser("roadmap", help="Cria docs/03-ROADMAP.md (exige Glossário e Arquitetura Aprovados).")
    p_roadmap.add_argument("--dry-run", action="store_true")
    p_roadmap.add_argument("--force", action="store_true", help="Ignora trava de etapa (ex.: protótipo/spike).")

    p_spec = new_sub.add_parser("spec", help="Cria nova spec Just-in-Time em docs/specs/<slug>.md.")
    p_spec.add_argument("name")
    p_spec.add_argument("--dry-run", action="store_true")

    p_adr = new_sub.add_parser("adr", help="Cria ADR numerado em docs/adr/ (e README.md na 1ª vez).")
    p_adr.add_argument("title")
    p_adr.add_argument("--status", default="Proposed", choices=("Proposed", "Accepted", "Rejected"))
    p_adr.add_argument("--motivador", default="", help="RNF ou requisito para o ADR e índice.")
    p_adr.add_argument("--dry-run", action="store_true")

    p_data = new_sub.add_parser("data", help="Cria docs/data/bus-matrix.md (módulo opcional de Dados/BI).")
    p_data.add_argument("--dry-run", action="store_true")

    p_contract = new_sub.add_parser("contract", help="Cria par neutro STTM + ODCS v3.2.0 em docs/data/.")
    p_contract.add_argument("name")
    p_contract.add_argument("--dry-run", action="store_true")

    p_discovery = new_sub.add_parser("discovery", help="Cria docs/discovery/interview-script.md.")
    p_discovery.add_argument("--dry-run", action="store_true")

    p_dmn = new_sub.add_parser("dmn", help="Cria tabela de decisão DMN em docs/specs/<slug>-rules.md.")
    p_dmn.add_argument("name")
    p_dmn.add_argument("--dry-run", action="store_true")

    sub.add_parser("status", help="Exibe resumo de etapas, ADRs, P-XX, [ABERTO] e contratos de dados.")

    p_check = sub.add_parser("check", help="Valida links, âncoras, e/ou, STTM, ODCS básico, ADRs e skills existentes.")
    p_check.add_argument("--strict-prose", action="store_true", help="Falha também em avisos de 'e/ou' fora de docs estruturais e specs.")
    p_check.add_argument("--strict-odcs", action="store_true", help="Exige 'datacontract' CLI instalada no PATH.")
    p_check.add_argument("--strict-open", action="store_true", help="Falha se houver [ABERTO] em docs/ ou AGENTS.md, ou etapas/specs não Aprovadas.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.cmd == "new":
        art = args.artifact
        if art == "vision":
            return cmd_new_vision(dry_run=args.dry_run)
        if art == "domain":
            return cmd_new_domain(dry_run=args.dry_run, force=args.force)
        if art == "roadmap":
            return cmd_new_roadmap(dry_run=args.dry_run, force=args.force)
        if art == "spec":
            return cmd_new_spec(args.name, dry_run=args.dry_run)
        if art == "adr":
            return cmd_new_adr(args.title, status=args.status, motivador=args.motivador, dry_run=args.dry_run)
        if art == "data":
            return cmd_new_data(dry_run=args.dry_run)
        if art == "contract":
            return cmd_new_contract(args.name, dry_run=args.dry_run)
        if art == "discovery":
            return cmd_new_discovery(dry_run=args.dry_run)
        if art == "dmn":
            return cmd_new_dmn(args.name, dry_run=args.dry_run)
        return 1
    if args.cmd == "status":
        return cmd_status()
    if args.cmd == "check":
        return cmd_check(strict_prose=args.strict_prose, strict_odcs=args.strict_odcs, strict_open=args.strict_open)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
