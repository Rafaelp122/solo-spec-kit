"""Testes do scripts/solo_kit.py.

Rodam com pytest ou unittest, sem rede e sem dependências além de PyYAML:
    python3 -m pytest tests/ -q
    python3 -m unittest discover -s tests
"""

import importlib.util
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("solo_kit", ROOT / "scripts" / "solo_kit.py")
solo_kit = importlib.util.module_from_spec(_spec)
sys.modules["solo_kit"] = solo_kit
_spec.loader.exec_module(solo_kit)


class SlugifyTest(unittest.TestCase):
    def test_remove_acentos_e_espacos(self):
        self.assertEqual(solo_kit.slugify("Autenticação JWT", "adr"), "autenticacao-jwt")

    def test_fallback_quando_vazio(self):
        self.assertEqual(solo_kit.slugify("!!!", "spec"), "spec")


class HeadingSlugTest(unittest.TestCase):
    def test_ancora_estilo_github(self):
        self.assertEqual(solo_kit.heading_slug("1. Escolha seu Perfil"), "1-escolha-seu-perfil")


class StripNonProseTest(unittest.TestCase):
    def test_remove_codigo_e_comentarios_preservando_linhas(self):
        texto = "prosa\n```\ncodigo e/ou\n```\n<!-- comentario -->\n`span` fim"
        limpo = solo_kit.strip_non_prose(texto)
        self.assertNotIn("e/ou", limpo)
        self.assertNotIn("comentario", limpo)
        self.assertEqual(limpo.count("\n"), texto.count("\n"))


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_link_quebrado_e_ancora_inexistente(self):
        self.write("a.md", "# A\n[ok](b.md#titulo) [ruim](c.md) [ancora](b.md#nada)\n")
        self.write("b.md", "# Titulo\n")
        errors = []
        solo_kit.check_markdown_links(self.root, errors, "teste")
        self.assertEqual(len(errors), 2)

    def test_e_ou_em_prosa_mas_nao_em_codigo(self):
        self.write("a.md", "aceitar e/ou rejeitar\n\n```\ne/ou em codigo\n```\n")
        errors = []
        solo_kit.check_forbidden_connectors(self.root, errors)
        self.assertEqual(len(errors), 1)

    def test_sttm_cabecalho_e_colunas(self):
        header = ",".join(solo_kit.EXPECTED_STTM_HEADER)
        self.write("docs/data/sttm.csv", header + "\na,b,c\n")
        errors = []
        solo_kit.check_sttm_csvs(self.root, errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("esperado 12", errors[0])

    def test_adr_fora_do_indice(self):
        self.write("docs/adr/README.md", "# ADRs\n")
        self.write("docs/adr/0001-decisao.md", "# Decisao\n")
        errors = []
        solo_kit.check_adr_index(self.root, errors)
        self.assertEqual(len(errors), 1)

    def test_skill_sem_frontmatter(self):
        self.write(".agents/skills/minha/SKILL.md", "# Sem frontmatter\n")
        errors = []
        solo_kit.check_skills(self.root, errors)
        self.assertEqual(len(errors), 1)


class RepoCheckTest(unittest.TestCase):
    def test_repositorio_passa_no_check(self):
        errors, infos = [], []
        solo_kit.check_markdown_links(ROOT, errors, "repo")
        solo_kit.check_forbidden_connectors(ROOT, errors)
        solo_kit.check_sttm_csvs(ROOT, errors)
        solo_kit.check_odcs_contracts(ROOT, errors, infos, strict_odcs=False)
        solo_kit.check_adr_index(ROOT, errors)
        solo_kit.check_skills(ROOT, errors)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
