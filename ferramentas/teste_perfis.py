#!/usr/bin/env python3
"""Testes de perfis.py, sempre numa pasta temporaria.  python3 ferramentas/teste_perfis.py"""
import datetime, json, shutil, tempfile, unittest
from pathlib import Path

import carteira as c
import perfis as p

MODELO = p.PERFIS / "modelo-perfil.md"
CSV = "ativo;tipo;valor;onde\nWRLD11;etf;10.000,00;XP\nTesouro Selic 2029;tesouro_selic;5.000,00;XP\n"


class Perfis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        antes = p.PERFIS; self.addCleanup(lambda: setattr(p, "PERFIS", antes))
        p.PERFIS = Path(self.tmp.name) / "perfil"; p.PERFIS.mkdir(); shutil.copy(MODELO, p.PERFIS)

    def pessoa(self, nome, dia="2026-12-29", decisoes=("adoto", None)):
        d = p.criar(nome); (d / "carteira.csv").write_text(CSV, encoding="utf-8"); (d / "analises").mkdir()
        (d / "analises" / f"{dia}.json").write_text(json.dumps({"carteira": "../carteira.csv", "mudancas": [{"decisao": x} for x in decisoes]}), encoding="utf-8")
        return d

    def arquivos(self): return sorted(x.read_bytes() for x in p.PERFIS.rglob("*") if x.is_file())

    def recusa(self, trecho, f, *a):
        with self.assertRaises(c.Erro) as e: f(*a)
        self.assertIn(trecho, str(e.exception))

    def test_nome_vira_pasta_simples(self):
        for nome, certo in (("João da Silva", "joao-da-silva"), ("  Mãe ", "mae"), ("../../etc", "etc"), ("_guardados", "guardados")):
            self.assertEqual(p.pasta(nome), p.PERFIS / certo)

    def test_nomes_recusados(self):
        self.recusa("nao serve", p.pasta, "../"); self.recusa("git publicaria", p.pasta, "Modelo Novo"); self.recusa("do proprio programa", p.pasta, "Análises")

    def test_criar_nao_escreve_por_cima(self):
        d = p.criar("ana"); (d / "perfil.md").write_text("meu", encoding="utf-8")
        self.recusa("ja existe", p.criar, "Ana"); self.assertEqual((d / "perfil.md").read_text(encoding="utf-8"), "meu")

    def test_so_o_dono_le(self):
        d = p.criar("ana"); self.assertEqual((d.stat().st_mode & 0o777, (d / "perfil.md").stat().st_mode & 0o777), (0o700, 0o600))

    def test_guardar_nao_perde_nada(self):
        self.pessoa("ana"); antes = self.arquivos()
        nova, guardada = p.guardar("ana")
        self.assertEqual(self.arquivos(), sorted(antes + [MODELO.read_bytes()])); self.assertTrue((guardada / "analises/2026-12-29.json").is_file())
        self.assertEqual([x.name for x in nova.iterdir()], ["perfil.md"]); self.assertEqual([x["nome"] for x in p.listar()], ["ana"])

    def test_guardar_mantendo_a_carteira(self):
        self.pessoa("ana"); nova, guardada = p.guardar("ana", True)
        self.assertEqual((nova / "carteira.csv").read_text(encoding="utf-8"), CSV); self.assertTrue((guardada / "carteira.csv").is_file())

    def test_guardar_duas_vezes_no_mesmo_segundo(self):
        self.pessoa("ana"); agora = datetime.datetime(2026, 12, 30, 9, 15); p.guardar("ana", agora=agora)
        self.recusa("ja existe", lambda: p.guardar("ana", agora=agora)); self.assertTrue((p.PERFIS / "ana/perfil.md").is_file())

    def test_guardar_quem_nao_existe(self):
        self.pessoa("ana"); self.recusa("Salvos: ana", p.guardar, "maria")

    def test_listar(self):
        self.pessoa("ana", "2026-01-10"); self.pessoa("beto", "2026-12-01", (None, None)); p.criar("caio")
        self.assertEqual([(x["nome"], x["ativos"], x["analise"], x["sem_decisao"]) for x in p.listar()],
                         [("beto", 2, "2026-12-01", 2), ("ana", 2, "2026-01-10", 1), ("caio", 0, None, 0)])

    def test_adotar_o_formato_antigo(self):
        (p.PERFIS / "meu-perfil.md").write_text("eu", encoding="utf-8"); (p.PERFIS / "carteira.csv").write_text(CSV, encoding="utf-8"); (p.PERFIS / "analises").mkdir()
        (p.PERFIS / "analises/2026-12-29.json").write_text('{"carteira": "perfil/carteira.csv", "mudancas": []}', encoding="utf-8")
        self.assertEqual(p.soltos(), ["meu-perfil.md", "carteira.csv", "analises"]); self.assertEqual(p.listar(), [], "a pasta antiga nao e uma pessoa")
        self.recusa("ja existe", lambda: (p.criar("ana"), p.adotar("ana")))
        d = p.adotar("eu"); self.assertEqual(p.soltos(), []); self.assertEqual((d / "perfil.md").read_text(encoding="utf-8"), "eu")
        j = d / "analises/2026-12-29.json"; self.assertTrue((j.parent / json.loads(j.read_text(encoding="utf-8"))["carteira"]).resolve().samefile(d / "carteira.csv"))


if __name__ == "__main__":
    unittest.main()
