#!/usr/bin/env python3
"""Testes de historico.py, sem internet: as fontes sao imitadas.  python3 ferramentas/teste_historico.py"""
import datetime, io, json, unittest, zipfile
from unittest import mock

import carteira as c
import historico as h

HOJE = datetime.date(2026, 12, 30)
D = datetime.date


def uteis(de, ate):
    while de <= ate:
        if de.weekday() < 5: yield de
        de += datetime.timedelta(1)


def yahoo(precos, moeda="BRL", ajustados=None, eventos=None):
    dias = sorted(precos)
    r = {"meta": {"currency": moeda, "gmtoffset": 0}, "timestamp": [int(datetime.datetime(d.year, d.month, d.day, 13, tzinfo=datetime.timezone.utc).timestamp()) for d in dias],
         "indicators": {"quote": [{"close": [precos[d] for d in dias]}], "adjclose": [{"adjclose": [(ajustados or precos)[d] for d in dias]}]}, "events": eventos or {}}
    return json.dumps({"chart": {"result": [r]}}).encode()


def sobe(de=D(2020, 1, 1), ate=D(2026, 12, 29), inicio=100.0, passo=.01):
    return {d: inicio + n * passo for n, d in enumerate(uteis(de, ate))}


def arquivo_cvm(url):
    ano, mes = int(url[-10:-6]), int(url[-6:-4]); dia = D(ano, mes, 26)
    cota = 100 * 1.1 ** ((dia - D(2020, 1, 1)).days / 365.25); z = io.BytesIO()
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("x.csv", "TP;CNPJ;SUB;DT;TOTAL;QUOTA;PL;CAPT;RESG;COT\n" + "".join(f"CLASSES - FIF;{cnpj};;{d};1.00;{v};1.00;0.00;0.00;9\n" for cnpj, v in (("11.111.111/0001-11", cota), ("22.222.222/0001-22", 1)) for d in (D(ano, mes, 1), dia)))
    return z.getvalue()


class Fontes(unittest.TestCase):
    """Troca a internet por respostas fixas. As respostas do Yahoo vao por simbolo."""
    bc_caiu = False

    def rodar(self, linhas, mais=(), **respostas):
        self.pedidos, bolsa = [], {"VT": yahoo(sobe(), "USD"), "BOVA11.SA": yahoo(sobe()), **respostas}
        def baixar(url):
            self.pedidos.append(url)
            if "bcdata.sgs" in url:
                if self.bc_caiu: raise c.Erro("a fonte respondeu algo que não são os dados")
                serie = url.split("sgs.")[1].split("/")[0]; de, ate = (datetime.datetime.strptime(x.split("&")[0], "%d/%m/%Y").date() for x in url.split("Inicial=")[1].split("&dataFinal="))
                return json.dumps([{"data": f"{d:%d/%m/%Y}", "valor": ".05" if serie == "12" else "5" if d.year < 2024 else "6"} for d in uteis(de, min(ate, D(2026, 12, 29)))]).encode()
            if "inf_diario" in url: return arquivo_cvm(url)
            if url == h.TESOURO_CSV:
                l = [f"Tesouro IPCA+;{v};{d:%d/%m/%Y};7,00;7,10;0;{p:.2f};0".replace(".", ",") for v, de in (("15/05/2035", D(2010, 1, 4)), ("15/08/2040", D(2025, 2, 3))) for d, p in sobe(de, inicio=1000, passo=1).items()]
                return ("Tipo Titulo;Data Vencimento;Data Base;Taxa Compra Manha;Taxa Venda Manha;PU Compra Manha;PU Venda Manha;PU Base Manha\n" + "\n".join(l)).encode("latin-1")
            simbolo = url.split("/chart/")[1].split("?")[0]
            if simbolo not in bolsa: raise c.Erro("a fonte respondeu 404")
            return bolsa[simbolo]
        h.titulos.limpar(); self.addCleanup(h.titulos.limpar)
        posicoes = [{**dict.fromkeys(c.OBRIGATORIAS + c.OPCIONAIS, ""), "moeda": "BRL", "data_compra": None, "vencimento": None, "valor": 987654.0, "onde": "Banco Secreto", **l} for l in linhas]
        with mock.patch.object(h, "baixar", baixar): return h.historico(posicoes, mais, HOJE)["ativos"]


class Rendimento(Fontes):
    def test_dividendo_conta(self):
        cheio, ajustado = sobe(), {d: v * (.5 if d < D(2024, 1, 1) else 1) for d, v in sobe(passo=0).items()}
        a = self.rodar([{"ativo": "XPTO11", "tipo": "etf", "classe": "selic", "data_compra": D(2023, 6, 1)}], **{"XPTO11.SA": yahoo(cheio, ajustados=ajustado)})["XPTO11"]
        self.assertIn("saltou 100%", a["faltam"]["compra"], "ajuste de 100% num dia e defeito, nao dividendo")
        ajustado = {d: v * (.9 if d < D(2024, 1, 1) else 1) for d, v in cheio.items()}
        a = self.rodar([{"ativo": "XPTO11", "tipo": "etf", "classe": "selic", "data_compra": D(2023, 6, 1)}], **{"XPTO11.SA": yahoo(cheio, ajustados=ajustado)})["XPTO11"]["periodos"]["compra"]
        preco = 100 * (cheio[D(2026, 12, 29)] / cheio[D(2023, 6, 1)] - 1)
        self.assertGreater(a["total"], preco + 10)

    def test_dolar_entra_na_conta(self):
        a = self.rodar([{"ativo": "VOO", "tipo": "etf", "moeda": "USD", "classe": "acoes_eua", "data_compra": D(2023, 6, 1)}], VOO=yahoo(sobe(passo=0.0001), "USD"))["VOO"]["periodos"]["compra"]
        self.assertAlmostEqual(a["total"], 20.1, delta=.1); self.assertEqual(a["dolar"], [5, 6])

    def test_referencia_e_da_mesma_classe_e_do_mesmo_periodo(self):
        linhas = [{"ativo": f"{x}11", "tipo": "etf", "classe": k, "data_compra": D(2023, 6, 1)} for x, k in (("AAAA", "acoes_eua"), ("BBBB", "acoes_brasil"), ("CCCC", "ipca"), ("DDDD", "selic"), ("EEEE", "multimercado"))]
        a = self.rodar(linhas, **{f"{x}11.SA": yahoo(sobe()) for x in ("AAAA", "BBBB", "CCCC", "DDDD", "EEEE")})
        self.assertEqual([[r["nome"] for r in a[f"{x}11"]["periodos"]["compra"]["refs"]] for x in ("AAAA", "BBBB", "CCCC", "DDDD", "EEEE")],
                         [["VT", "CDI"], ["BOVA11", "CDI"], ["Tesouro IPCA+ 2035", "CDI"], ["CDI"], ["CDI"]])
        for x in a.values():
            for p in x["periodos"].values(): self.assertEqual({(r["de"], r["ate"]) for r in p["refs"]}, {(p["de"], p["ate"])})

    def test_conta_da_primeira_compra(self):
        a = self.rodar([{"ativo": "XPTO11", "tipo": "etf", "data_compra": D(2024, 6, 3)}, {"ativo": "XPTO11", "tipo": "etf", "data_compra": D(2022, 6, 1)}], **{"XPTO11.SA": yahoo(sobe())})
        self.assertEqual(a["XPTO11"]["periodos"]["compra"]["de"], "2022-06-01")

    def test_fundo_pela_cvm(self):
        a = self.rodar([{"ativo": "Fundo", "tipo": "fundo_rf", "classe": "selic", "codigo": "11111111000111", "data_compra": D(2023, 4, 3)}])["Fundo"]["periodos"]
        self.assertAlmostEqual(a["3"]["ao_ano"], 10, delta=.1); self.assertEqual(a["3"]["fonte"], "CVM")

    def test_titulo_do_tesouro_que_a_pessoa_ainda_nao_tem(self):
        a = self.rodar([], ["Tesouro IPCA+ 15/08/2040"])["Tesouro IPCA+ 15/08/2040"]
        self.assertEqual(list(a["periodos"]), ["1"]); self.assertIn("só há preços a partir de 03/02/2025", a["faltam"]["3"])


class Trava(Fontes):
    def motivo(self, precos, **resto):
        a = self.rodar([{"ativo": "XPTO11", "tipo": "etf", "data_compra": D(2023, 6, 1)}], **{"XPTO11.SA": yahoo(precos, **resto)})["XPTO11"]
        self.assertNotIn("compra", a["periodos"]); return a["faltam"].get("compra") or a["aviso"]

    def test_congelado(self): self.assertIn("parado de 01/01/2025", self.motivo({d: 79.5 if d.year == 2025 else v for d, v in sobe().items()}))
    def test_buraco(self): self.assertIn("faltam preços", self.motivo({d: v for d, v in sobe().items() if not D(2025, 1, 1) < d < D(2025, 2, 1)}))
    def test_salto(self): self.assertIn("saltou 40%", self.motivo({d: v * (1.4 if d > D(2025, 6, 2) else 1) for d, v in sobe(passo=.0001).items()}))
    def test_velho(self): self.assertIn("último preço é de 01/12/2026", self.motivo(sobe(ate=D(2026, 12, 1))))
    def test_outra_moeda(self): self.assertIn("EUR", self.motivo(sobe(), moeda="EUR"))

    def test_desdobramento_nao_e_defeito(self):
        """O preco cai a um decimo, mas o ajustado nao: e o ajustado que vale."""
        a = self.rodar([{"ativo": "XPTO11", "tipo": "etf", "data_compra": D(2023, 6, 1)}], **{"XPTO11.SA": yahoo({d: v / (10 if d.year > 2024 else 1) for d, v in sobe().items()}, ajustados=sobe())})["XPTO11"]
        self.assertIn("compra", a["periodos"])

    def test_defeito_antigo_nao_estraga_periodo_novo(self):
        a = self.rodar([{"ativo": "XPTO11", "tipo": "etf", "data_compra": D(2021, 6, 1)}], **{"XPTO11.SA": yahoo({d: 79.5 if d.year == 2022 else v for d, v in sobe().items()})})["XPTO11"]
        self.assertEqual(list(a["periodos"]), ["1", "3"]); self.assertEqual(set(a["faltam"]), {"compra", "5"})

    def test_o_que_nao_tem_preco_diz_por_que(self):
        a = self.rodar([{"ativo": "CDB 110%", "tipo": "cdb", "vencimento": D(2028, 1, 1)}, {"ativo": "Fundo X", "tipo": "multimercado"}, {"ativo": "SUMI11", "tipo": "etf"},
                        {"ativo": "NTN-B 2035", "tipo": "tesouro_ipca", "vencimento": D(2035, 5, 15)}, {"ativo": "NOVO11", "tipo": "etf", "data_compra": D(2026, 11, 25)}], **{"NOVO11.SA": yahoo(sobe(de=D(2026, 11, 3)))})
        for nome, trecho in (("CDB 110%", "taxa contratada"), ("Fundo X", "Sem código"), ("SUMI11", "404"), ("NTN-B 2035", "juros semestrais"), ("NOVO11", "menos de 3 meses")):
            self.assertIn(trecho, a[nome]["aviso"]); self.assertEqual(a[nome]["periodos"], {})


class Confianca(Fontes):
    def test_toda_rentabilidade_tem_fonte_e_link(self):
        a = self.rodar([{"ativo": "VOO", "tipo": "etf", "moeda": "USD", "classe": "acoes_eua", "data_compra": D(2023, 6, 1)}, {"ativo": "F", "tipo": "fundo_rf", "codigo": "11.111.111/0001-11"}], ["Tesouro IPCA+ 15/05/2035"], VOO=yahoo(sobe(), "USD"))
        todos = [x for v in a.values() for p in v["periodos"].values() for x in (p, *p["refs"])]
        self.assertGreater(len(todos), 15)
        for x in todos: self.assertRegex(x["url"], r"^https://(finance\.yahoo\.com|www3\.bcb\.gov\.br|dados\.cvm\.gov\.br|www\.tesourotransparente\.gov\.br)/"); self.assertTrue(x["fonte"])
        self.assertFalse(a["VOO"]["periodos"]["compra"]["oficial"]); self.assertTrue(a["F"]["periodos"]["3"]["oficial"])

    def test_nada_pessoal_sai_do_computador(self):
        self.rodar([{"ativo": "Reserva da Maria", "tipo": "fundo_rf", "codigo": "11.111.111/0001-11"}, {"ativo": "VOO", "tipo": "etf", "moeda": "USD"}, {"ativo": "Conta da Maria", "tipo": "conta"}], VOO=yahoo(sobe(), "USD"))
        tudo = " ".join(self.pedidos)
        for x in ("Maria", "987654", "Secreto", "11111111", "11.111"): self.assertNotIn(x, tudo)

    def test_sem_o_banco_central_o_resto_continua(self):
        self.bc_caiu = True
        a = self.rodar([{"ativo": "XPTO11", "tipo": "etf", "classe": "selic"}, {"ativo": "VOO", "tipo": "etf", "moeda": "USD", "classe": "acoes_eua"}], **{"XPTO11.SA": yahoo(sobe()), "VOO": yahoo(sobe(), "USD")})
        self.assertEqual(a["XPTO11"]["periodos"]["3"]["refs"], []); self.assertIn("não são os dados", a["VOO"]["aviso"])

    def test_pagina_de_erro_no_lugar_dos_dados(self):
        respostas = [b"<html>erro</html>", c.Erro("nao consegui falar com a fonte"), b'[{"data": "01/12/2026"}]']
        with mock.patch.object(h, "pedir", side_effect=respostas), mock.patch.object(h.time, "sleep"): self.assertEqual(h.baixar("https://x/1?formato=json"), respostas[2])
        with mock.patch.object(h, "pedir", return_value=b"<html>") as p, mock.patch.object(h.time, "sleep"): self.assertRaises(c.Erro, h.baixar, "https://x/2?formato=json"); self.assertEqual(p.call_count, 3)
        with mock.patch.object(h, "pedir", side_effect=c.Erro("a fonte respondeu 404")) as p: self.assertRaises(c.Erro, h.baixar, "https://x/3"); self.assertEqual(p.call_count, 1)

    def test_uma_vez_guarda_ate_o_erro(self):
        vezes = []
        @h.uma_vez
        def falha(x): vezes.append(x); raise c.Erro("nao deu")
        for _ in range(3): self.assertRaises(c.Erro, falha, 1)
        self.assertEqual(vezes, [1])


if __name__ == "__main__":
    unittest.main()
