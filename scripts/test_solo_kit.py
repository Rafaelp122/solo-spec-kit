"""Testes unitários em stdlib pura para scripts/solo_kit.py (v0.5)."""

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


def run_cli(args: list[str], cwd: pathlib.Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )


def copy_template(dst: pathlib.Path) -> None:
    shutil.copytree(
        REPO_ROOT,
        dst,
        ignore=shutil.ignore_patterns(".git", "referencias", "__pycache__", ".venv", ".pytest_cache", "docs"),
    )
    (dst / "README.md").write_text("# Projeto de Teste\n\nVer [AGENTS.md](./AGENTS.md).\n", encoding="utf-8")
    (dst / "AGENTS.md").write_text("# AGENTS\n\n- **Nome:** `[ABERTO]`\n", encoding="utf-8")


def approve(path: pathlib.Path) -> None:
    text = path.read_text(encoding="utf-8")
    updated = re.sub(r"- \*\*Status:\*\* `[^`]+`", "- **Status:** `Aprovado`", text, count=1)
    path.write_text(updated, encoding="utf-8")


class TestSoloKit(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.work = pathlib.Path(self.tmp.name) / "proj"
        copy_template(self.work)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_clean_template_repo_passes_check_and_status(self) -> None:
        self.assertFalse((self.work / "docs").exists())
        self.assertFalse((self.work / "extras").exists())
        chk = run_cli(["check"], self.work)
        self.assertEqual(chk.returncode, 0, msg=chk.stdout + chk.stderr)
        self.assertIn("OK:", chk.stdout)
        self.assertEqual(chk.stdout.count("WARN:"), 0, msg=chk.stdout)

        st = run_cli(["status"], self.work)
        self.assertEqual(st.returncode, 0, msg=st.stdout + st.stderr)
        self.assertIn("vision=não criado", st.stdout)
        self.assertIn("ADRs: nenhum", st.stdout)
        self.assertIn("Dados (docs/data/): inativo", st.stdout)

    def test_works_without_pyyaml(self) -> None:
        code = (
            "import sys, runpy; "
            "sys.modules['yaml'] = None; "
            f"sys.argv = [{str(SCRIPT)!r}, 'check']; "
            f"runpy.run_path({str(SCRIPT)!r}, run_name='__main__')"
        )
        proc = subprocess.run([sys.executable, "-c", code], cwd=self.work, capture_output=True, text=True, check=False)
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_new_vision_and_no_overwrite(self) -> None:
        dry = run_cli(["new", "vision", "--dry-run"], self.work)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertIn("[dry-run]", dry.stdout)
        self.assertFalse((self.work / "docs/01-VISION.md").exists())

        p1 = run_cli(["new", "vision"], self.work)
        self.assertEqual(p1.returncode, 0, p1.stderr)
        vision = self.work / "docs/01-VISION.md"
        self.assertTrue(vision.is_file())
        self.assertIn("- **Status:** `Rascunho`", vision.read_text(encoding="utf-8"))

        vision.write_text("# Customizado\n", encoding="utf-8")
        p2 = run_cli(["new", "vision"], self.work)
        self.assertEqual(p2.returncode, 0, p2.stderr)
        self.assertIn("Pulado", p2.stdout)
        self.assertEqual(vision.read_text(encoding="utf-8"), "# Customizado\n")

    def test_stage_gate_blocks_domain_and_roadmap_unless_approved_or_force(self) -> None:
        # Sem 01-VISION.md -> domain bloqueado (exit 2)
        b1 = run_cli(["new", "domain"], self.work)
        self.assertEqual(b1.returncode, 2, msg=b1.stdout + b1.stderr)
        self.assertIn("BLOQUEADO", b1.stderr)
        self.assertFalse((self.work / "docs/02-GLOSSARY.md").exists())

        # Com 01-VISION.md em Rascunho -> ainda bloqueado
        self.assertEqual(run_cli(["new", "vision"], self.work).returncode, 0)
        b2 = run_cli(["new", "domain"], self.work)
        self.assertEqual(b2.returncode, 2, msg=b2.stdout + b2.stderr)
        self.assertIn("Rascunho", b2.stderr)

        # --force permite protótipo/spike explícito
        forced = run_cli(["new", "domain", "--force"], self.work)
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertIn("AVISO:", forced.stderr)
        self.assertTrue((self.work / "docs/02-GLOSSARY.md").is_file())
        self.assertTrue((self.work / "docs/04-ARCHITECTURE.md").is_file())

        # Roadmap exige visão, glossário e arquitetura aprovados (mesmo após domain --force)
        b3 = run_cli(["new", "roadmap"], self.work)
        self.assertEqual(b3.returncode, 2, msg=b3.stdout + b3.stderr)
        approve(self.work / "docs/02-GLOSSARY.md")
        b4 = run_cli(["new", "roadmap"], self.work)
        self.assertEqual(b4.returncode, 2, msg=b4.stdout + b4.stderr)
        approve(self.work / "docs/04-ARCHITECTURE.md")
        b5 = run_cli(["new", "roadmap"], self.work)
        self.assertEqual(b5.returncode, 2, msg=b5.stdout + b5.stderr)
        self.assertIn("docs/01-VISION.md", b5.stderr)
        approve(self.work / "docs/01-VISION.md")

        ok = run_cli(["new", "roadmap"], self.work)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertTrue((self.work / "docs/03-ROADMAP.md").is_file())
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

    def test_new_adr_creates_readme_sequential_status_motivador_and_pipe_escape(self) -> None:
        self.assertEqual(run_cli(["new", "vision"], self.work).returncode, 0)
        approve(self.work / "docs/01-VISION.md")

        dry = run_cli(["new", "adr", "Rascunho Dry", "--dry-run"], self.work)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertFalse((self.work / "docs/adr").exists())

        p1 = run_cli(["new", "adr", "Autenticação JWT | Sessões!"], self.work)
        p2 = run_cli(["new", "adr", "DuckDB local", "--status", "Accepted", "--motivador", "RNF-01 | RNF-05"], self.work)
        self.assertEqual(p1.returncode, 0, p1.stderr)
        self.assertEqual(p2.returncode, 0, p2.stderr)

        adr_files = sorted(p.name for p in (self.work / "docs/adr").glob("[0-9][0-9][0-9][0-9]-*.md"))
        self.assertEqual(len(adr_files), 2)
        adr1 = (self.work / "docs/adr" / adr_files[0]).read_text(encoding="utf-8")
        adr2 = (self.work / "docs/adr" / adr_files[1]).read_text(encoding="utf-8")
        self.assertIn("- **Status:** `Proposed`", adr1)
        self.assertIn("- **Status:** `Accepted`", adr2)
        self.assertIn("- RNF-01 | RNF-05", adr2)
        self.assertNotIn("- [ ]", adr2.split("## Opções Consideradas")[0])

        idx = (self.work / "docs/adr/README.md").read_text(encoding="utf-8")
        self.assertIn(adr_files[0], idx)
        self.assertIn(adr_files[1], idx)
        self.assertIn(r"Autenticação JWT \| Sessões!", idx)
        self.assertIn(r"RNF-01 \| RNF-05", idx)
        self.assertIn("| `Accepted` |", idx)
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

        empty = run_cli(["new", "adr", "   "], self.work)
        self.assertNotEqual(empty.returncode, 0)

    def test_new_spec_and_dmn_and_duplicate_rejection(self) -> None:
        self.assertEqual(run_cli(["new", "spec", "Cálculo de Frete / CEP"], self.work).returncode, 0)
        spec_path = self.work / "docs/specs/calculo-de-frete-cep.md"
        self.assertTrue(spec_path.is_file())
        self.assertIn("Cálculo de Frete / CEP", spec_path.read_text(encoding="utf-8"))
        self.assertNotEqual(run_cli(["new", "spec", "Cálculo de Frete / CEP"], self.work).returncode, 0)

        self.assertEqual(run_cli(["new", "dmn", "Política de Desconto"], self.work).returncode, 0)
        dmn_path = self.work / "docs/specs/politica-de-desconto-rules.md"
        self.assertTrue(dmn_path.is_file())
        self.assertIn("Política de Desconto", dmn_path.read_text(encoding="utf-8"))
        self.assertNotEqual(run_cli(["new", "dmn", "Política de Desconto"], self.work).returncode, 0)

        chk = run_cli(["check"], self.work)
        self.assertEqual(chk.returncode, 0, msg=chk.stdout + chk.stderr)

    def test_new_data_and_contract_neutral_no_fct_pedidos(self) -> None:
        self.assertEqual(run_cli(["new", "data"], self.work).returncode, 0)
        self.assertEqual(run_cli(["new", "contract", "vendas_diarias"], self.work).returncode, 0)

        bus = self.work / "docs/data/bus-matrix.md"
        contract = self.work / "docs/data/contracts/vendas-diarias.odcs.yaml"
        sttm = self.work / "docs/data/sttm-vendas-diarias.csv"
        self.assertTrue(bus.is_file())
        self.assertTrue(contract.is_file())
        self.assertTrue(sttm.is_file())

        contract_text = contract.read_text(encoding="utf-8")
        self.assertIn('name: "vendas_diarias"', contract_text)
        self.assertIn("id: urn:datacontract:<dominio>:vendas_diarias", contract_text)
        self.assertIn("name: vendas_diarias\n    physicalName:", contract_text)
        for p in (bus, contract, sttm):
            self.assertNotIn("fct_pedidos", p.read_text(encoding="utf-8").lower())

        # Nome com ': ' deve ser serializado entre aspas para manter YAML válido
        self.assertEqual(run_cli(["new", "contract", "Vendas: 2026"], self.work).returncode, 0)
        colon_contract = (self.work / "docs/data/contracts/vendas-2026.odcs.yaml").read_text(encoding="utf-8")
        self.assertIn('name: "Vendas: 2026"', colon_contract)

        chk = run_cli(["check"], self.work)
        self.assertEqual(chk.returncode, 0, msg=chk.stdout + chk.stderr)

        # Não sobrescreve
        contract.write_text("# custom\n", encoding="utf-8")
        again = run_cli(["new", "contract", "vendas_diarias"], self.work)
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertIn("Pulado", again.stdout)
        self.assertEqual(contract.read_text(encoding="utf-8"), "# custom\n")

    def test_new_discovery_no_overwrite(self) -> None:
        self.assertEqual(run_cli(["new", "discovery"], self.work).returncode, 0)
        script_doc = self.work / "docs/discovery/interview-script.md"
        self.assertTrue(script_doc.is_file())
        script_doc.write_text("# Meu roteiro\n", encoding="utf-8")
        self.assertEqual(run_cli(["new", "discovery"], self.work).returncode, 0)
        self.assertEqual(script_doc.read_text(encoding="utf-8"), "# Meu roteiro\n")
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

    def test_check_tilde_fences_and_duplicate_anchors(self) -> None:
        doc = self.work / "docs/01-VISION.md"
        doc.parent.mkdir(parents=True, exist_ok=True)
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
        spec.parent.mkdir(parents=True, exist_ok=True)
        spec.write_text("# Regra\n\nO sistema aceita A e/ou B.\n", encoding="utf-8")
        spec_run = run_cli(["check"], self.work)
        self.assertNotEqual(spec_run.returncode, 0)
        self.assertIn("docs/specs/regra.md", spec_run.stderr)

    def test_check_sttm_and_odcs_traps_and_strict_flag(self) -> None:
        self.assertEqual(run_cli(["new", "contract", "pedidos"], self.work).returncode, 0)
        sttm = self.work / "docs/data/sttm-pedidos.csv"
        sttm.write_text(
            sttm.read_text(encoding="utf-8") + "pedidos,valor,DECIMAL(12,2),false,erp,t,c,regra,,1,1,dev:ok\n",
            encoding="utf-8",
        )
        proc = run_cli(["check"], self.work)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("13 colunas", proc.stderr)

        sttm.write_text(sttm.read_text(encoding="utf-8").splitlines()[0] + "\n", encoding="utf-8")
        contract = self.work / "docs/data/contracts/pedidos.odcs.yaml"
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
        proc2 = run_cli(["check"], self.work)
        self.assertNotEqual(proc2.returncode, 0)
        self.assertIn("dataContractSpecification", proc2.stderr)
        self.assertIn("apiVersion", proc2.stderr)
        self.assertIn("team", proc2.stderr)
        self.assertIn("column:", proc2.stderr)

        # Sem datacontract CLI no PATH, --strict-odcs deve falhar mesmo com contrato válido
        clean = self.work / "clean_copy"
        copy_template(clean)
        self.assertEqual(run_cli(["new", "contract", "ok"], clean).returncode, 0)
        env = {**os.environ, "PATH": ""}
        strict = subprocess.run(
            [sys.executable, str(SCRIPT), "check", "--strict-odcs"],
            cwd=clean,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(strict.returncode, 0)
        self.assertIn("--strict-odcs", strict.stderr)

    def test_check_sttm_odcs_parity(self) -> None:
        self.assertEqual(run_cli(["new", "contract", "fato_paridade"], self.work).returncode, 0)
        sttm = self.work / "docs/data/sttm-fato-paridade.csv"
        odcs = self.work / "docs/data/contracts/fato-paridade.odcs.yaml"
        odcs.write_text(
            "apiVersion: v3.2.0\n"
            "kind: DataContract\n"
            "team:\n"
            "  name: demo\n"
            "  members:\n"
            "    - username: dev\n"
            "schema:\n"
            "  - name: fato_paridade\n"
            "    properties:\n"
            "      - name: id\n"
            "        logicalType: string\n"
            "        quality:\n"
            "          - name: not_null_id\n"
            "            type: library\n"
            "      - logicalType: number\n"
            "        name: valor\n"
            "        description: teste\n",
            encoding="utf-8",
        )
        header = sttm.read_text(encoding="utf-8").splitlines()[0]
        # Esqueleto header-only passa sem falso positivo
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

        # Divergência de colunas deve falhar com [parity]
        sttm.write_text(
            header + "\n"
            "fato_paridade,id,varchar(32),false,src,t,id,copy,N/A,a,a,draft\n"
            "fato_paridade,extra,varchar(16),true,src,t,extra,copy,NULL,x,x,draft\n",
            encoding="utf-8",
        )
        bad = run_cli(["check"], self.work)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("[parity]", bad.stderr)
        self.assertIn("extra", bad.stderr)
        self.assertIn("valor", bad.stderr)

        # Alinhado (ignorando quality[].name='not_null_id') deve passar
        sttm.write_text(
            header + "\n"
            "fato_paridade,id,varchar(32),false,src,t,id,copy,N/A,a,a,draft\n"
            'fato_paridade,valor,"DECIMAL(18,2)",true,src,t,valor,copy,NULL,10,10,draft\n',
            encoding="utf-8",
        )
        ok = run_cli(["check"], self.work)
        self.assertEqual(ok.returncode, 0, ok.stderr)

    def test_check_orphan_adr_and_bad_skill_frontmatter(self) -> None:
        adr_dir = self.work / "docs/adr"
        adr_dir.mkdir(parents=True, exist_ok=True)
        (adr_dir / "0099-orfao.md").write_text("# 0099\n", encoding="utf-8")
        skill = self.work / ".agents/skills/solo-spec-kit/SKILL.md"
        skill.write_text("---\nname: outro-nome\ndescription: teste\n---\n", encoding="utf-8")
        proc = run_cli(["check"], self.work)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("docs/adr/README.md ausente", proc.stderr)
        self.assertIn("difere da pasta", proc.stderr)

    def test_check_adr_status_drift_with_escaped_pipe_in_title(self) -> None:
        self.assertEqual(run_cli(["new", "adr", "Banco | Cache"], self.work).returncode, 0)
        adr = self.work / "docs/adr/0001-banco-cache.md"
        adr.write_text(adr.read_text(encoding="utf-8").replace("`Proposed`", "`Accepted`", 1), encoding="utf-8")
        proc = run_cli(["check"], self.work)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("[adr:status]", proc.stderr)
        self.assertIn("Accepted", proc.stderr)
        self.assertIn("Proposed", proc.stderr)

        idx = self.work / "docs/adr/README.md"
        idx.write_text(idx.read_text(encoding="utf-8").replace("| `Proposed` |", "| `Accepted` |", 1), encoding="utf-8")
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)

    def test_status_counts_open_questions_and_aberto_markers(self) -> None:
        self.assertEqual(run_cli(["new", "vision"], self.work).returncode, 0)
        vision = self.work / "docs/01-VISION.md"
        vision.write_text(
            vision.read_text(encoding="utf-8") + "\n- **Extra:** `[ABERTO — confirmar com usuário]`\n",
            encoding="utf-8",
        )
        self.assertEqual(run_cli(["new", "spec", "Demo"], self.work).returncode, 0)
        self.assertEqual(run_cli(["new", "adr", "Escolha X"], self.work).returncode, 0)
        self.assertEqual(run_cli(["new", "data"], self.work).returncode, 0)
        self.assertEqual(run_cli(["new", "contract", "fato_x"], self.work).returncode, 0)

        st = run_cli(["status"], self.work)
        self.assertEqual(st.returncode, 0, st.stderr)
        self.assertIn("vision=Rascunho", st.stdout)
        self.assertIn("Proposed=1", st.stdout)
        self.assertIn("Specs em Rascunho/pendentes em docs/specs/: 1", st.stdout)
        self.assertIn("Perguntas abertas (P-XX) em docs/specs/: 1", st.stdout)
        self.assertIn("ativo (1 contrato(s) ODCS, 1 STTM(s))", st.stdout)
        m = re.search(r"Lacunas \[ABERTO\] \(docs/ e AGENTS\.md\): (\d+)", st.stdout)
        self.assertIsNotNone(m)
        self.assertGreaterEqual(int(m.group(1)), 2)

        # Verifica contagem exata de [ABERTO] + [ABERTO — ...]
        only_dir = self.work / "docs/specs/demo.md"
        before_n = int(m.group(1))
        only_dir.write_text(only_dir.read_text(encoding="utf-8") + "\n- `[ABERTO — detalhe]`\n", encoding="utf-8")
        st2 = run_cli(["status"], self.work)
        m2 = re.search(r"Lacunas \[ABERTO\] \(docs/ e AGENTS\.md\): (\d+)", st2.stdout)
        self.assertEqual(int(m2.group(1)), before_n + 1)

    def test_check_strict_open_and_ignores_underscore_templates(self) -> None:
        (self.work / "AGENTS.md").write_text("# AGENTS\n\n- **Nome:** `[ABERTO]`\n", encoding="utf-8")
        tpl = self.work / "docs/specs/_template-feature.md"
        tpl.parent.mkdir(parents=True, exist_ok=True)
        tpl.write_text("# Template\n\n- **Campo:** `[ABERTO]`\n", encoding="utf-8")

        st_before = run_cli(["status"], self.work)
        m_before = re.search(r"Lacunas \[ABERTO\] \(docs/ e AGENTS\.md\): (\d+)", st_before.stdout)
        self.assertIsNotNone(m_before)

        self.assertEqual(run_cli(["check"], self.work).returncode, 0)
        strict_run = run_cli(["check", "--strict-open"], self.work)
        self.assertNotEqual(strict_run.returncode, 0)
        self.assertIn("[aberto]", strict_run.stderr)
        self.assertNotIn("_template-feature.md", strict_run.stderr)

        self.assertEqual(run_cli(["new", "vision"], self.work).returncode, 0)
        strict_stage = run_cli(["check", "--strict-open"], self.work)
        self.assertNotEqual(strict_stage.returncode, 0)
        self.assertIn("[status] docs/01-VISION.md", strict_stage.stderr)

        # Arquivo com prefixo _ não deve inflar o contador após criação de vision
        self.assertEqual(run_cli(["status"], self.work).returncode, 0)
        tpl_copy = self.work / "docs/specs/_outro.md"
        tpl_copy.write_text("- `[ABERTO]`\n", encoding="utf-8")
        st_after_a = run_cli(["status"], self.work)
        tpl_copy.unlink()
        st_after_b = run_cli(["status"], self.work)
        self.assertEqual(st_after_a.stdout, st_after_b.stdout)

    def test_strict_prose_covers_roadmap_architecture_and_bus_matrix(self) -> None:
        for rel in ("docs/03-ROADMAP.md", "docs/04-ARCHITECTURE.md", "docs/data/bus-matrix.md"):
            target = self.work / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("# Doc\n\nAceita X e/ou Y.\n", encoding="utf-8")
            proc = run_cli(["check"], self.work)
            self.assertNotEqual(proc.returncode, 0, f"esperava falha em {rel}")
            self.assertIn(rel, proc.stderr)
            target.unlink()

    def test_referencias_untouched(self) -> None:
        ref_file = self.work / "referencias/nota.txt"
        ref_file.parent.mkdir(parents=True, exist_ok=True)
        ref_file.write_text("preservar", encoding="utf-8")
        self.assertEqual(run_cli(["new", "vision"], self.work).returncode, 0)
        self.assertEqual(run_cli(["status"], self.work).returncode, 0)
        self.assertEqual(run_cli(["check"], self.work).returncode, 0)
        self.assertTrue(ref_file.is_file())


if __name__ == "__main__":
    unittest.main()
