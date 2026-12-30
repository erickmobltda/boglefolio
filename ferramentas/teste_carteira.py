#!/usr/bin/env python3
"""Testes de carteira.py.  python3 ferramentas/teste_carteira.py"""
import datetime, itertools, math, tempfile, unittest
from pathlib import Path

import carteira as c

R = Path(__file__).resolve().parent.parent
CAB = "ativo;tipo;valor;onde;moeda;custo;taxa_adm;indexador;emissor;objetivo;classe;domicilio;cambio_compra;taxa;vencimento\n"


def ler(texto, codificacao="utf-8", **k):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "c.csv"; p.write_bytes(texto.encode(codificacao))
        return c.ler(p, **k)


def resumo(texto, meta="", cambio=None):
    posicoes, erros, _ = ler(CAB + texto)
    assert not erros, erros
    return c.resumo(c.em_reais(posicoes, cambio or {}), c.ler_meta(meta), cambio)


class Numeros(unittest.TestCase):
    def test_formatos_brasileiro_e_americano(self):
        for texto, v in {"1.234,56": 1234.56, "1,234.56": 1234.56, "R$ 1.234.567": 1234567, "12,5": 12.5, "12.5": 12.5, "0,234": .234, "250000": 250000, "": None}.items():
            self.assertEqual(c.numero(texto), v, texto)

    def test_ambiguo_nao_e_adivinhado(self):
        for t in ("1.234", "250.000", "1,234"):
            with self.assertRaises(c.Erro): c.numero(t)
        self.assertEqual(c.numero("250.000", milhar="."), 250000)

    def test_invalido(self):
        for t in ("abc", "1.2.3", "12.34.567", "nan", "inf"):
            with self.assertRaises(c.Erro, msg=t): c.numero(t)

    def test_taxa_com_tres_casas_e_decimal(self):
        self.assertEqual(c.percentual("1,234%"), 1.234)


class Leitura(unittest.TestCase):
    def test_outro_numero_do_arquivo_resolve_o_ambiguo(self):
        p, erros, _ = ler("ativo;tipo;valor;onde\nA;cdb;250.000;X\nB;cdb;1.500,50;X\n")
        self.assertEqual((erros, [x["valor"] for x in p]), ([], [250000, 1500.5]))

    def test_ambiguo_aponta_a_linha(self):
        _, erros, _ = ler("# nota\nativo;tipo;valor;onde\nA;cdb;250.000;X\n")
        self.assertEqual(len(erros), 1); self.assertIn("linha 3", erros[0])

    def test_sinais_contrarios_nao_resolvem(self):
        _, erros, _ = ler("ativo;tipo;valor;onde\nA;cdb;250.000;X\nB;cdb;10,5;X\nC;cdb;10.5;X\n")
        self.assertEqual(len(erros), 1)

    def test_excel_windows_com_comentarios_entre_aspas(self):
        p, erros, _ = ler('"# nota; x";;;\r\nAtivo;Tipo;Valor;Onde\r\nCDB Itaú;cdb;10,50;Itaú\r\n;;;\r\n', "cp1252")
        self.assertEqual((erros, len(p), p[0]["onde"], p[0]["valor"]), ([], 1, "Itaú", 10.5))

    def test_excel_utf8_com_marca_no_inicio(self):
        self.assertEqual(ler("ativo;tipo;valor;onde\nA;cdb;1;X\n", "utf-8-sig")[1], [])

    def test_virgula_como_separador(self):
        p, erros, _ = ler('ativo,tipo,valor,onde\nA,cdb,"1.234,56",X\nB,cdb,1234.56,X\n')
        self.assertEqual((erros, [x["valor"] for x in p]), ([], [1234.56, 1234.56]))

    def test_centavos_que_quebram_a_coluna(self):
        _, erros, _ = ler("ativo,tipo,valor,onde\nA,cdb,1234,56,X\n")
        self.assertIn("mais celulas que colunas", erros[0])

    def test_erros_do_arquivo(self):
        for linha, parte in (("A;cbd;1;X", "tipo"), ("A;cdb;;X", "falta o valor"), ("A;cdb;-5;X", "negativo"), (";cdb;1;X", "falta o ativo")):
            self.assertIn(parte, ler("ativo;tipo;valor;onde\n" + linha)[1][0])
        with self.assertRaises(c.Erro): ler("ativo;valor\nA;1\n")

    def test_modelo_tem_todas_as_colunas_e_nenhuma_posicao(self):
        modelo = R / "perfil/modelo-carteira.csv"
        self.assertEqual(c.ler(modelo), ([], [], []))
        self.assertEqual(modelo.read_text().splitlines()[-1].split(";"), list(c.OBRIGATORIAS + c.OPCIONAIS))


class Resumo(unittest.TestCase):
    def test_classe_reserva_e_objetivo_ficam_separados(self):
        r = resumo("T;tesouro_selic;30000;X;;;;;;reserva;;\nI;tesouro_ipca;40000;X;;;;;;;;\nV;etf;60000;X;;;0,44;;;;acoes_globais;BR\nK;cdb;20000;X;;;;pre;;Casa 2029;;\n")
        self.assertEqual((r["total"], r["longo_prazo"]), (150000, 100000))
        self.assertEqual({k: v["pct"] for k, v in r["classes"].items()}, {"acoes_globais": 60, "ipca": 40})
        self.assertEqual(r["por_objetivo"], {"longo prazo": 100000, "reserva": 30000, "casa 2029": 20000})
        self.assertAlmostEqual(r["custo_anual"], 264 + 80 + 40)  # fundo, custodia do IPCA+, custodia do Selic acima de R$ 10 mil

    def test_fgc_soma_por_emissor_em_corretoras_diferentes(self):
        r = resumo("A;cdb;200000;XP;;;;cdi;Banco Z;;;\nB;lci_lca;100000;Rico;;;;cdi;banco z;;;\nC;cri_cra;50000;XP;;;;ipca;Cia W;;;\nD;tesouro_selic;900000;XP;;;;;;;;\n")
        self.assertEqual([(g["valor"], g["acima_do_limite"]) for g in r["fgc"]], [(300000, 50000)])
        self.assertEqual(r["credito_privado"], {"Cia W": 50000})

    def test_cambio_e_ativos_dos_eua(self):
        r = resumo("VOO;etf;100000;Avenue;USD;;0,03;;;;acoes_eua;US\nVWRA;etf;50000;IBKR;USD;;0,14;;;;acoes_globais;IE\n", cambio={"USD": 5.0})
        self.assertEqual((r["domicilio_eua"]["valor_usd"], r["domicilio_eua"]["ativos"], r["total"]), (100000, ["VOO"], 750000))
        with self.assertRaises(c.Erro): resumo("VOO;etf;1;Avenue;USD;;;;;;;\n")

    def test_fgc_com_os_juros_ate_o_vencimento(self):
        em = lambda dias: str(datetime.date.today() + datetime.timedelta(days=dias))
        r = lambda **k: c.resumo(c.em_reais(ler(CAB + f"A;cdb;100000;XP;;;;cdi;Z;;;;;110;{em(730)}\nB;cdb;100000;XP;;;;pre;Z;;;;;12;{em(365)}\n")[0], {}), **k)["fgc"][0]
        self.assertAlmostEqual(r(cdi=10)["no_vencimento"], 100000 * 1.11 + 100000 * 1.12)  # o pico e quando o primeiro vence
        self.assertIsNone(r()["no_vencimento"])

    def test_ganho_em_outra_moeda_usa_o_cambio_da_compra(self):
        r = resumo("V;etf;12000;I;USD;10000;0,1;;;;acoes_globais;IE;5,00;;\nW;etf;12000;I;USD;10000;0,1;;;;acoes_globais;IE;;;\n", cambio={"USD": 5.5})
        self.assertEqual(([(g["ativo"], g["ganho"]) for g in r["ganhos"]], r["falta_cambio_compra"]), ([("V", 16000)], ["W"]))  # exemplo de investir-no-exterior.md

    def test_diz_o_que_falta(self):
        r = resumo("XPTO11;etf;1000;X;;;;;;;;\nL;lci_lca;1000;X;;;;;;;;\nQ;etf;10;I;USD;;0,1;;;;acoes_globais;\n", cambio={"USD": 5})
        self.assertEqual((r["falta_classificar"], r["sem_taxa_informada"], r["falta_domicilio"]), (["XPTO11", "L"], ["XPTO11"], ["Q"]))
        self.assertFalse(r["fgc"][0]["emissor_informado"])

    def test_meta_junta_acoes_de_fora(self):
        r = resumo("A;etf;30000;X;;;;;;;acoes_globais;\nB;etf;30000;X;;;;;;;acoes_eua;\nC;tesouro_ipca;40000;X;;;;;;;;\n", "acoes_globais=60,ipca=40")
        self.assertEqual([(l["classe"], l["distancia"], l["fora_da_faixa"]) for l in r["meta"]], [("acoes_globais", 0, False), ("ipca", 0, False)])

    def test_faixa_menor_em_fatia_pequena(self):
        fora = {l["classe"]: l["fora_da_faixa"] for l in c.distancias({"acoes_globais": 53, "acoes_brasil": 7, "ipca": 40}, {"acoes_globais": 50, "acoes_brasil": 10, "ipca": 40})}
        self.assertEqual(fora, {"acoes_globais": False, "acoes_brasil": True, "ipca": False})

    def test_meta_tem_de_somar_100(self):
        with self.assertRaises(c.Erro): c.ler_meta("ipca=50")


class Comandos(unittest.TestCase):
    def test_nao_compara_com_a_meta_sem_todas_as_classes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "c.csv"; p.write_text(CAB + "XPTO11;etf;1000;X;;;;;;;;\nT;tesouro_ipca;1000;X;;;;;;;;\n")
            for comando in (["resumo", str(p), "--meta", "ipca=100"], ["aporte", str(p), "--meta", "ipca=100", "--valor", "10"]):
                with self.assertRaisesRegex(c.Erro, "XPTO11"): c.principal(comando)

    def test_exemplos_do_repositorio_abrem(self):
        for p in sorted((R / "exemplos").glob("*/carteira.csv")):
            self.assertEqual(c.ler(p)[1], [], p)
        self.assertEqual(len(list((R / "exemplos").glob("*/carteira.csv"))), 2)


class Aporte(unittest.TestCase):
    META = {"acoes_globais": 50, "acoes_brasil": 10, "ipca": 40}

    def test_melhor_divisao_segundo_forca_bruta(self):
        for atual in ({"acoes_globais": 70, "acoes_brasil": 5, "ipca": 25}, {"acoes_globais": 10, "acoes_brasil": 0, "ipca": 90}, {"acoes_globais": 50, "acoes_brasil": 10, "ipca": 40}, {"cripto": 100}):
            for aporte in (6, 40, 400):
                d = c.dividir_aporte(aporte, atual, self.META)
                self.assertAlmostEqual(sum(d.values()), aporte, 1); self.assertTrue(all(v > 0 for v in d.values()))
                total = sum(atual.values()) + aporte
                erro = lambda x: sum((atual.get(k, 0) + x.get(k, 0) - self.META[k] / 100 * total) ** 2 / c.faixa(self.META[k]) for k in self.META)
                passo = aporte / 40
                melhor = min(erro({"acoes_globais": i * passo, "acoes_brasil": j * passo, "ipca": (40 - i - j) * passo}) for i, j in itertools.product(range(41), repeat=2) if i + j <= 40)
                self.assertLessEqual(erro(d), melhor + 1e-3)

    def test_exemplo_da_base(self):
        """R$ 300 mil, meta 60/40, hoje 66/34, R$ 3 mil por mes: carteiras-modelo.md diz 60/40 em 10 meses."""
        atual, meta = {"acoes_globais": 198000, "ipca": 102000}, {"acoes_globais": 60, "ipca": 40}
        for _ in range(10):
            for k, v in c.dividir_aporte(3000, atual, meta).items(): atual[k] += v
        self.assertEqual({k: round(v) for k, v in atual.items()}, {"acoes_globais": 198000, "ipca": 132000})

    def test_fatia_pequena_nao_atrasa_a_volta_para_a_faixa(self):
        """Sem vender, as acoes globais so ficam abaixo de 40% quando o total passa de 232.400 / 0,40: este e o menor prazo possivel."""
        atual, meta = {"acoes_globais": 232400, "acoes_brasil": 20800, "ipca": 196400}, {"acoes_globais": 35, "acoes_brasil": 5, "ipca": 60}
        self.assertEqual(c.meses_ate_a_faixa(atual, meta, 3000), math.ceil((232400 / .40 - 449600) / 3000))

    def test_meses(self):
        meta = {"acoes_globais": 60, "ipca": 40}
        self.assertEqual(c.meses_ate_a_faixa({"acoes_globais": 60, "ipca": 40}, meta, 0), 0)
        self.assertIsNone(c.meses_ate_a_faixa({"acoes_globais": 90, "ipca": 10}, meta, 0))
        self.assertGreater(c.meses_ate_a_faixa({"cripto": 10000}, meta, 1000), 12)


class TrocaEMeta(unittest.TestCase):
    def test_imposto_da_troca(self):
        t = c.troca(80000, 50000, 15, 2, .3)
        self.assertEqual((t["imposto_hoje"], t["recebe"], t["prejuizo_a_compensar"]), (4500, 75500, 0))
        self.assertAlmostEqual(t["economia_no_primeiro_ano"], 1283.5)

    def test_com_prejuizo_nao_ha_imposto_e_compensa_logo(self):
        t = c.troca(40000, 50000, 15, 2, .3)
        self.assertEqual((t["imposto_hoje"], t["prejuizo_a_compensar"], t["anos_ate_compensar"]), (0, 10000, 1))

    def test_mesma_taxa_nunca_vale_pagar_imposto_antes(self):
        self.assertIsNone(c.troca(80000, 50000, 15, .3, .3)["anos_ate_compensar"])

    def test_projecao_bate_com_a_conta_mes_a_mes(self):
        m = c.meta_financeira(10000, 4000, 3.5, 300000, 3000, 20, (0.0, 4.0))
        self.assertAlmostEqual(m["necessario"], 72000 / .035)
        self.assertEqual(m["cenarios"][0]["patrimonio_final"], 300000 + 3000 * 240)
        saldo = 300000
        for _ in range(240): saldo = saldo * 1.04 ** (1 / 12) + 3000
        self.assertAlmostEqual(m["cenarios"][1]["patrimonio_final"], saldo, 4)
        exato = c.meta_financeira(10000, 4000, 3.5, 300000, m["cenarios"][1]["aporte_necessario"], 20, (4.0,))
        self.assertAlmostEqual(exato["cenarios"][0]["cobre_pct"], 100)

    def test_anos_entre_parar_e_o_inss(self):
        m = c.meta_financeira(12000, 6000, 3.5, 0, 0, 18, anos_sem_renda=5)
        self.assertEqual((m["ponte"], round(m["necessario"])), (360000, round(72000 / .035 + 360000)))
        self.assertEqual(c.meta_financeira(3000, 4000, 3.5, 0, 0, 18, anos_sem_renda=5)["necessario"], 3000 * 60)

    def test_queda_igual_a_tabela_da_base(self):
        """carteiras-modelo.md: com -50% nas acoes, 30/50/70 em acoes perdem 15/25/35%."""
        q = c.queda(200000, [30, 50, 70])
        self.assertEqual([l["so_acoes_pct"] for l in q], [15, 25, 35])
        self.assertEqual((q[1]["so_acoes"], q[1]["com_ipca"]), (50000, 70000))

    def test_inss_cobre_tudo(self):
        self.assertEqual(c.meta_financeira(3000, 4000, 3.5, 0, 0, 10)["necessario"], 0)


class Imposto(unittest.TestCase):
    """Contas feitas a mao com a tabela anual de brasil/regras-2027.md."""
    def confere(self, r, **certo):
        for k, v in certo.items(): (self.assertAlmostEqual(r[k], v, delta=.01, msg=k) if isinstance(v, float) else self.assertEqual(r[k], v, k))

    def test_renda_alta_no_completo_poupa_27_5(self):
        r = c.imposto(492000, inss=11400, dependentes=1, educacao=[20000], saude=15000)  # deducoes: 11400 + 2275,08 + 3561,50 + 15000
        self.confere(r, deducoes=32236.58, limite_pgbl=59040.0, completo_sem_pgbl=459763.42 * .275 - 10904.66, modelo_hoje="completo", economia_do_que_falta=59040 * .275)

    def test_quem_sai_do_simplificado_poupa_menos(self):
        r = c.imposto(240000, inss=11419.56, dependentes=1, saude=2400, pgbl=12000)
        self.confere(r, simplificado=50244.34, completo_sem_pgbl=50669.31, completo=47369.31, modelo_sem_pgbl="simplificado", modelo_hoje="completo", economia_do_feito=2875.03, falta=16800.0, economia_do_que_falta=4620.0)

    def test_renda_media_quase_nao_poupa(self):
        r = c.imposto(70000, inss=7000); self.confere(r, simplificado=2755.86, completo_com_limite=2439.67, economia_do_que_falta=316.19)

    def test_pgbl_que_nao_adianta(self):
        self.confere(c.imposto(80000, inss=4000), modelo_com_limite="simplificado", economia_do_que_falta=0.0)
        self.confere(c.imposto(60000, inss=6000), simplificado=0.0, completo=0.0, economia_do_que_falta=0.0)

    def test_acima_de_12_nao_abate(self):
        r = c.imposto(200000, inss=11000, saude=10000, pgbl=30000); self.confere(r, passou=6000.0, falta=0.0, completo=r["completo_com_limite"])

    def test_sem_inss_avisa(self): self.assertTrue(c.imposto(200000)["sem_previdencia_oficial"])


class Base(unittest.TestCase):
    def test_limites_iguais_aos_da_base(self):
        """Se brasil/ mudar, estas constantes tem de mudar junto."""
        for arquivo, trecho in (("renda-fixa.md", "R$ 250 mil por CPF e por conglomerado"), ("investir-no-exterior.md", "Isenção de só **US$ 60 mil**"), ("carteiras-modelo.md", "se afastar **5 pontos** da meta"),
                                ("renda-fixa.md", "0,20% ao ano. Isento até R$ 10 mil"), ("renda-fixa.md", "podem cair 20% ou mais"), ("carteiras-modelo.md", "| −50% |")):
            self.assertIn(trecho, (R / "brasil" / arquivo).read_text(encoding="utf-8"))
        self.assertEqual((c.LIMITE_FGC, c.LIMITE_HERANCA_EUA, c.FAIXA, c.CUSTODIA_TESOURO, c.ISENTO_CUSTODIA_SELIC, c.QUEDA_ACOES, c.QUEDA_IPCA), (250_000, 60_000, 5, .2, 10_000, 50, 20))


class OrdemDeVenda(unittest.TestCase):
    """A regra de brasil/carteiras-modelo.md, "O que vender primeiro"."""
    META, CAMBIO = {"acoes_globais": 50, "ipca": 50}, {"USD": 5}

    def ordem(self, texto, historico=None, meta=None):
        posicoes, erros, _ = ler(CAB + texto); assert not erros, erros
        return c.ordem_de_venda(c.em_reais(posicoes, self.CAMBIO), meta or self.META, self.CAMBIO, historico)

    def nomes(self, *a, **k): return [l["ativo"] for l in self.ordem(*a, **k) if l["ordem"]]

    def test_repetido_sai_antes_do_fundo_que_fica(self):
        t = "MUNDO;etf;500000;X;;400000;0,2;;;;acoes_globais;IE\nEUA;etf;100000;X;;90000;0,1;;;;acoes_eua;IE\nMUNDO CARO;etf;100000;X;;90000;0,9;;;;acoes_globais;IE"
        r = self.ordem(t); self.assertEqual([l["ativo"] for l in r], ["MUNDO CARO", "EUA", "MUNDO"]); self.assertEqual([l["repete"] for l in r], ["MUNDO", "MUNDO", None])

    def test_heranca_vem_antes_do_repetido(self):
        t = "VT;etf;100000;X;USD;90000;0,06;;;;acoes_globais;US;5\nMUNDO;etf;300000;X;;300000;0,02;;;;acoes_globais;IE\nEUROPA;etf;100000;X;;100000;0,5;;;;acoes_exterior;IE"
        self.assertEqual(self.nomes(t), ["VT", "EUROPA", "MUNDO"])
        self.assertEqual(self.ordem(t.replace("100000;X;USD;90000", "50000;X;USD;45000"))[0]["graves"], [], "US$ 50 mil: abaixo do limite")

    def test_prejuizo_antes_de_lucro_e_sem_custo_por_ultimo(self):
        self.assertEqual(self.nomes("LUCRO;fundo_rf;100;X;;50;1;;;;selic\nSEM CUSTO;fundo_rf;100;X;;;1;;;;selic\nPREJUIZO;fundo_rf;100;X;;120;0,1;;;;selic"), ["PREJUIZO", "LUCRO", "SEM CUSTO"])

    def test_taxa_e_no_empate_o_historico(self):
        t = "BARATO;fundo_rf;100;X;;96;0,2;;;;selic\nCARO;fundo_rf;100;X;;92;1;;;;selic\nCARO E RUIM;fundo_rf;100;X;;95;1;;;;selic"
        rende = lambda v: {"periodos": {"3": {"total": v, "anos": 3, "refs": [{"nome": "CDI", "total": 40}]}}}
        h = {"BARATO": rende(-20), "CARO": rende(35), "CARO E RUIM": rende(10)}
        self.assertEqual(self.nomes(t, h), ["CARO E RUIM", "CARO", "BARATO"], "o pior historico do BARATO nao passa na frente da taxa")

    def test_cdb_com_liquidez_diaria_pode_sair(self):
        posicoes, _, _ = ler("ativo;tipo;valor;onde;custo;indexador;taxa;vencimento;liquidez;classe\nA;cdb;100;X;90;cdi;102;2030-01-01;diaria;selic\nB;cdb;100;X;90;cdi;102;2030-01-01;vencimento;selic")
        self.assertEqual({l["ativo"]: l["ordem"] for l in c.ordem_de_venda(c.em_reais(posicoes, {}), self.META)}, {"A": 1, "B": None})

    def test_cdi_so_julga_quem_e_de_cdi(self):
        h = {n: {"periodos": {"5": {"total": 50, "anos": 5, "refs": r}}} for n, r in {"MUNDO": [{"nome": "CDI", "total": 90}], "EUA": [{"nome": "VT", "total": 50}, {"nome": "CDI", "total": 90}], "DI": [{"nome": "CDI", "total": 90}]}.items()}
        r = {l["ativo"]: l["contra_ref"] for l in self.ordem("MUNDO;etf;500;X;;400;0,2;;;;acoes_globais;IE\nEUA;etf;100;X;;90;0,1;;;;acoes_eua;IE\nDI;fundo_rf;100;X;;90;0,3;;;;selic", h)}
        self.assertIsNone(r["MUNDO"]); self.assertAlmostEqual(r["EUA"], 0); self.assertLess(r["DI"], -4)

    def test_so_ha_ordem_no_que_sobra_e_pode_ser_vendido(self):
        r = {l["ativo"]: l for l in self.ordem("MUNDO;etf;100;X;;90;0,2;;;;acoes_globais;IE\nCDB;cdb;800;X;;700;;cdi;B;;;;;110;2030-01-01\nDI;fundo_rf;100;X;;90;0,3;;;;selic")}
        self.assertEqual({k: v["ordem"] for k, v in r.items()}, {"MUNDO": None, "CDB": None, "DI": 1}); self.assertTrue(r["CDB"]["preso"]); self.assertAlmostEqual(r["DI"]["sobra"], 900)


class Projecao(unittest.TestCase):
    def test_igual_a_meta_financeira(self):
        for r in (0, 2, 6): self.assertAlmostEqual(c.projetar(300000, r, 16, 4000), c.meta_financeira(10000, 0, 3, 300000, 4000, 16, (r,))["cenarios"][0]["patrimonio_final"], delta=.01)

    def test_cada_parte_na_conta(self):
        p = lambda **k: c.projetar(1000, 0, 2, 0, **k) - 1000
        self.assertAlmostEqual(p(fluxos=[(1, 3, 10), (24, None, 5)]), 35); self.assertAlmostEqual(p(recebe=[(5, 100), (25, 999)]), 100); self.assertAlmostEqual(p(custo_extra=7), -14)
        self.assertAlmostEqual(p(parado=110.25), 100); self.assertAlmostEqual(p(adiado=110.25), -100)


if __name__ == "__main__":
    unittest.main()
