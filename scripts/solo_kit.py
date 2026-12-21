#!/usr/bin/env python3
"""Utilitário do solo-spec-kit: init seguro, geradores e verificação offline."""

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
from typing import Any

try:
    import yaml  # type: ignore[import-untyped]
except ModuleNotFoundError:  # pragma: no cover
    yaml = None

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

PROFILE_LABELS = {
    "proto": "Nível 1 — Protótipo / Spike",
    "product": "Nível 2 — Produto Solo / Portfólio",
    "data": "Nível 3 — Cliente Externo ou Dados / BI",
}

PROFILE_REMOVALS: dict[str, list[str]] = {
    "proto": [
        "docs/02-GLOSSARY.md",
        "docs/03-ROADMAP.md",
        "docs/04-ARCHITECTURE.md",
        "docs/adr",
        "docs/specs",
        "docs/data",
        "docs/discovery",
        ".agents/skills/solo-spec-kit/references/adr.md",
        ".agents/skills/solo-spec-kit/references/spec.md",
        ".agents/skills/solo-spec-kit/references/data-contract.md",
    ],
    "product": [
        "docs/data",
        "docs/discovery",
        ".agents/skills/solo-spec-kit/references/data-contract.md",
    ],
    "data": [],
}

IGNORED_DIRS = {".git", "referencias", "__pycache__", ".venv", "node_modules"}

# Caminhos ilustrativos (exemplos fictícios em prosa/Wiki) que não precisam existir no kit.
WIKI_ILLUSTRATIVE_PATHS = {
    "docs/adr/0001-usar-postgres.md",
    "docs/adr/0001-titulo.md",
    "docs/adr/0002-estrategia-multitenant.md",
    "docs/specs/calculo-frete.md",
    "docs/specs/minha-fatia.md",
    "docs/specs/calculo-comissao.md",
    "docs/specs/____.md",
    ".github/copilot-instructions.md",
}

REPO_PATH_PREFIXES = (
    "docs/",
    ".github/",
    "checklists/",
    "scripts/",
    ".agents/",
)
REPO_ROOT_FILES = {"AGENTS.md", "PLAYBOOK.md", "README.md", "justfile"}


def require_yaml() -> Any:
    if yaml is None:
        sys.exit("Erro: PyYAML não instalado. Instale com `pip install pyyaml` (ou use seu gerenciador Python).")
    return yaml


def slugify(text: str, fallback: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", norm).strip("-") or fallback


def heading_slug(heading_text: str) -> str:
    raw = heading_text.strip().lower()
    raw = re.sub(r"[^\w\s-]", "", raw)
    return re.sub(r"\s", "-", raw)


def collect_md_files(root: pathlib.Path) -> list[pathlib.Path]:
    result: list[pathlib.Path] = []
    for p in sorted(root.rglob("*.md")):
        rel_parts = set(p.relative_to(root).parts)
        if rel_parts & IGNORED_DIRS:
            continue
        result.append(p)
    return result


def collect_anchors(md_file: pathlib.Path) -> set[str]:
    anchors: set[str] = set()
    in_fence = False
    for line in md_file.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\s*```", line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if m:
            anchors.add(heading_slug(m.group(2)))
    return anchors


def strip_non_prose(text: str) -> str:
    """Remove blocos de código, code spans e comentários HTML preservando quebras de linha."""
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.DOTALL)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def has_uncommitted_docs_changes(root: pathlib.Path) -> list[str]:
    if not (root / ".git").exists():
        return []
    proc = subprocess.run(
        ["git", "status", "--porcelain", "--", "docs"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return []
    return [line for line in proc.stdout.splitlines() if line.strip()]


def remove_path(path: pathlib.Path, dry_run: bool, root: pathlib.Path) -> None:
    if not path.exists():
        return
    rel = path.relative_to(root)
    if dry_run:
        print(f"[dry-run] removeria: {rel}")
        return
    if path.is_dir():
        shutil.rmtree(path)
    else:
        path.unlink()
    print(f"Removido: {rel}")


def prune_agents_md(root: pathlib.Path, profile: str, dry_run: bool) -> None:
    agents = root / "AGENTS.md"
    if not agents.is_file():
        return
    original = agents.read_text(encoding="utf-8")
    lines = original.splitlines()
    new_lines: list[str] = []
    label = PROFILE_LABELS[profile]
    for line in lines:
        if line.startswith("- **Perfil ativo:**"):
            line = f"- **Perfil ativo:** `{label}`"
        elif line.startswith("- [") and "](" in line:
            m = re.search(r"\]\(\./([^)#]+)", line)
            if m and not (root / m.group(1)).exists():
                continue
        elif line.startswith("| ") and "](./.agents/skills/" in line:
            m = re.search(r"\]\(\./([^)#]+)", line)
            if m and not (root / m.group(1)).exists():
                continue
        elif "docs/02-GLOSSARY.md" in line and not (root / "docs/02-GLOSSARY.md").exists():
            line = re.sub(r"\[([^\]]+)\]\(\./docs/02-GLOSSARY\.md\)", r"`\1` *(se existir no perfil)*", line)
        new_lines.append(line)
    updated = "\n".join(new_lines) + "\n"
    if updated != original:
        if dry_run:
            print("[dry-run] atualizaria: AGENTS.md (perfil e links ativos)")
        else:
            agents.write_text(updated, encoding="utf-8")
            print("Atualizado: AGENTS.md")


def prune_skill_md(root: pathlib.Path, dry_run: bool) -> None:
    skill = root / ".agents/skills/solo-spec-kit/SKILL.md"
    if not skill.is_file():
        return
    original = skill.read_text(encoding="utf-8")
    new_lines: list[str] = []
    for line in original.splitlines():
        if line.startswith("| ") and "](./references/" in line:
            m = re.search(r"\]\(\./([^)#]+)", line)
            if m and not (skill.parent / m.group(1)).exists():
                continue
        new_lines.append(line)
    updated = "\n".join(new_lines) + "\n"
    if updated != original:
        if dry_run:
            print("[dry-run] atualizaria: .agents/skills/solo-spec-kit/SKILL.md (referências ativas)")
        else:
            skill.write_text(updated, encoding="utf-8")
            print("Atualizado: .agents/skills/solo-spec-kit/SKILL.md")


def deactivate_dead_links(root: pathlib.Path, targets: list[pathlib.Path], dry_run: bool) -> None:
    """Converte links locais para arquivos ou âncoras removidas em texto simples."""
    anchor_cache = {p.resolve(): collect_anchors(p) for p in collect_md_files(root)}
    for doc in targets:
        if not doc.is_file():
            continue
        original = doc.read_text(encoding="utf-8")

        def repl(match: re.Match[str]) -> str:
            text, target = match.group(1), match.group(2).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                return match.group(0)
            path_part, anchor = target.split("#", 1) if "#" in target else (target, None)
            resolved = doc.resolve() if not path_part else (doc.parent / path_part).resolve()
            if not resolved.exists():
                return f"{text} *(módulo não ativo neste perfil)*"
            if anchor and resolved.suffix == ".md":
                if anchor not in anchor_cache.get(resolved, set()):
                    return f"{text} *(seção não ativa neste perfil)*"
            return match.group(0)

        updated = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, original)
        if updated != original:
            rel = doc.relative_to(root)
            if dry_run:
                print(f"[dry-run] limparia links inativos em: {rel}")
            else:
                doc.write_text(updated, encoding="utf-8")
                print(f"Atualizado: {rel}")


def prune_quality_gates(root: pathlib.Path, profile: str, dry_run: bool) -> None:
    gates = root / "checklists/quality-gates.md"
    if not gates.is_file():
        return
    if profile == "data":
        return

    original = gates.read_text(encoding="utf-8")
    if profile == "product":
        lines = [l for l in original.splitlines() if "docs/data/" not in l and "STTM" not in l]
        updated = "\n".join(lines) + "\n"
    else:  # proto
        updated = """# Checklist de Qualidade (Nível 1 — Protótipo / Spike)

<!-- Checklists binários (passa / não passa). Com cliente externo, Gates 1, 4 e 6 exigem aceite explícito. -->

## Portões de Saída Ativos

### Gate 1 — Enquadramento
- [ ] Problema, usuário-alvo e 1–3 critérios de sucesso mensuráveis estão em [`docs/01-VISION.md`](../docs/01-VISION.md).
- [ ] Há lista explícita de **Non-Goals** e restrições reais (custo, tempo/semana, prazo). *(Validar com cliente, se houver.)*

### Gate 4 — Especificação na Issue
- [ ] Fatia não trivial tem exemplos concretos (`Dado / Quando / Então`) sem passos de tela. *(Validar com cliente, se houver.)*
- [ ] Não restam perguntas bloqueantes abertas; entrada, saída e erro estão explícitos.

### Gate 6 — Verificação
- [ ] Os exemplos da Issue viraram testes automatizados verdes. *(Homologar com cliente, se houver.)*
- [ ] `just check` passou sem erros.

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

## Regras Rápidas de Redação

- **Evite termos vagos (substitua por número/condição):** _rápido, intuitivo, adequado, fácil, simples, robusto, escalável, otimizado, conforme apropriado, vários_.
- **Uma obrigação por linha:** quebre regras compostas em frases atômicas.
- **Sem `e/ou`:** divida em duas regras separadas.
- **Sem pronomes indefinidos** (_isso, ele, aquilo_): nomeie o sujeito.

## Checklist INVEST (para Fatias Verticais)

- [ ] **I**ndependent — entregável sem depender de outra fatia inacabada.
- [ ] **N**egotiable — foca no resultado, não em detalhe prematuro de tela/código.
- [ ] **V**aluable — gera comportamento observável para usuário ou validação de risco.
- [ ] **E**stimable — escopo compreendido o suficiente para prever esforço.
- [ ] **S**mall / Scalable — cabe em 1–3 dias (ou use **SPIDR** para fatiar).
- [ ] **T**estable — há exemplo objetivo para provar que funciona.
"""
    if updated != original:
        if dry_run:
            print("[dry-run] atualizaria: checklists/quality-gates.md")
        else:
            gates.write_text(updated, encoding="utf-8")
            print("Atualizado: checklists/quality-gates.md")


def prune_issue_and_pr_templates(root: pathlib.Path, profile: str, dry_run: bool) -> None:
    removed_markers_by_profile = {
        "proto": ("docs/02-GLOSSARY.md", "docs/04-ARCHITECTURE.md", "docs/adr/", "docs/data/", "docs/specs/", "docs/03-ROADMAP.md"),
        "product": ("docs/data/",),
        "data": (),
    }
    markers = removed_markers_by_profile[profile]
    if not markers:
        return

    pr_tpl = root / ".github/PULL_REQUEST_TEMPLATE.md"
    if pr_tpl.is_file():
        original = pr_tpl.read_text(encoding="utf-8")
        lines = [l for l in original.splitlines() if not any(m in l for m in markers)]
        updated = "\n".join(lines) + "\n"
        if updated != original:
            if dry_run:
                print("[dry-run] atualizaria: .github/PULL_REQUEST_TEMPLATE.md")
            else:
                pr_tpl.write_text(updated, encoding="utf-8")
                print("Atualizado: .github/PULL_REQUEST_TEMPLATE.md")

    y = require_yaml()
    for form_name in ("vertical-slice.yml", "spike.yml"):
        form_path = root / ".github/ISSUE_TEMPLATE" / form_name
        if not form_path.is_file():
            continue
        data = y.safe_load(form_path.read_text(encoding="utf-8"))
        changed = False
        new_body = []
        for item in data.get("body", []):
            attrs = item.get("attributes", {})
            if item.get("type") == "checkboxes" and isinstance(attrs.get("options"), list):
                kept = [opt for opt in attrs["options"] if not any(m in opt.get("label", "") for m in markers)]
                if len(kept) != len(attrs["options"]):
                    attrs["options"] = kept
                    changed = True
            elif item.get("id") == "spec" and profile == "proto":
                changed = True
                continue
            new_body.append(item)
        if changed:
            data["body"] = new_body
            rendered = y.safe_dump(data, allow_unicode=True, sort_keys=False)
            if dry_run:
                print(f"[dry-run] atualizaria: .github/ISSUE_TEMPLATE/{form_name}")
            else:
                form_path.write_text(rendered, encoding="utf-8")
                print(f"Atualizado: .github/ISSUE_TEMPLATE/{form_name}")


def write_project_readme(root: pathlib.Path, profile: str, dry_run: bool) -> None:
    label = PROFILE_LABELS[profile]
    doc_lines = ["- [`docs/01-VISION.md`](./docs/01-VISION.md) — problema, métricas, É/Não É/Faz/Não Faz e Non-Goals"]
    for rel, desc in [
        ("docs/02-GLOSSARY.md", "vocabulário único do domínio"),
        ("docs/03-ROADMAP.md", "espinha dorsal, corte do MVP e Icebox"),
        ("docs/04-ARCHITECTURE.md", "diagrama, fronteiras, metas de qualidade e Runbook mínimo"),
        ("docs/adr/README.md", "índice de decisões arquiteturais (regra dos 3 meses)"),
        ("docs/specs/_template-feature.md", "templates de specs e tabelas de decisão sob demanda"),
        ("docs/data/bus-matrix.md", "Matriz Bus, KPIs, STTM e contrato ODCS v3.2.0"),
        ("docs/discovery/interview-script.md", "roteiro de entrevista e observação"),
    ]:
        if (root / rel).exists():
            doc_lines.append(f"- [`{rel}`](./{rel}) — {desc}")

    commands = ["just check                    # valida links, higiene textual, skills (e STTM/ODCS se ativos)"]
    if (root / "docs/adr/0000-template.md").exists():
        commands.append('just new-adr "Titulo"         # cria ADR e atualiza docs/adr/README.md')
    if (root / "docs/specs/_template-feature.md").exists():
        commands.append('just new-spec "Nome"          # cria spec Just-in-Time')
    if (root / "docs/specs/_template-rules-dmn.md").exists():
        commands.append('just new-dmn "Politica"       # cria tabela de decisão (DMN)')

    readme_text = (
        "# [Nome do Projeto]\n\n"
        "> _Preencha em 1–2 frases o problema que este projeto resolve._\n\n"
        f"- **Perfil de documentação:** `{label}`\n"
        "- **Instruções para agentes de IA:** [`AGENTS.md`](./AGENTS.md)\n"
        "- **Guia do fluxo e comandos:** [`PLAYBOOK.md`](./PLAYBOOK.md)\n"
        "- **Checklists de saída:** [`checklists/quality-gates.md`](./checklists/quality-gates.md)\n\n"
        "## Documentação Ativa\n\n"
        + "\n".join(doc_lines)
        + "\n\n## Comandos Úteis\n\n```bash\n"
        + "\n".join(commands)
        + "\n```\n\n"
        "## Setup Local\n\n"
        "_(Preencha quando houver código: dependências, variáveis de ambiente e comando de testes.)_\n"
    )
    if dry_run:
        print("[dry-run] substituiria: README.md (stub limpo do projeto)")
    else:
        (root / "README.md").write_text(readme_text, encoding="utf-8")
        print("Atualizado: README.md (stub do projeto)")


def cmd_init(args: argparse.Namespace) -> int:
    root = pathlib.Path.cwd()
    profile = args.profile
    dry_run = args.dry_run

    dirty = has_uncommitted_docs_changes(root)
    if dirty and not args.force and not dry_run:
        print("Erro: existem alterações não commitadas em docs/. Operação cancelada para evitar perda de dados:", file=sys.stderr)
        for line in dirty:
            print(f"  {line}", file=sys.stderr)
        print("Revise/commite suas alterações ou rode novamente com `--force`.", file=sys.stderr)
        return 1
    if dirty and dry_run:
        print("[dry-run] aviso: há alterações não commitadas em docs/ (sem --force a execução real abortaria).")

    targets = list(PROFILE_REMOVALS[profile])
    if not args.keep_examples:
        targets.append("docs/examples")

    for rel in targets:
        remove_path(root / rel, dry_run=dry_run, root=root)

    link_targets = [
        root / "PLAYBOOK.md",
        root / "AGENTS.md",
        *sorted((root / ".agents/skills").glob("*/SKILL.md")),
        *sorted((root / ".agents/skills").glob("*/references/*.md")),
    ]
    if dry_run:
        print(f"[dry-run] aplicaria ajustes de consistência para: {PROFILE_LABELS[profile]}")
        prune_agents_md(root, profile, dry_run=True)
        prune_skill_md(root, dry_run=True)
        prune_quality_gates(root, profile, dry_run=True)
        prune_issue_and_pr_templates(root, profile, dry_run=True)
        write_project_readme(root, profile, dry_run=True)
        deactivate_dead_links(root, link_targets, dry_run=True)
        return 0

    prune_agents_md(root, profile, dry_run=False)
    prune_skill_md(root, dry_run=False)
    prune_quality_gates(root, profile, dry_run=False)
    prune_issue_and_pr_templates(root, profile, dry_run=False)
    write_project_readme(root, profile, dry_run=False)
    deactivate_dead_links(root, link_targets, dry_run=False)

    print(f"\nPerfil {PROFILE_LABELS[profile]} pronto.")
    print("Próximo passo: preencha AGENTS.md e docs/01-VISION.md (rode `just check` ao finalizar).")
    if profile == "data":
        print("Lembrete Nível 3: Gates 1, 4 e 6 exigem aceite explícito quando houver cliente externo.")
    return 0


def cmd_new_adr(args: argparse.Namespace) -> int:
    root = pathlib.Path.cwd()
    title = args.title.strip()
    if not title:
        sys.exit("Erro: informe um título não vazio.")
    adr_dir = root / "docs/adr"
    template = adr_dir / "0000-template.md"
    if not template.is_file():
        sys.exit(f"Erro: template não encontrado em {template.relative_to(root)}.")

    nums = [
        int(m.group(1))
        for p in adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md")
        if p.name != "0000-template.md" and (m := re.match(r"^(\d{4})-", p.name))
    ]
    next_num = f"{max(nums, default=0) + 1:04d}"
    slug = slugify(title, "decisao")
    target = adr_dir / f"{next_num}-{slug}.md"
    if target.exists():
        sys.exit(f"Erro: arquivo já existe: {target.relative_to(root)}")

    today = datetime.date.today().isoformat()
    text = template.read_text(encoding="utf-8")
    text = text.replace("[NNNN]", next_num, 1)
    text = text.replace("[Título curto da decisão]", title, 1)
    text = text.replace("AAAA-MM-DD", today, 1)
    target.write_text(text, encoding="utf-8")
    print(f"Criado: {target.relative_to(root)}")

    index_file = adr_dir / "README.md"
    if index_file.is_file():
        idx_lines = index_file.read_text(encoding="utf-8").splitlines()
        new_row = f"| `{next_num}` | [{title}](./{target.name}) | `Proposed` | {today} | _preencher_ |"
        # Remove linha em branco final da tabela placeholder se existir, e insere no fim da tabela
        cleaned: list[str] = []
        insert_at = len(idx_lines)
        in_table = False
        for line in idx_lines:
            if line.startswith("| `0000` |"):
                in_table = True
                cleaned.append(line)
                insert_at = len(cleaned)
                continue
            if in_table and re.fullmatch(r"\|\s*\|\s*\|\s*\|\s*\|\s*\|", line.strip()):
                continue
            if in_table and line.startswith("|"):
                cleaned.append(line)
                insert_at = len(cleaned)
                continue
            if in_table and not line.startswith("|"):
                in_table = False
            cleaned.append(line)
        cleaned.insert(insert_at, new_row)
        index_file.write_text("\n".join(cleaned) + "\n", encoding="utf-8")
        print(f"Índice atualizado: {index_file.relative_to(root)}")
    return 0


def create_from_spec_template(template_name: str, name: str, suffix: str, placeholders: tuple[str, ...]) -> int:
    root = pathlib.Path.cwd()
    clean_name = name.strip()
    if not clean_name:
        sys.exit("Erro: informe um nome não vazio.")
    specs_dir = root / "docs/specs"
    template = specs_dir / template_name
    if not template.is_file():
        sys.exit(f"Erro: template não encontrado em {template.relative_to(root)}.")
    slug = slugify(clean_name, "feature")
    target = specs_dir / f"{slug}{suffix}.md"
    if target.exists():
        sys.exit(f"Erro: arquivo já existe: {target.relative_to(root)}")
    text = template.read_text(encoding="utf-8")
    for ph in placeholders:
        text = text.replace(ph, clean_name, 1)
    target.write_text(text, encoding="utf-8")
    print(f"Criado: {target.relative_to(root)}")
    return 0


def check_markdown_links(root: pathlib.Path, errors: list[str], label: str) -> None:
    md_files = collect_md_files(root)
    anchor_cache = {p.resolve(): collect_anchors(p) for p in md_files}
    for md in md_files:
        content = strip_non_prose(md.read_text(encoding="utf-8"))
        # Preserva links reais em comentários? Não: checa apenas conteúdo visível renderizado.
        for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", content):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, anchor = target.split("#", 1) if "#" in target else (target, None)
            if not path_part:
                resolved = md.resolve()
            else:
                resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"[{label}:link] {md.relative_to(root)} -> '{target}' (arquivo não encontrado)")
            elif anchor and resolved.suffix == ".md":
                if anchor not in anchor_cache.get(resolved, set()):
                    errors.append(f"[{label}:ancora] {md.relative_to(root)} -> '{target}' (âncora '#{anchor}' inexistente)")


def check_forbidden_connectors(root: pathlib.Path, errors: list[str]) -> None:
    for md in collect_md_files(root):
        prose = strip_non_prose(md.read_text(encoding="utf-8"))
        for lineno, line in enumerate(prose.splitlines(), 1):
            if re.search(r"\be/ou\b", line, flags=re.IGNORECASE):
                errors.append(f"[texto:e/ou] {md.relative_to(root)}:{lineno}: {line.strip()[:100]}")


def check_sttm_csvs(root: pathlib.Path, errors: list[str]) -> None:
    data_dir = root / "docs/data"
    if not data_dir.is_dir():
        return
    for csv_path in sorted(data_dir.rglob("*sttm*.csv")):
        try:
            with csv_path.open(newline="", encoding="utf-8") as fh:
                rows = list(csv.reader(fh, strict=True))
        except csv.Error as exc:
            errors.append(f"[sttm] {csv_path.relative_to(root)}: CSV inválido ({exc})")
            continue
        if not rows:
            errors.append(f"[sttm] {csv_path.relative_to(root)}: arquivo vazio")
            continue
        if rows[0] != EXPECTED_STTM_HEADER:
            errors.append(
                f"[sttm] {csv_path.relative_to(root)}: cabeçalho divergente ({len(rows[0])} colunas; esperado {EXPECTED_STTM_HEADER})"
            )
            continue
        for idx, row in enumerate(rows[1:], 2):
            if len(row) != 12:
                errors.append(f"[sttm] {csv_path.relative_to(root)}:{idx}: {len(row)} colunas (esperado 12)")


def check_odcs_contracts(root: pathlib.Path, errors: list[str], infos: list[str], strict_odcs: bool) -> None:
    data_dir = root / "docs/data"
    if not data_dir.is_dir():
        return
    contracts = sorted(
        set(data_dir.rglob("*data-contract*.yaml")) | set(data_dir.rglob("*.odcs.yaml"))
    )
    if not contracts:
        return
    y = require_yaml()
    datacontract_bin = shutil.which("datacontract")
    if not datacontract_bin:
        msg = "INFO: datacontract CLI ausente — validação estrutural offline concluída."
        if strict_odcs:
            errors.append(f"[odcs] --strict-odcs exige 'datacontract' CLI no PATH.")
        else:
            infos.append(msg)

    for path in contracts:
        rel = path.relative_to(root)
        try:
            doc = y.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"[odcs] {rel}: YAML inválido ({exc})")
            continue
        if not isinstance(doc, dict):
            errors.append(f"[odcs] {rel}: raiz YAML precisa ser objeto")
            continue
        for req in ("apiVersion", "kind", "id", "name", "version", "status", "team", "schema"):
            if req not in doc:
                errors.append(f"[odcs] {rel}: chave obrigatória ausente '{req}'")
        if doc.get("apiVersion") != "v3.2.0":
            errors.append(f"[odcs] {rel}: apiVersion deve ser 'v3.2.0' (encontrado {doc.get('apiVersion')!r})")
        if doc.get("kind") != "DataContract":
            errors.append(f"[odcs] {rel}: kind deve ser 'DataContract' (encontrado {doc.get('kind')!r})")

        team = doc.get("team")
        if not isinstance(team, dict) or not team.get("name") or not isinstance(team.get("members"), list) or not team["members"]:
            errors.append(f"[odcs] {rel}: 'team' deve ser objeto com 'name' e lista não vazia 'members'")

        schema = doc.get("schema")
        if not isinstance(schema, list) or not schema:
            errors.append(f"[odcs] {rel}: 'schema' deve ser lista não vazia")
        else:
            for ti, table in enumerate(schema):
                if not isinstance(table, dict) or not table.get("name") or not isinstance(table.get("properties"), list):
                    errors.append(f"[odcs] {rel}: schema[{ti}] precisa de 'name' e lista 'properties'")
                    continue
                for qi, qrule in enumerate(table.get("quality") or []):
                    if isinstance(qrule, dict) and "column" in qrule:
                        errors.append(
                            f"[odcs] {rel}: schema[{ti}].quality[{qi}] usa 'column:' no nível da tabela — mova para properties[].quality[]"
                        )
                for pi, prop in enumerate(table["properties"]):
                    if not isinstance(prop, dict) or not prop.get("name"):
                        errors.append(f"[odcs] {rel}: schema[{ti}].properties[{pi}] sem 'name'")
                        continue
                    for qi, qrule in enumerate(prop.get("quality") or []):
                        if not isinstance(qrule, dict):
                            errors.append(f"[odcs] {rel}: qualidade inválida em {prop['name']}[{qi}]")
                            continue
                        if qrule.get("type") == "library" and qrule.get("metric") == "invalidValues":
                            arg = qrule.get("arguments")
                            if not isinstance(arg, dict) or not isinstance(arg.get("validValues"), list) or not arg["validValues"]:
                                errors.append(
                                    f"[odcs] {rel}: {prop['name']} invalidValues exige 'arguments.validValues' (lista não vazia)"
                                )

        for si, sla in enumerate(doc.get("slaProperties") or []):
            if not isinstance(sla, dict) or "property" not in sla or "value" not in sla:
                errors.append(f"[odcs] {rel}: slaProperties[{si}] exige 'property' e 'value'")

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
        if p.name == "0000-template.md":
            continue
        if p.name not in index_text:
            errors.append(f"[adr] {p.relative_to(root)} não está listado em docs/adr/README.md")


def check_skills(root: pathlib.Path, errors: list[str]) -> None:
    skills_dir = root / ".agents/skills"
    if not skills_dir.is_dir():
        return
    y = require_yaml()
    for skill_file in sorted(skills_dir.glob("*/SKILL.md")):
        rel = skill_file.relative_to(root)
        text = skill_file.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
        if not m:
            errors.append(f"[skill] {rel}: frontmatter YAML ausente")
            continue
        try:
            meta = y.safe_load(m.group(1))
        except Exception as exc:
            errors.append(f"[skill] {rel}: frontmatter YAML inválido ({exc})")
            continue
        if not isinstance(meta, dict) or not meta.get("name") or not meta.get("description"):
            errors.append(f"[skill] {rel}: frontmatter exige 'name' e 'description'")
            continue
        if meta["name"] != skill_file.parent.name:
            errors.append(f"[skill] {rel}: name '{meta['name']}' difere da pasta '{skill_file.parent.name}'")


def check_wiki(repo_root: pathlib.Path, wiki_path: pathlib.Path, errors: list[str]) -> None:
    if not wiki_path.is_dir():
        errors.append(f"[wiki] diretório não encontrado: {wiki_path}")
        return
    pages = {p.stem: p for p in sorted(wiki_path.glob("*.md"))}
    anchor_cache = {stem: collect_anchors(p) for stem, p in pages.items()}

    for stem, page in pages.items():
        text = page.read_text(encoding="utf-8")
        prose = strip_non_prose(text)
        # Links internos da Wiki: [texto](Pagina#ancora)
        for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", prose):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            page_name, anchor = target.split("#", 1) if "#" in target else (target, None)
            if page_name not in pages:
                errors.append(f"[wiki:link] {page.name} -> '{target}' (página inexistente)")
            elif anchor and anchor not in anchor_cache[page_name]:
                errors.append(f"[wiki:ancora] {page.name} -> '{target}' (âncora '#{anchor}' inexistente)")

        # Caminhos concretos do repositório citados em backticks na Wiki
        for m in re.finditer(r"`([^`\n]+)`", text):
            token = m.group(1).strip().rstrip("/")
            if any(ch in token for ch in ("*", "<", ">", " ", "{", "}")):
                continue
            if token in WIKI_ILLUSTRATIVE_PATHS:
                continue
            if token in REPO_ROOT_FILES or token.startswith(REPO_PATH_PREFIXES):
                if not (repo_root / token).exists():
                    errors.append(f"[wiki:path] {page.name} cita '{token}', ausente no repositório principal")


def cmd_check(args: argparse.Namespace) -> int:
    root = pathlib.Path.cwd()
    errors: list[str] = []
    infos: list[str] = []

    check_markdown_links(root, errors, label="repo")
    check_forbidden_connectors(root, errors)
    check_sttm_csvs(root, errors)
    check_odcs_contracts(root, errors, infos, strict_odcs=args.strict_odcs)
    check_adr_index(root, errors)
    check_skills(root, errors)

    if args.wiki:
        check_wiki(root, pathlib.Path(args.wiki), errors)

    for info in infos:
        print(info)

    if errors:
        print(f"\nFALHOU ({len(errors)} problema(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    scope = "repositório + Wiki" if args.wiki else "repositório"
    print(f"OK: {scope} aprovado em todas as verificações.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Automação e verificação do solo-spec-kit.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Configura o perfil de rigor com trava de segurança e poda de referências.")
    p_init.add_argument("profile", choices=("proto", "product", "data"))
    p_init.add_argument("--dry-run", action="store_true", help="Mostra o que seria alterado sem modificar arquivos.")
    p_init.add_argument("--force", action="store_true", help="Permite executar mesmo com alterações não commitadas em docs/.")
    p_init.add_argument("--keep-examples", action="store_true", help="Mantém docs/examples/ no projeto.")

    p_adr = sub.add_parser("new-adr", help="Cria novo ADR numerado e atualiza docs/adr/README.md.")
    p_adr.add_argument("title")

    p_spec = sub.add_parser("new-spec", help="Cria nova spec Just-in-Time.")
    p_spec.add_argument("name")

    p_dmn = sub.add_parser("new-dmn", help="Cria nova tabela de decisão (DMN).")
    p_dmn.add_argument("name")

    p_check = sub.add_parser("check", help="Valida links, higiene textual, CSV STTM, contratos ODCS, ADRs e skills.")
    p_check.add_argument("--strict-odcs", action="store_true", help="Exige 'datacontract' CLI instalada no PATH.")
    p_check.add_argument("--wiki", help="Caminho local do repositório Wiki para validar links e caminhos citados.")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.cmd == "init":
        return cmd_init(args)
    if args.cmd == "new-adr":
        return cmd_new_adr(args)
    if args.cmd == "new-spec":
        return create_from_spec_template("_template-feature.md", args.name, "", ("[Nome da Feature]", "[Nome da fatia]"))
    if args.cmd == "new-dmn":
        return create_from_spec_template("_template-rules-dmn.md", args.name, "-rules", ("[Nome da Política]",))
    if args.cmd == "check":
        return cmd_check(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
