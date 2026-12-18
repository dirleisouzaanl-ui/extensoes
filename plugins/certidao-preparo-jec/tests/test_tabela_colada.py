#!/usr/bin/env python3
"""Testes da tabela de intimações colada (--leituras). Só dados fictícios: roda em qualquer máquina.

Uso: python3 tests/test_tabela_colada.py   → "Tudo certo" ou a lista de falhas."""
import importlib.util, os, sys
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
SK = os.path.join(AQUI, "..", "skills")


def carrega(nome, *partes):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(SK, *partes))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


LT = carrega("linha_tempo", "linha-tempo-recursal", "scripts", "linha_tempo.py")
C = carrega("certidao", "certidao-preparo", "scripts", "certidao.py")
P, _ = C.acha_prazo(os.path.join(SK, "certidao-preparo", "calendario", "scripts", "prazo.py"))

PARTES = [{"nome": "MARIA DA SILVA TESTE"}, {"nome": "ACME CRÉDITO S.A."}, {"nome": "BETA COMÉRCIO LTDA"}]
CAB = ("CONFIRMADA A INTIMAÇÃO ELETRÔNICA\tReferente ao evento (seq. 54) HOMOLOGADA A DECISÃO DO JUIZ LEIGO "
       "(03/11/2026) e ao evento de expedição seq. 55.\n")
# cópia do + da intimação no navegador (colunas separadas por tabulação)
TAB = ("Nome\tPrazo\tUrgente\tPessoal\tOnline\tData de Leitura\tData de Cumprimento\tData Decurso\tData de Renúncia de Prazo\tStatus\tLeitor\n"
       "Promovente\n"
       "MARIA DA SILVA TESTE\t10 dias úteis\tNão\tNão\tSim\t10/11/2026 09:12\t-\t-\t10/11/2026 09:15\tLIDA, RENÚNCIA DE PRAZO\tJoana Exemplo Lima\n"
       "Promovido\n"
       "ACME CRÉDITO S.A.\t10 dias úteis\tNão\tNão\tSim\t16/11/2026 23:59\t-\t02/12/2026\t-\tLIDA, PRAZO VENCIDO\tProjudi\n"
       "BETA COMÉRCIO LTDA\t10 dias úteis\tNão\tNão\tSim\t-\t-\t-\t-\tAGUARDANDO LEITURA\t-\n")
# a mesma tabela como sai no PDF exportado (cada célula quebrada em várias linhas)
PDF = """Data: 10/11/2026
Movimentação: CONFIRMADA A INTIMAÇÃO ELETRÔNICA
Complemento: Referente ao evento (seq. 54) HOMOLOGADA A DECISÃO DO JUIZ LEIGO
(03/11/2026) e ao evento de expedição seq. 55.
Por: SISTEMA PROJUDI
Intimações
Nome Prazo Urgente Pessoal Online Data de
Leitura
Data de
Cumpriment
o
Data
Decurso
Data de
Renúncia de
Prazo
Status Leitor
Promovente
MARIA DA SILVA TESTE 10 dias úteis Não Não Sim 10/11/2026
09:12
- - 10/11/2026
09:15
LIDA, RENÚNCIA DE PRAZO Joana
Exemplo
Lima
Promovido
ACME CRÉDITO
S.A.
10 dias úteis Não Não Sim 16/11/2026
23:59
- 02/12/2026 - LIDA, PRAZO VENCIDO Projudi
BETA COMÉRCIO LTDA 10 dias úteis Não Não Sim - - - - AGUARDANDO LEITURA -
"""
# cópia da lista de movimentações da tela: "Polo Ativo/Passivo", leitura automática no Leitor e DJEN na coluna Online
H2 = "Nome\tPrazo\tUrgente\tIntimação Pessoal\tIntimação Online\tData de Leitura\tData de Cumprimento\tData Decurso\tData de Renúncia de Prazo\tStatus\tLeitor\n"
TELA = (" Intimações\t56\t10/11/2026 11:24:09\tCONFIRMADA A INTIMAÇÃO ELETRÔNICA\n"
        "Referente ao evento (seq. 54) HOMOLOGADA A DECISÃO DO JUIZ LEIGO (03/11/2026) e ao evento de expedição seq. 55.\nSISTEMA PROJUDI\n"
        "Polo Ativo\n" + H2 +
        "MARIA DA SILVA TESTE\t10 dias úteis\tNão\tNão\tSim \t16/11/2026 23:59\t-\t-\t10/11/2026 11:24\tLIDA, RENÚNCIA DE PRAZO\tJoana Exemplo Lima\n\n"
        "Polo Passivo\n" + H2 +
        "ACME CRÉDITO S.A.\t10 dias úteis\tNão\tNão\tSim \t16/11/2026 23:59\t-\t02/12/2026\t-\tLIDA, PRAZO VENCIDO\t"
        "ACME CRÉDITO S.A.(Leitura automática em 14/11/2026 às 23:59)\n\n"
        " Intimações\t46\t12/06/2026 00:26:54\tCONFIRMADA A INTIMAÇÃO ELETRÔNICA\n"
        "Referente ao evento (seq. 35) JUNTADA DE ATO ORDINATÓRIO (01/06/2026) e ao evento de expedição seq. 37.\nSISTEMA PROJUDI\n"
        "Polo Passivo\n" + H2 +
        "ACME CRÉDITO S.A.\t5 dias úteis\tNão\tNão\tSim  Data de veiculação no DJEN: 10/06/2026\t11/06/2026 23:59\t-\t19/06/2026\t-\t"
        "LIDA, PRAZO VENCIDO\tACME CRÉDITO S.A.(Leitura automática em 11/06/2026 às 23:59)\n")
# tabela exportada no PDF com a data do DJEN na coluna Online (não pode virar Data de Leitura)
EXPORTADA = """Status Leitor
Promovido
ACME CRÉDITO S.A. 5 dias úteis Não Não Sim Data de
veiculação no
DJEN:
10/06/2026
11/06/2026
23:59
- 19/06/2026 - LIDA, PRAZO
VENCIDO
ACME CRÉDITO S.A.(Leitura
automática em
11/06/2026 às
23:59)
"""
INTS = [{"seq": 55, "data": "04/11/2026", "mov": "EXPEDIÇÃO DE INTIMAÇÃO", "erro_exportacao": True},
        {"seq": 56, "data": "10/11/2026", "mov": "CONFIRMADA A INTIMAÇÃO ELETRÔNICA", "erro_exportacao": True}]
falhas = []


def confere(nome, obtido, esperado):
    if obtido != esperado:
        falhas.append(f"{nome}: esperado {esperado!r}, obtido {obtido!r}")


def mc():
    return {"ato_base": {"seq": 54, "data": "03/11/2026"}, "avisos": []}


def certidao_m(cols):
    return {"ato_base": {"seq": 54, "data": "03/11/2026"}, "intimacoes_ato_base": INTS, "leituras_coladas": cols}


# 1. leitura das linhas nos dois formatos
for fmt, txt in (("navegador", CAB + TAB), ("PDF", PDF)):
    lin = {x["nome"]: x for x in LT.linhas_coladas(txt, [p["nome"] for p in PARTES])}
    confere(f"{fmt}: linhas", sorted(lin), sorted(p["nome"] for p in PARTES))
    if len(lin) == 3:
        mr, ac, be = lin["MARIA DA SILVA TESTE"], lin["ACME CRÉDITO S.A."], lin["BETA COMÉRCIO LTDA"]
        confere(f"{fmt}: leitura de MARIA", (mr["leitura"], mr["renuncia"], mr["status"]), ("10/11/2026 09:12", "10/11/2026 09:15", "LIDA, RENUNCIA DE PRAZO"))
        confere(f"{fmt}: leitor de MARIA", mr["leitor"], "Joana Exemplo Lima")
        confere(f"{fmt}: leitura de ACME", (ac["leitura"], ac["decurso"], ac["status"], ac["online"]), ("16/11/2026 23:59", "02/12/2026", "LIDA, PRAZO VENCIDO", "SIM"))
        confere(f"{fmt}: BETA sem leitura", (be["leitura"], be["status"]), ("-", "AGUARDANDO LEITURA"))

for fmt, txt in (("tela", TELA), ("tela sem tabulações", TELA.replace("\t", "  "))):
    lin = LT.linhas_coladas(txt, [p["nome"] for p in PARTES])
    mr = [x for x in lin if x["nome"] == "MARIA DA SILVA TESTE"]
    ac = sorted((x for x in lin if x["nome"] == "ACME CRÉDITO S.A."), key=lambda x: x["prazo"])
    confere(f"{fmt}: leitor de MARIA", [x["leitor"] for x in mr], ["Joana Exemplo Lima"])
    confere(f"{fmt}: ACME, leitura automática", [(x["leitura"], x.get("automatica"), x["decurso"], x.get("djen")) for x in ac],
            [("16/11/2026 23:59", "14/11/2026 23:59", "02/12/2026", None), ("11/06/2026 23:59", "11/06/2026 23:59", "19/06/2026", "10/06/2026")])
ex = LT.tabela_intimacoes(EXPORTADA)
confere("PDF exportado com DJEN", [(x.get("leitura"), x.get("decurso"), x.get("djen")) for x in ex], [("11/06/2026 23:59", "19/06/2026", "10/06/2026")])

# 2. a tabela tem de ser a da intimação da decisão que abre o prazo (ato-base, mov. 54)
x = mc(); cols = LT.tabela_colada(CAB + TAB, PARTES, x, "t.txt")
confere("tabela certa: usada", [(c.get("ref_seq"), c.get("exp_seq"), len(c["linhas"])) for c in cols], [(54, 55, 3)])
confere("tabela certa: sem aviso", x["avisos"], [])
x = mc(); cols = LT.tabela_colada((CAB + TAB).replace("(seq. 54)", "(seq. 30)"), PARTES, x, "t.txt")
confere("outro evento: descartada", (cols, len(x["avisos"]), "seq. 30" in "".join(x["avisos"])), ([], 1, True))
x = mc(); cols = LT.tabela_colada(TAB.replace("10/11/2026 09:12", "01/06/2026 09:12"), PARTES, x, "t.txt")
confere("leitura anterior à decisão: descartada", (cols, "anterior" in "".join(x["avisos"])), ([], True))
x = mc(); cols = LT.tabela_colada("Promovente\nMARIA DA SILVA TESTE\n", PARTES, x, "t.txt")
confere("sem linhas: descartada", (cols, "não achei" in "".join(x["avisos"])), ([], True))
duas = (CAB + TAB).replace("(seq. 54)", "(seq. 30)").replace("seq. 55", "seq. 31").replace("10/11/2026", "01/06/2026") \
       .replace("16/11/2026", "08/06/2026") + CAB + TAB
x = mc(); cols = LT.tabela_colada(duas, PARTES, x, "t.txt")
confere("duas tabelas: fica a do ato-base", ([c.get("ref_seq") for c in cols], x["avisos"]), ([54], []))

# 3. a certidão usa a Data de Leitura colada e cita a CONFIRMADA (mov. 56)
cols = LT.tabela_colada(CAB + TAB, PARTES, mc(), "t.txt")
r = C.intimacao(certidao_m(cols), "ACME CRÉDITO S.A.", P)
confere("certidão: leitura colada", (r["tipo"], r["data"], r["seq"], bool(r.get("confirmar"))), ("leitura", "16/11/2026", 56, False))
x = mc(); cols = LT.tabela_colada(TELA, PARTES, x, "t.txt")  # tela: a do evento 35 fica de fora
r = C.intimacao(certidao_m(cols), "ACME CRÉDITO S.A.", P)
confere("certidão: leitura automática", (r["tipo"], r["data"], r["seq"], x["avisos"]), ("leitura", "16/11/2026", 56, []))
confere("certidão: nota da leitura automática", "leitura automática em 14/11/2026 às 23:59, dia não útil" in r["obs"], True)
cols = LT.tabela_colada(TAB, PARTES, mc(), "t.txt")  # só as linhas, sem o cabeçalho do movimento
r = C.intimacao(certidao_m(cols), "ACME CRÉDITO S.A.", P)
confere("certidão: só as linhas", (r["tipo"], r["data"], r["seq"]), ("leitura", "16/11/2026", 56))
r = C.intimacao(certidao_m(cols), "BETA COMÉRCIO LTDA", P)
confere("certidão: sem leitura → tácita", (r["tipo"], r["data"], "ainda não tem Data de Leitura" in r["obs"]), ("tacita", "16/11/2026", True))
cols = LT.tabela_colada(TAB.replace("16/11/2026 23:59", "10/12/2026 09:00"), PARTES, mc(), "t.txt")
r = C.intimacao(certidao_m(cols), "ACME CRÉDITO S.A.", P)
confere("certidão: leitura fora do período → tácita", (r["tipo"], bool(r.get("confirmar")), "fora do período" in r["obs"]), ("tacita", True, True))

# 4. contagem a partir da leitura (Começo excluído; 20/11 não é dia útil)
confere("contagem: leitura 16/11/2026", C.contar(P, {"tipo": "leitura", "data": "16/11/2026"})["vencimento"], date(2026, 12, 2))
confere("contagem: leitura 04/11/2026", C.contar(P, {"tipo": "leitura", "data": "04/11/2026"})["vencimento"], date(2026, 11, 19))

if falhas:
    print("FALHAS:\n - " + "\n - ".join(falhas))
    sys.exit(1)
print("Tudo certo")
