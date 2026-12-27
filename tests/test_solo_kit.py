"""Testes unitários em stdlib pura para scripts/solo_kit.py e .github/scripts/check_wiki.py."""

from __future__ import annotations

import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts/solo_kit.py"
CHECK_WIKI_SCRIPT = REPO_ROOT / ".github/scripts/check_wiki.py"


def run_cli(args: list[str], cwd: pathlib.Path, script: pathlib.Path = SCRIPT) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )


def copy_template(dst: pathlib.Path) -> None:
    shutil.copytree(
        REPO_ROOT,
        dst,
        ignore=shutil.ignore_patterns(".git", "referencias", "__pycache__", ".venv", ".pytest_cache"),
    )


class TestSoloKit(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.work = pathlib.Path(self.tmp.name) / "proj"
        copy_template(self.work)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_repo_check_passes_cleanly(self) -> None:
        proc = run_cli(["check"], self.work)
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("OK:", proc.stdout)

    def test_works_without_pyyaml(self) -> None:
        code = (
            "import sys, runpy; "
            "sys.modules['yaml'] = None; "
            f"sys.argv = [{str(SCRIPT)!r}, 'check']; "
            f"runpy.run_path({str(SCRIPT)!r}, run_name='__main__')"
        )
        proc = subprocess.run([sys.executable, "-c", code], cwd=self.work, capture_output=True, text=True, check=False)
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_new_adr_creates_sequential_and_updates_index(self) -> None:
        existing = [
            int(p.name[:4])
            for p in (self.work / "docs/adr").glob("[0-9][0-9][0-9][0-9]-*.md")
            if p.name != "0000-template.md"
        ]
        n1, n2 = f"{max(existing, default=0) + 1:04d}", f"{max(existing, default=0) + 2:04d}"
        p1 = run_cli(["new-adr", "Autenticação JWT & Sessões!"], self.work)
        p2 = run_cli(["new-adr", "Fila Assíncrona"], self.work)
        self.assertEqual(p1.returncode, 0, p1.stderr)
        self.assertEqual(p2.returncode, 0, p2.stderr)
        self.assertTrue((self.work / f"docs/adr/{n1}-autenticacao-jwt-sessoes.md").is_file())
        self.assertTrue((self.work / f"docs/adr/{n2}-fila-assincrona.md").is_file())
        idx = (self.work / "docs/adr/README.md").read_text(encoding="utf-8")
        self.assertIn(f"{n1}-autenticacao-jwt-sessoes.md", idx)
        self.assertIn(f"{n2}-fila-assincrona.md", idx)
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

    def test_new_adr_with_status_and_motivador(self) -> None:
        proc = run_cli(["new-adr", "DuckDB local", "--status", "Accepted", "--motivador", "RNF-01, RNF-05"], self.work)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        adr_files = sorted((self.work / "docs/adr").glob("[0-9][0-9][0-9][0-9]-duckdb-local.md"))
        self.assertEqual(len(adr_files), 1)
        self.assertIn("- **Status:** `Accepted`", adr_files[0].read_text(encoding="utf-8"))
        idx = (self.work / "docs/adr/README.md").read_text(encoding="utf-8")
        self.assertIn("| `Accepted` |", idx)
        self.assertIn("RNF-01, RNF-05", idx)

    def test_new_adr_rejects_empty_title(self) -> None:
        proc = run_cli(["new-adr", "   "], self.work)
        self.assertNotEqual(proc.returncode, 0)

    def test_new_spec_and_duplicate_rejection(self) -> None:
        p1 = run_cli(["new-spec", "Cálculo de Frete / CEP"], self.work)
        self.assertEqual(p1.returncode, 0, p1.stderr)
        self.assertTrue((self.work / "docs/specs/calculo-de-frete-cep.md").is_file())
        p2 = run_cli(["new-spec", "Cálculo de Frete / CEP"], self.work)
        self.assertNotEqual(p2.returncode, 0)

    @unittest.skipUnless((REPO_ROOT / "extras/dmn/_template-rules-dmn.md").is_file(), "extras/ removido neste projeto")
    def test_add_dmn_dry_run_and_new_dmn(self) -> None:
        # Antes de add-dmn, new-dmn falha com dica clara
        before = run_cli(["new-dmn", "Política de Desconto"], self.work)
        self.assertNotEqual(before.returncode, 0)
        self.assertIn("add-dmn", before.stderr)

        dry = run_cli(["add-dmn", "--dry-run"], self.work)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertFalse((self.work / "docs/specs/_template-rules-dmn.md").exists())

        add = run_cli(["add-dmn"], self.work)
        self.assertEqual(add.returncode, 0, add.stderr)
        self.assertTrue((self.work / "docs/specs/_template-rules-dmn.md").is_file())

        gen = run_cli(["new-dmn", "Política de Desconto"], self.work)
        self.assertEqual(gen.returncode, 0, gen.stderr)
        self.assertTrue((self.work / "docs/specs/politica-de-desconto-rules.md").is_file())
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

    @unittest.skipUnless(
        (REPO_ROOT / "extras/data").is_dir() and (REPO_ROOT / "extras/discovery").is_dir(),
        "extras/ removido neste projeto",
    )
    def test_add_data_and_discovery_are_additive_never_overwrite(self) -> None:
        self.assertEqual(run_cli(["add-data"], self.work).returncode, 0)
        self.assertEqual(run_cli(["add-discovery"], self.work).returncode, 0)
        bus = self.work / "docs/data/bus-matrix.md"
        self.assertTrue(bus.is_file())
        self.assertTrue((self.work / "docs/data/_templates/sttm-template.csv").is_file())
        self.assertTrue((self.work / "docs/data/_templates/data-contract-template.yaml").is_file())
        self.assertTrue((self.work / ".agents/skills/solo-spec-kit/references/data-contract.md").is_file())
        self.assertTrue((self.work / "docs/discovery/interview-script.md").is_file())

        # Garante que reexecutar não sobrescreve edição do usuário
        bus.write_text("# Customizado pelo usuário\n", encoding="utf-8")
        again = run_cli(["add-data"], self.work)
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertIn("Pulado", again.stdout)
        self.assertEqual(bus.read_text(encoding="utf-8"), "# Customizado pelo usuário\n")
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

    def test_check_handles_tilde_fences_and_duplicate_anchors(self) -> None:
        doc = self.work / "docs/01-VISION.md"
        doc.write_text(
            "# Visão\n\n"
            "## Seção\n\n"
            "## Seção\n\n"
            "Link para duplicada: [ir](#seção-1)\n\n"
            "~~~markdown\n"
            "[link-falso](./inexistente.md)\n"
            "e/ou dentro de bloco til\n"
            "~~~\n",
            encoding="utf-8",
        )
        proc = run_cli(["check"], self.work)
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_check_e_ou_error_in_spec_warning_in_prose(self) -> None:
        readme = self.work / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\nTexto com e/ou aqui.\n", encoding="utf-8")
        warn_run = run_cli(["check"], self.work)
        self.assertEqual(warn_run.returncode, 0, msg=warn_run.stdout + warn_run.stderr)
        self.assertIn("WARN:", warn_run.stdout)

        strict_run = run_cli(["check", "--strict-prose"], self.work)
        self.assertNotEqual(strict_run.returncode, 0)

        spec = self.work / "docs/specs/regra.md"
        spec.write_text("# Regra\n\nO sistema aceita A e/ou B.\n", encoding="utf-8")
        spec_run = run_cli(["check"], self.work)
        self.assertNotEqual(spec_run.returncode, 0)
        self.assertIn("docs/specs/regra.md", spec_run.stderr)

    @unittest.skipUnless(
        (REPO_ROOT / "extras/data/_templates/sttm-template.csv").is_file(),
        "extras/ removido neste projeto",
    )
    def test_check_sttm_invalid_column_count(self) -> None:
        sttm = self.work / "extras/data/_templates/sttm-template.csv"
        sttm.write_text(sttm.read_text(encoding="utf-8").replace('"DECIMAL(12,2)"', "DECIMAL(12,2)"), encoding="utf-8")
        proc = run_cli(["check"], self.work)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("13 colunas", proc.stderr)

    @unittest.skipUnless(
        (REPO_ROOT / "extras/data/_templates/data-contract-template.yaml").is_file(),
        "extras/ removido neste projeto",
    )
    def test_check_odcs_legacy_and_column_trap_and_strict_flag(self) -> None:
        contract = self.work / "extras/data/_templates/data-contract-template.yaml"
        contract.write_text(
            "dataContractSpecification: 0.9.3\n"
            "team:\n"
            "  - username: dev\n"
            "schema:\n"
            "  - name: t\n"
            "    quality:\n"
            "      - column: id\n",
            encoding="utf-8",
        )
        proc = run_cli(["check"], self.work)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("dataContractSpecification", proc.stderr)
        self.assertIn("apiVersion", proc.stderr)
        self.assertIn("team", proc.stderr)
        self.assertIn("column:", proc.stderr)

        # Sem datacontract CLI no PATH, --strict-odcs deve falhar mesmo com contrato válido
        copy_template(self.work / "clean_copy")
        env = {**os.environ, "PATH": ""}
        strict = subprocess.run(
            [sys.executable, str(SCRIPT), "check", "--strict-odcs"],
            cwd=self.work / "clean_copy",
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(strict.returncode, 0)
        self.assertIn("--strict-odcs", strict.stderr)

    def test_check_orphan_adr_and_bad_skill_frontmatter(self) -> None:
        (self.work / "docs/adr/0099-orfao.md").write_text("# 0099\n", encoding="utf-8")
        skill = self.work / ".agents/skills/solo-spec-kit/SKILL.md"
        skill.write_text("---\nname: outro-nome\ndescription: teste\n---\n", encoding="utf-8")
        proc = run_cli(["check"], self.work)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("0099-orfao.md", proc.stderr)
        self.assertIn("difere da pasta", proc.stderr)

    def test_check_strict_placeholders_and_status(self) -> None:
        before_status = run_cli(["status"], self.work)
        self.assertEqual(before_status.returncode, 0, before_status.stderr)
        m_prop = re.search(r"Proposed=(\d+)", before_status.stdout)
        before_proposed = int(m_prop.group(1)) if m_prop else 0
        m_q = re.search(r"Perguntas abertas \(P-XX\) em docs/specs/: (\d+)", before_status.stdout)
        before_questions = int(m_q.group(1)) if m_q else 0

        (self.work / "AGENTS.md").write_text("# AGENTS\n\n- **Nome:** `[preencher]`\n", encoding="utf-8")
        (self.work / "docs/specs/demo.md").write_text("# Demo\n\n- [ ] **P-01:** Validar grão\n", encoding="utf-8")
        self.assertEqual(run_cli(["new-adr", "Escolha X"], self.work).returncode, 0)

        warn_run = run_cli(["check"], self.work)
        self.assertEqual(warn_run.returncode, 0, msg=warn_run.stdout + warn_run.stderr)
        self.assertIn("WARN: [placeholder]", warn_run.stdout)

        strict_run = run_cli(["check", "--strict-placeholders"], self.work)
        self.assertNotEqual(strict_run.returncode, 0)
        self.assertIn("[placeholder]", strict_run.stderr)

        status_run = run_cli(["status"], self.work)
        self.assertEqual(status_run.returncode, 0, status_run.stderr)
        self.assertIn(f"Proposed={before_proposed + 1}", status_run.stdout)
        self.assertIn(f"Perguntas abertas (P-XX) em docs/specs/: {before_questions + 1}", status_run.stdout)
        self.assertIn("Placeholders pendentes", status_run.stdout)

    @unittest.skipUnless((REPO_ROOT / "extras").is_dir(), "artefatos exclusivos do template já removidos")
    def test_clean_template_dry_run_and_apply_keeps_check_and_tests_green(self) -> None:
        dry = run_cli(["clean-template"], self.work)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertIn("[dry-run]", dry.stdout)
        self.assertIn("add-data", dry.stdout)
        self.assertTrue((self.work / "extras").is_dir())

        applied = run_cli(["clean-template", "--apply"], self.work)
        self.assertEqual(applied.returncode, 0, applied.stderr)
        for rel in ("extras", "docs/examples", "CHANGELOG.md", "CONTRIBUTING.md", ".github/scripts/check_wiki.py"):
            self.assertFalse((self.work / rel).exists(), f"{rel} deveria ter sido removido")

        (self.work / "README.md").write_text("# Projeto Derivado\n\nVer [AGENTS.md](./AGENTS.md).\n", encoding="utf-8")
        chk = run_cli(["check"], self.work)
        self.assertEqual(chk.returncode, 0, msg=chk.stdout + chk.stderr)
        ut = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
            cwd=self.work,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(ut.returncode, 0, msg=ut.stdout + ut.stderr)

    @unittest.skipUnless(CHECK_WIKI_SCRIPT.is_file(), "check_wiki.py removido neste projeto")
    def test_check_wiki_validates_links_and_paths(self) -> None:
        wiki = pathlib.Path(self.tmp.name) / "wiki"
        wiki.mkdir()
        (wiki / "Home.md").write_text(
            "# Home\n\nVeja [Guia](Guia#seção) e `AGENTS.md` e `extras/data/bus-matrix.md`.\n",
            encoding="utf-8",
        )
        (wiki / "Guia.md").write_text("# Guia\n\n## Seção\n", encoding="utf-8")
        ok = run_cli([str(wiki), str(self.work)], self.work, script=CHECK_WIKI_SCRIPT)
        self.assertEqual(ok.returncode, 0, msg=ok.stdout + ok.stderr)

        (wiki / "Home.md").write_text("# Home\n\n`docs/nao-existe.md`\n", encoding="utf-8")
        bad = run_cli([str(wiki), str(self.work)], self.work, script=CHECK_WIKI_SCRIPT)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("docs/nao-existe.md", bad.stderr)


if __name__ == "__main__":
    unittest.main()
