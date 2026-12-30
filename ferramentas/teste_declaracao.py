#!/usr/bin/env python3
"""Testes de declaracao.py com uma pessoa ficticia.  python3 ferramentas/teste_declaracao.py"""
import contextlib, io, re, tempfile, unittest
from pathlib import Path
from unittest import mock

import carteira as c
import declaracao as d
import perfis

TEXTO = """NOME: MARCOS ANTÔNIO FICTÍCIO PEREIRA
CPF: 111.222.333-44
DECLARAÇÃO DE AJUSTE ANUAL                            IMPOSTO SOBRE A RENDA - PESSOA FÍSICA
                                                      EXERCÍCIO 2026       ANO-CALENDÁRIO 2025

IDENTIFICAÇÃO DO CONTRIBUINTE
Nome: MARCOS ANTÔNIO FICTÍCIO PEREIRA                 CPF: 111.222.333-44
Data de Nascimento: 14/03/1984                        Título Eleitoral: 0123 4567 8901
Endereço: RUA DAS PALMEIRAS IMAGINÁRIAS               Número: 1234
Complemento: APTO 501                                 Bairro/Distrito: JARDIM INVENTADO
Município: CURITIBA                                   UF: PR            CEP: 80000-123
DDD/Telefone: (41) 3333-4444                          E-mail: marcos.ficticio@exemplo.com.br
Natureza da Ocupação: 01 EMPREGADO DE EMPRESA DO SETOR PRIVADO
Nº do recibo da última declaração entregue do exercício de 2025: 12.34.56.78.90-12

DEPENDENTES
CÓDIGO   NOME                                  DATA DE NASCIMENTO     CPF
21       LÍVIA FICTÍCIO PEREIRA                20/08/2021             555.666.777-88
TOTAL DE DEDUÇÃO COM DEPENDENTES                                      2.275,08

ALIMENTANDOS
Sem Informações

RENDIMENTOS TRIBUTÁVEIS RECEBIDOS DE PESSOA JURÍDICA PELO TITULAR     (Valores em Reais)
NOME DA FONTE PAGADORA        CNPJ/CPF DA FONTE      REND. RECEBIDOS   CONTR. PREVID.   IMPOSTO RETIDO   13º SALÁRIO
INDUSTRIA SECRETA LTDA        12.345.678/0001-90          240.000,00        11.419,56        45.300,10     18.200,00
TOTAL                                                     240.000,00        11.419,56        45.300,10     18.200,00

RENDIMENTOS ISENTOS E NÃO TRIBUTÁVEIS
12. Rendimentos de cadernetas de poupança, letras hipotecárias, LCA e LCI                      3.210,00
     Titular    111.222.333-44    00.000.000/0001-91    BANCO DO BRASIL S.A.                    3.210,00

NOME: MARCOS ANTÔNIO FICTÍCIO PEREIRA
CPF: 111.222.333-44

PAGAMENTOS EFETUADOS
CÓD.   NOME DO BENEFICIÁRIO              CPF/CNPJ DO BENEFICIÁRIO      VALOR PAGO     PARC. NÃO DEDUTÍVEL
10     HELENA DENTISTA IRREAL            999.888.777-66                  2.400,00                    0,00
10     CLINICA SIGILOSA DE ONCOLOGIA     44.555.666/0001-77              1.150,00                    0,00
36     SEGURADORA EXEMPLO PREVIDENCIA    22.333.444/0001-55             12.000,00                    0,00

DECLARAÇÃO DE BENS E DIREITOS
GRUPO  CÓDIGO   DISCRIMINAÇÃO                                            SITUAÇÃO EM 31/12/2024   SITUAÇÃO EM 31/12/2025
01     11       APARTAMENTO NA RUA DAS PALMEIRAS IMAGINÁRIAS, 1234, APTO           310.000,00               352.400,00
                501, JARDIM INVENTADO, CURITIBA, ADQUIRIDO DE JOSÉ VENDEDOR
                FALSO CPF 123.123.123-12, FINANCIADO NA CAIXA EM 360 PARCELAS
                105 - BRASIL
                Inscrição Municipal (IPTU): 998877             Logradouro: RUA DAS PALMEIRAS IMAGINÁRIAS
                Nº: 1234     Comp.: APTO 501     Bairro: JARDIM INVENTADO     UF: PR
                Data de Aquisição: 10/05/2019     Matrícula: 55443     Nome do Cartório: 3o REGISTRO DE IMOVEIS
02     01       VEÍCULO FORD KA 2020 PLACA ABC1D23 RENAVAM 12345678901              45.000,00                45.000,00
04     02       CDB BANCO XPTO AGÊNCIA 1234 CONTA 56789-0 CONJUNTA COM ANA          50.000,00                80.000,00
                PAULA FICTÍCIO
07     03       1.200 COTAS IVVB11, CUSTO MEDIO R$ 265,50                          120.000,00               318.600,00
                CNPJ do Fundo: 19.909.560/0001-91

DÍVIDAS E ÔNUS REAIS
CÓDIGO  DISCRIMINAÇÃO                                             31/12/2024         31/12/2025     VALOR PAGO
11      EMPRESTIMO CONSIGNADO CONTRATO 7788990011                  20.000,00          12.500,00       7.500,00

DOAÇÕES EFETUADAS
40      IGREJA DE NOME PRIVADO        33.444.555/0001-66            500,00

RESUMO
TRIBUTAÇÃO UTILIZANDO AS DEDUÇÕES LEGAIS
Recebidos de Pessoa Jurídica pelo Titular                                         240.000,00
Contribuição à previdência complementar                                            12.000,00
RENDIMENTOS TRIBUTÁVEIS
DOAÇÕES
Imposto devido                                                                     41.800,25
INFORMAÇÕES BANCÁRIAS
Banco: 001   Agência: 4321   Conta para débito: 98765-4
"""
PRIVADO = ("marcos", "antonio", "ficticio", "pereira", "livia", "palmeiras", "imaginarias", "jardim", "inventado", "curitiba", "apto", "jose", "falso", "vendedor", "helena", "sigilosa", "oncologia", "dentista", "ana", "paula",
           "secreta", "igreja", "exemplo.com", "abc1d23", "55443", "998877", "56789", "98765", "4321", "1234", "7788990011", "12345678901", "3333", "80000", "111.222", "555.666", "999.888", "123.123", "12.345.678", "19.909", "12.34.56")


class Limpar(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.limpo, cls.conta, cls.fichas, cls.ano = d.limpar(TEXTO)

    def test_nada_pessoal_sobra(self):
        plano = c.simples(self.limpo)
        self.assertEqual([x for x in PRIVADO if re.search(rf"(?<![\w.]){re.escape(x)}", plano)], [], self.limpo)

    def test_o_que_serve_fica(self):
        for x in ("240.000,00", "11.419,56", "18.200,00", "12.000,00", "310.000,00 | 352.400,00", "1.200 COTAS IVVB11", "R$ 265,50", "CDB BANCO XPTO", "FINANCIADO NA CAIXA EM 360 PARCELAS",
                  "10/05/2019", "FORD KA 2020", "DEDUÇÕES LEGAIS", "41.800,25", "[empresa 1]", "12.500,00", "2.275,08", "Nascimento: 1984", "Estado: PR", "nascido em 2021", "EMPREGADO DE EMPRESA", "BANCO DO BRASIL", "3.210,00", "2.400,00", "1.150,00", "SEGURADORA EXEMPLO PREVIDENCIA"):
            self.assertIn(x, self.limpo)
        self.assertEqual(self.ano, "2026")

    def test_ficha_de_doacoes_sai_inteira(self): self.assertNotIn("## DOAC", self.limpo); self.assertNotIn("500,00\n", self.limpo.replace("7.500,00", ""))

    def test_recusa_o_que_nao_reconhece(self):
        for texto in ("RECIBO DE ENTREGA\n" + "x " * 300, "", "RESUMO\nImposto 10,00\n"):
            with self.assertRaises(c.Erro) as e: d.limpar(texto)
            self.assertIn("nao gravei nada", str(e.exception))

    def test_um_nome_que_escapa_impede_a_gravacao(self):
        with mock.patch.object(d.Limpeza, "linha", lambda self, t: t), self.assertRaises(c.Erro): d.limpar(TEXTO)


class Comando(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        for alvo in (mock.patch.object(perfis, "PERFIS", Path(tmp.name) / "perfil"), mock.patch.object(d, "abrir", lambda p: True), mock.patch.object(d, "ler_pdf", lambda p: TEXTO)): alvo.start(); self.addCleanup(alvo.stop)
        self.pessoa = perfis.PERFIS / "marcos"; self.pessoa.mkdir(parents=True)

    def roda(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as s: d.principal(["marcos", *args])
        return s.getvalue()

    def pdf(self, nome="11122233344-IRPF-A-2026.pdf"): (self.pessoa / "declaracao").mkdir(exist_ok=True); (self.pessoa / "declaracao" / nome).write_bytes(b"%PDF")

    def test_sem_pdf_e_com_dois(self):
        self.assertIn("SEM PDF", self.roda()); self.pdf(); self.pdf("outro.pdf"); saida = self.roda()
        self.assertIn("MAIS DE UM", saida); self.assertNotIn("111222", saida)

    def test_a_tela_nao_mostra_conteudo(self):
        self.pdf(); saida = self.roda()
        self.assertNotRegex(saida, r"240\.000|IVVB11|111222|Marcos A|352"); self.assertRegex(saida, r"\d+ CPF")
        self.assertFalse(list(self.pessoa.glob("*.txt")), "nada sai da pasta trancada antes do ok")

    def test_aprovar_leva_o_que_a_pessoa_editou(self):
        self.pdf(); self.roda(); f = self.pessoa / "declaracao" / d.CONFERIR
        f.write_text(f.read_text(encoding="utf-8").replace("FORD KA 2020", ""), encoding="utf-8"); self.roda("--aprovado")
        pronto = (self.pessoa / "declaracao-2026.txt"); texto = pronto.read_text(encoding="utf-8")
        self.assertNotIn("FORD KA", texto); self.assertNotIn("CONFIRA ANTES", texto); self.assertFalse(f.exists()); self.assertEqual(pronto.stat().st_mode & 0o777, 0o600)

    def test_descartar(self):
        self.pdf(); self.roda(); self.roda("--descartar"); self.assertEqual([x.suffix for x in (self.pessoa / "declaracao").iterdir()], [".pdf"])
        with self.assertRaises(c.Erro): self.roda("--aprovado")


if __name__ == "__main__":
    unittest.main()
