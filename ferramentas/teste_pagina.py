#!/usr/bin/env python3
"""Testes de pagina.py e da pagina.  python3 ferramentas/teste_pagina.py

Os que comparam o JavaScript com o Python precisam do node; sem ele, sao pulados."""
import copy, json, re, shutil, subprocess, unittest

import carteira as c
import pagina as p

ARQUIVO = p.R / "exemplos/bruno/analise.json"
EXEMPLO = json.loads(ARQUIVO.read_text(encoding="utf-8"))


def monta(muda=lambda d: None):
    d = copy.deepcopy(EXEMPLO); muda(d)
    posicoes, erros, _ = c.ler(ARQUIVO.parent / d["carteira"])
    assert not erros, erros
    return p.montar(d, c.em_reais(posicoes, d["cambio"]))


class Conferencia(unittest.TestCase):
    def recusa(self, trecho, muda):
        with self.assertRaises(c.Erro) as e: monta(muda)
        self.assertIn(trecho, str(e.exception))

    def test_exemplo_passa_e_nenhum_ativo_fica_sem_motivo(self):
        self.assertEqual([a["ativo"] for a in monta()["calculo"]["ativos"] if not a["porque"] and not a["mudancas"]], [])

    def test_vender_o_que_nao_tem(self): self.recusa("nao esta na carteira", lambda d: d["mudancas"][2]["sai"].append({"ativo": "VT", "valor": 10}))
    def test_vender_mais_do_que_tem(self): self.recusa("mas so ha R$ 58.900", lambda d: d["mudancas"][0]["sai"][1].update(valor=70000))
    def test_vender_duas_vezes(self): self.recusa("ja foi todo vendido", lambda d: d["mudancas"][2]["sai"].append({"ativo": "IVVB11", "valor": "tudo"}))
    def test_os_dois_lados_precisam_bater(self): self.recusa("precisam bater", lambda d: d["mudancas"][0]["entra"].pop())
    def test_compra_sem_classe(self): self.recusa("diga a classe de VWRA", lambda d: d["mudancas"][2]["entra"][0].pop("classe"))
    def test_principio_inexistente(self): self.recusa("numero de 1 a 10", lambda d: d["mudancas"][0].update(principio=11))
    def test_mudanca_sem_motivo(self): self.recusa('mudanca 1: falta "porque"', lambda d: d["mudancas"][0].update(porque=" "))
    def test_artigo_inexistente(self): self.recusa("nao existe em wiki/ ou brasil/", lambda d: d["mudancas"][0].update(artigo="wiki/filosofia/nada.md"))
    def test_artigo_fora_da_base(self): self.recusa("nao existe em wiki/ ou brasil/", lambda d: d["mudancas"][0].update(artigo="wiki/../README.md"))
    def test_mudancas_demais(self): self.recusa("no maximo 5", lambda d: d["mudancas"].append(d["mudancas"][1]))
    def test_meta_que_nao_soma_100(self): self.recusa("precisa somar 100", lambda d: d["meta"].update(ipca=40))
    def test_descida_diferente_da_meta(self): self.recusa("descida comeca em 60%", lambda d: d["descida"][0].__setitem__(1, 60))
    def test_aporte_sem_produto(self): self.recusa("em que produto vai o aporte de ipca", lambda d: d["comprar"].pop("ipca"))
    def test_fica_o_que_nao_tem(self): self.recusa('"VT" nao esta na carteira', lambda d: d["nao_mexer"].append({"ativo": "VT", "porque": "x"}))
    def test_renda_futura_sem_idade(self): self.recusa("idade_outras_rendas", lambda d: d["pessoa"].pop("idade_outras_rendas"))
    def test_prazo_invalido(self): self.recusa("nao e uma data", lambda d: d["mudancas"][0].update(prazo="amanha"))


class Depois(unittest.TestCase):
    def setUp(self): self.k = monta()["calculo"]

    def test_nenhum_real_some(self):
        saidas = sum(e["valor"] for m in EXEMPLO["mudancas"] for e in m.get("entra", []) if e.get("objetivo") == "saida")
        antes, depois = (sum(self.k[x].values()) + sum(self.k[y].values()) for x, y in (("antes", "outros_antes"), ("depois", "outros")))
        self.assertAlmostEqual(antes - saidas, depois, delta=2)

    def test_reserva_e_imposto_ficam_fora_do_longo_prazo(self):
        self.assertEqual(self.k["outros"], {"reserva": 84000, "imposto": 38072}); self.assertAlmostEqual(self.k["depois"]["ipca"], 116960)

    def test_acao_de_cada_ativo(self):
        acoes = {a["ativo"]: a["acao"] for a in self.k["ativos"]}
        self.assertEqual((acoes["VOO"], acoes["VWRA"], acoes["WRLD11"], acoes["Dinheiro parado na conta"]), ("Vender tudo", "Comprar", "Fica", "Usar tudo"))
        self.assertEqual(acoes["LCI 92% do CDI"], "Levar até vencer, 11/2027")

    def test_portabilidade_nao_e_venda(self):
        self.assertEqual(next(a["acao"] for a in self.k["ativos"] if a["ativo"].startswith("PGBL Futuro")), "Transferir tudo")

    def test_so_mudou_de_papel(self):
        def muda(d): d["mudancas"][4].update(sai=[{"ativo": "WRLD11", "valor": "tudo"}], entra=[{"ativo": "WRLD11", "objetivo": "reserva", "valor": 61300}])
        self.assertEqual(next(a["acao"] for a in monta(muda)["calculo"]["ativos"] if a["ativo"] == "WRLD11"), "Vira reserva")

    def test_evento_mostra_a_data_como_foi_escrita(self):
        datas = ["2028", "2028-01", "2028-01-01"]
        k = monta(lambda d: d.update(eventos=[{"quando": q, "texto": "x"} for q in datas]))["calculo"]
        self.assertEqual([e["mostra"] for e in k["eventos"] if e["texto"] == "x"], datas)

    def test_eventos_caem_no_ano_certo(self):
        self.assertEqual([(e["dia"], e["ano"]) for e in self.k["eventos"]], [("2027-11-22", 1), ("2028-03-10", 2), ("2028-04-01", 2), ("2029-09-13", 3)])

    def test_sem_mudancas(self):
        def muda(d): d["mudancas"] = []
        k = monta(muda)["calculo"]; self.assertEqual(k["antes"], k["depois"])


class Pagina(unittest.TestCase):
    def test_texto_nao_vira_codigo(self):
        mau = "</script><script>alert(1)</script> & <b>x</b>"
        html = p.gerar(monta(lambda d: d.update(resumo=mau)))
        self.assertEqual(html.count("</script>"), p.MODELO.read_text(encoding="utf-8").count("</script>"))
        self.assertEqual(json.loads(re.search(r'id="dados">(.*?)</script>', html, re.S)[1])["resumo"], mau)

    def test_nao_busca_nada_na_internet(self):
        modelo = p.MODELO.read_text(encoding="utf-8")
        self.assertIn("default-src 'none'", modelo); self.assertNotRegex(modelo, r"https?://|@import|url\(")


@unittest.skipUnless(shutil.which("node"), "sem node")
class MesmaConta(unittest.TestCase):
    """A pagina refaz as contas quando a pessoa mexe nos controles. Tem de dar o mesmo que carteira.py."""
    def js(self, expressao, **dados):
        contas = re.search(r'<script id="contas">(.*?)</script>', p.MODELO.read_text(encoding="utf-8"), re.S)[1]
        codigo = f"{contas}\nconst D = {json.dumps(dados)}; console.log(JSON.stringify({expressao}))"
        return json.loads(subprocess.run(["node", "-e", codigo], capture_output=True, text=True, check=True).stdout)

    CARTEIRAS = [({"acoes_globais": 198000, "ipca": 102000}, {"acoes_globais": 60, "ipca": 40}), ({"acoes_globais": 609980, "ipca": 116960, "selic": 445800, "outro": 30000}, {"acoes_globais": 50, "ipca": 50}),
                 ({"acoes_globais": 50000, "acoes_brasil": 100, "ipca": 40000, "cripto": 9000}, {"acoes_globais": 54, "acoes_brasil": 6, "ipca": 40}), ({"ipca": 0}, {"acoes_globais": 65, "ipca": 35})]

    def test_divisao_do_aporte_faixa_e_meses(self):
        casos = [{"a": a, "m": m, "v": v} for a, m in self.CARTEIRAS for v in (500, 4000, 90000)]
        r = self.js("D.casos.map(x => [Contas.dividir(x.v, x.a, x.m), Contas.distancias(x.a, x.m).filter(l => l.fora).map(l => l.classe).sort(), Contas.mesesAteAFaixa(x.a, x.m, x.v)])", casos=casos)
        for x, (divide, fora, meses) in zip(casos, r):
            certo = c.dividir_aporte(x["v"], x["a"], x["m"]); self.assertEqual(set(divide), set(certo), x)
            for k in certo: self.assertAlmostEqual(divide[k], certo[k], delta=.01, msg=x)
            if sum(x["a"].values()): self.assertEqual(fora, sorted(l["classe"] for l in c.distancias(x["a"], x["m"]) if l["fora_da_faixa"]), x)
            self.assertEqual(meses, c.meses_ate_a_faixa(x["a"], x["m"], x["v"]), x)

    def test_meta_e_projecao(self):
        for gasto, outras, parar, inss, ret, valor in ((12000, 6000, 60, 65, 4, 4000), (15000, 0, 55, 0, 2, 13200), (5000, 9000, 62, 65, 6, 0), (9000, 3000, 70, 65, 0, 1000)):
            anos = parar - 42; certo = c.meta_financeira(gasto, outras, 3.5, 1202740, valor, anos, (ret,), max(0, inss - parar))
            precisa, fim = self.js("[Contas.necessario({gasto: D.g, outras: D.o, retirada: 3.5, parar: D.p, idadeOutras: D.i}), Contas.linha({classes: {acoes_globais: 1202740}, metaEm: () => ({acoes_globais: 50, ipca: 50}), retorno: D.r, aporte: D.v, anos: D.n}).at(-1).total]",
                                   g=gasto, o=outras, p=parar, i=inss, r=ret, v=valor, n=anos)
            self.assertAlmostEqual(precisa, certo["necessario"], delta=.01); self.assertAlmostEqual(fim, certo["cenarios"][0]["patrimonio_final"], delta=1)

    def test_queda_tira_so_das_acoes(self):
        r = self.js("Contas.linha({classes: {acoes_globais: 600, ipca: 400}, metaEm: () => ({acoes_globais: 60, ipca: 40}), retorno: 0, aporte: 0, anos: 2, queda: 1, acoes: ['acoes_globais']})")
        self.assertAlmostEqual(r[1]["total"], 700); self.assertAlmostEqual(r[1]["classes"]["acoes_globais"], 420, msg="depois da queda, volta a 60%")
        self.assertAlmostEqual(r[1]["mover"]["entra"]["acoes_globais"], 120)

    def test_o_que_nao_venceu_nao_se_move(self):
        r = self.js("Contas.linha({classes: {acoes_globais: 500, selic: 500}, metaEm: () => ({acoes_globais: 50, ipca: 50}), retorno: 0, aporte: 0, anos: 2, presos: [{classe: 'selic', valor: 500, ano: 2}]})")
        self.assertIsNone(r[1]["mover"]); self.assertEqual(r[1]["classes"]["selic"], 500)
        self.assertAlmostEqual(r[2]["reinveste"]["ipca"], 500); self.assertAlmostEqual(r[2]["total"], 1000)

    def test_so_sai_o_que_passou_da_faixa(self):
        r = self.js("Contas.mover({acoes_globais: 52, ipca: 28, selic: 20}, {acoes_globais: 50, ipca: 50})")
        self.assertEqual(list(r["sai"]), ["selic"]); self.assertAlmostEqual(r["entra"]["ipca"], 20)

    def test_descida_das_acoes(self):
        meta = lambda idade: self.js("Contas.metaNaIdade({acoes_globais: 45, acoes_brasil: 5, ipca: 50}, ['acoes_globais', 'acoes_brasil'], [[42, 50], [50, 50], [60, 40]], D.i)", i=idade)
        self.assertEqual(meta(45), {"acoes_globais": 45, "acoes_brasil": 5, "ipca": 50}); self.assertEqual({k: round(v, 6) for k, v in meta(55).items()}, {"acoes_globais": 40.5, "acoes_brasil": 4.5, "ipca": 55})
        self.assertAlmostEqual(meta(80)["ipca"], 60)


if __name__ == "__main__":
    unittest.main()
