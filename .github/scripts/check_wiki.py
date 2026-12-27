#!/usr/bin/env python3
"""Validador de manutenção da Wiki externa do solo-spec-kit (stdlib pura)."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT_DIR = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR / "scripts"))

from solo_kit import collect_anchors, strip_non_prose  # noqa: E402

REPO_PATH_PREFIXES = (
    "docs/",
    "extras/",
    ".github/",
    "checklists/",
    "scripts/",
    "tests/",
    ".agents/",
)
REPO_ROOT_FILES = {
    "AGENTS.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "PLAYBOOK.md",
    "README.md",
    "justfile",
}

# Caminhos ilustrativos (exemplos fictícios citados em prosa na Wiki) que não precisam existir.
WIKI_ILLUSTRATIVE_PATHS = {
    "docs/adr/0001-usar-postgres.md",
    "docs/adr/0001-titulo.md",
    "docs/adr/0002-estrategia-multitenant.md",
    "docs/specs/calculo-frete.md",
    "docs/specs/minha-fatia.md",
    "docs/specs/calculo-comissao.md",
    "docs/specs/____.md",
    "docs/data/",
    "docs/data/bus-matrix.md",
    "docs/data/sttm-template.csv",
    "docs/data/data-contract-template.yaml",
    "docs/data/_templates/sttm-template.csv",
    "docs/data/_templates/data-contract-template.yaml",
    "docs/discovery/interview-script.md",
    "docs/specs/_template-rules-dmn.md",
    ".github/copilot-instructions.md",
    "CLAUDE.md",
    ".claude/skills/",
}


def check_wiki(repo_root: pathlib.Path, wiki_path: pathlib.Path) -> list[str]:
    errors: list[str] = []
    if not wiki_path.is_dir():
        return [f"[wiki] diretório não encontrado: {wiki_path}"]

    pages = {p.stem: p for p in sorted(wiki_path.glob("*.md"))}
    anchor_cache = {stem: collect_anchors(p) for stem, p in pages.items()}

    for page in pages.values():
        text = page.read_text(encoding="utf-8")
        prose = strip_non_prose(text)

        for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", prose):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            page_name, anchor = target.split("#", 1) if "#" in target else (target, None)
            if page_name not in pages:
                errors.append(f"[wiki:link] {page.name} -> '{target}' (página inexistente)")
            elif anchor and anchor not in anchor_cache[page_name]:
                errors.append(f"[wiki:ancora] {page.name} -> '{target}' (âncora '#{anchor}' inexistente)")

        for m in re.finditer(r"`([^`\n]+)`", text):
            token = m.group(1).strip().rstrip("/")
            if any(ch in token for ch in ("*", "<", ">", " ", "{", "}")):
                continue
            if token in WIKI_ILLUSTRATIVE_PATHS or (token + "/") in WIKI_ILLUSTRATIVE_PATHS:
                continue
            if token in REPO_ROOT_FILES or token.startswith(REPO_PATH_PREFIXES):
                if not (repo_root / token).exists():
                    errors.append(f"[wiki:path] {page.name} cita '{token}', ausente no repositório principal")

    return errors


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit("Uso: python3 .github/scripts/check_wiki.py <caminho-da-wiki> [caminho-do-repo]")
    wiki_path = pathlib.Path(sys.argv[1]).resolve()
    repo_root = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) >= 3 else pathlib.Path.cwd()
    errors = check_wiki(repo_root, wiki_path)
    if errors:
        print(f"FALHOU ({len(errors)} problema(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("OK: Wiki validada com sucesso.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
