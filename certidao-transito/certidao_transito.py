#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Certidão de Trânsito em Julgado — processo penal / execução penal.

Lê os dados do processo e das intimações (arquivo JSON), conta os prazos
recursais segundo o CPP e expede a certidão em TXT, HTML (para impressão)
e DOCX (se o pacote python-docx estiver instalado).

Regras de contagem aplicadas
  * Art. 798, caput e §1º, CPP — prazos contínuos; exclui-se o dia do começo.
  * Súmula 310/STF — se a intimação ocorre em dia sem expediente (ou na
    sexta-feira), o prazo começa no primeiro dia útil seguinte.
  * Art. 798, §3º, CPP — termo final em dia sem expediente prorroga-se para
    o primeiro dia útil seguinte.
  * Súmula 710/STF — o prazo corre da data da intimação, não da juntada do
    mandado.
  * Art. 798-A CPP (Lei 14.365/2022) — suspensão de 20/12 a 20/01, salvo
    réu preso e demais exceções (campo "urgente": true desativa a suspensão).
  * Lei 11.419/2006, art. 4º, §§3º-4º — DJe: publicação no 1º dia útil após a
    disponibilização; art. 5º, §3º — intimação eletrônica tácita 10 dias
    corridos após a disponibilização (prorrogada para dia útil).
  * LC 80/94 — prazo em dobro para a Defensoria Pública ("prazo_em_dobro").
  * Art. 392 CPP — a sentença condenatória exige intimação do réu E do
    defensor; o trânsito para a defesa é o do último prazo a vencer.

O script NÃO certifica trânsito para o polo que tenha recurso interposto
pendente: nesse caso, interrompe e informa.

Uso
  python3 certidao_transito.py --modelo exemplo.json      # gera JSON-modelo
  python3 certidao_transito.py dados.json                 # expede a certidão
  python3 certidao_transito.py dados.json --saida pasta/ --memoria
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# Prazos recursais usuais (em dias). Podem ser sobrescritos com "prazo_dias".
# ---------------------------------------------------------------------------
PRAZOS = {
    "apelacao": 5,                 # art. 593 CPP
    "apelacao_jecrim": 10,         # art. 82, §1º, Lei 9.099/95
    "rese": 5,                     # art. 586 CPP
    "agravo_execucao": 5,          # art. 197 LEP + Súmula 700/STF
    "embargos_declaracao": 2,      # art. 382 / 619 CPP
    "embargos_infringentes": 10,   # art. 609, p. ún., CPP
    "agravo_regimental": 5,        # art. 39 Lei 8.038/90
    "recurso_especial": 15,        # art. 1.003, §5º, CPC c/c art. 3º CPP
    "recurso_extraordinario": 15,
}

ROTULO_RECURSO = {
    "apelacao": "apelação",
    "apelacao_jecrim": "apelação (JECRIM)",
    "rese": "recurso em sentido estrito",
    "agravo_execucao": "agravo em execução",
    "embargos_declaracao": "embargos de declaração",
    "embargos_infringentes": "embargos infringentes",
    "agravo_regimental": "agravo regimental",
    "recurso_especial": "recurso especial",
    "recurso_extraordinario": "recurso extraordinário",
}

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]


# ---------------------------------------------------------------------------
# Calendário
# ---------------------------------------------------------------------------
def pascoa(ano: int) -> date:
    """Domingo de Páscoa (algoritmo de Meeus/Jones/Butcher)."""
    a = ano % 19
    b, c = divmod(ano, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * m + 114) // 31
    dia = ((h + l - 7 * m + 114) % 31) + 1
    return date(ano, mes, dia)


def feriados_nacionais(ano: int) -> dict[date, str]:
    p = pascoa(ano)
    fer = {
        date(ano, 1, 1): "Confraternização Universal",
        date(ano, 4, 21): "Tiradentes",
        date(ano, 5, 1): "Dia do Trabalho",
        date(ano, 9, 7): "Independência",
        date(ano, 10, 12): "Nossa Senhora Aparecida",
        date(ano, 11, 2): "Finados",
        date(ano, 11, 15): "Proclamação da República",
        date(ano, 12, 25): "Natal",
        p - timedelta(days=48): "Carnaval (segunda-feira)",
        p - timedelta(days=47): "Carnaval (terça-feira)",
        p - timedelta(days=2): "Sexta-feira Santa",
        p + timedelta(days=60): "Corpus Christi",
    }
    if ano >= 2024:  # Lei 14.759/2023
        fer[date(ano, 11, 20)] = "Dia Nacional de Zumbi e da Consciência Negra"
    return fer


class Calendario:
    def __init__(self, feriados_extra=None, suspensoes=None, urgente=False):
        self._extra: dict[date, str] = {}
        for item in feriados_extra or []:
            if isinstance(item, str):
                self._extra[parse_data(item)] = "Feriado/ponto facultativo local"
            else:
                self._extra[parse_data(item["data"])] = item.get("descricao", "Feriado local")
        self._suspensoes: list[tuple[date, date, str]] = []
        for s in suspensoes or []:
            self._suspensoes.append((parse_data(s["inicio"]), parse_data(s["fim"]),
                                     s.get("descricao", "Suspensão de prazos")))
        self.urgente = urgente
        self._cache: dict[int, dict[date, str]] = {}

    def feriado(self, d: date) -> str | None:
        if d.year not in self._cache:
            self._cache[d.year] = feriados_nacionais(d.year)
        return self._cache[d.year].get(d) or self._extra.get(d)

    def dia_util(self, d: date) -> bool:
        return d.weekday() < 5 and self.feriado(d) is None

    def suspenso(self, d: date) -> str | None:
        if not self.urgente and ((d.month == 12 and d.day >= 20) or (d.month == 1 and d.day <= 20)):
            return "Suspensão do art. 798-A CPP (20/12 a 20/01)"
        for ini, fim, desc in self._suspensoes:
            if ini <= d <= fim:
                return desc
        return None

    def motivo(self, d: date) -> str:
        if d.weekday() == 5:
            return "sábado"
        if d.weekday() == 6:
            return "domingo"
        return self.feriado(d) or self.suspenso(d) or ""

    def proximo_util(self, d: date) -> date:
        while not self.dia_util(d) or self.suspenso(d):
            d += timedelta(days=1)
        return d


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def parse_data(txt: str) -> date:
    txt = str(txt).strip()
    if "/" in txt:
        d, m, a = txt.split("/")
        return date(int(a), int(m), int(d))
    return date.fromisoformat(txt)


def br(d: date) -> str:
    return d.strftime("%d/%m/%Y")


def por_extenso(d: date) -> str:
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


class ErroCertidao(Exception):
    pass


# ---------------------------------------------------------------------------
# Modelo
# ---------------------------------------------------------------------------
@dataclass
class Intimacao:
    destinatario: str
    tipo: str                       # pessoal | eletronica | dje | edital
    recurso: str
    prazo: int
    data_ciencia: date
    inicio: date | None = None
    termo_final: date | None = None
    renuncia: date | None = None
    obs: list[str] = field(default_factory=list)
    descricao_intimacao: str = ""

    @property
    def data_limite(self) -> date:
        return self.renuncia or self.termo_final  # type: ignore[return-value]


@dataclass
class Polo:
    nome: str
    intimacoes: list[Intimacao]
    transito: date | None = None
    informado: bool = False


def resolver_ciencia(it: dict, cal: Calendario) -> tuple[date, str, list[str]]:
    """Data em que a parte se considera intimada (dies a quo do prazo)."""
    tipo = it.get("tipo", "pessoal").lower()
    obs: list[str] = []

    if tipo in ("pessoal", "mandado", "audiencia", "carga", "vista"):
        d = parse_data(it["data"])
        rot = {"audiencia": "em audiência", "mandado": "por mandado",
               "carga": "por carga/vista dos autos", "vista": "por vista dos autos"}.get(tipo, "pessoalmente")
        return d, f"intimado(a) {rot} em {br(d)}", obs

    if tipo == "dje":
        disp = parse_data(it["data_disponibilizacao"])
        pub = cal.proximo_util(disp + timedelta(days=1))
        obs.append(f"DJe disponibilizado em {br(disp)}; publicação considerada em {br(pub)} "
                   "(art. 4º, §3º, Lei 11.419/2006).")
        return pub, f"intimado(a) pelo DJe publicado em {br(pub)}", obs

    if tipo == "eletronica":
        disp = parse_data(it["data_disponibilizacao"])
        limite = disp + timedelta(days=10)
        consulta = it.get("data_consulta")
        if consulta and parse_data(consulta) <= limite:
            d = parse_data(consulta)
            return d, f"intimado(a) eletronicamente, com leitura em {br(d)}", obs
        tacita = cal.proximo_util(limite) if not cal.dia_util(limite) else limite
        obs.append(f"Intimação disponibilizada em {br(disp)} sem leitura; ciência tácita em "
                   f"{br(tacita)} (art. 5º, §3º, Lei 11.419/2006).")
        return tacita, f"intimado(a) eletronicamente (ciência tácita em {br(tacita)})", obs

    if tipo == "edital":
        pub = parse_data(it["data_publicacao"])
        prazo_edital = int(it.get("prazo_edital_dias", 90))
        fim = pub + timedelta(days=prazo_edital)
        obs.append(f"Edital publicado em {br(pub)}, prazo de {prazo_edital} dias, "
                   f"findo em {br(fim)} (art. 392, §1º, CPP).")
        return fim, f"intimado(a) por edital (prazo do edital findo em {br(fim)})", obs

    raise ErroCertidao(f"Tipo de intimação desconhecido: {tipo!r}")


def contar_prazo(ciencia: date, prazo: int, cal: Calendario) -> tuple[date, date, list[str]]:
    obs: list[str] = []
    inicio = cal.proximo_util(ciencia + timedelta(days=1))
    if inicio != ciencia + timedelta(days=1):
        seguinte = ciencia + timedelta(days=1)
        motivos = {cal.suspenso(seguinte + timedelta(days=k))
                   for k in range((inicio - seguinte).days)} - {None}
        motivo = "; ".join(sorted(motivos | ({"Súmula 310/STF"} if not cal.dia_util(seguinte) or not motivos else set())))
        obs.append(f"Início do prazo deslocado para {br(inicio)} ({motivo}).")
    d, contados, suspensos = inicio, 1, 0
    while contados < prazo:
        d += timedelta(days=1)
        if cal.suspenso(d):
            suspensos += 1
            continue
        contados += 1
    if suspensos:
        obs.append(f"{suspensos} dia(s) de suspensão de prazo desconsiderados na contagem.")
    final = cal.proximo_util(d)
    if final != d:
        obs.append(f"Termo final em {br(d)} ({cal.motivo(d)}); prorrogado para {br(final)} "
                   "(art. 798, §3º, CPP).")
    return inicio, final, obs


def processar(dados: dict) -> tuple[list[Polo], Calendario]:
    cfg = dados.get("calendario", {})
    cal = Calendario(cfg.get("feriados_locais"), cfg.get("suspensoes"),
                     urgente=bool(dados.get("urgente", False)))
    criterio = dados.get("criterio_data_transito", "dia_seguinte")
    if criterio not in ("dia_seguinte", "ultimo_dia"):
        raise ErroCertidao("criterio_data_transito deve ser 'dia_seguinte' ou 'ultimo_dia'.")

    recurso_padrao = dados.get("recurso_cabivel", "apelacao")
    polos: list[Polo] = []
    for p in dados["polos"]:
        nome = p["nome"]
        if p.get("data_transito_informada"):
            polos.append(Polo(nome, [], parse_data(p["data_transito_informada"]), informado=True))
            continue
        lista: list[Intimacao] = []
        for it in p.get("intimacoes", []):
            dest = it.get("destinatario", nome)
            if it.get("recurso_interposto"):
                raise ErroCertidao(
                    f"Há recurso interposto por {dest} ({nome}). Não há trânsito em julgado "
                    "para esse polo enquanto o recurso estiver pendente.")
            recurso = it.get("recurso", recurso_padrao)
            prazo = int(it.get("prazo_dias", PRAZOS.get(recurso, 0)))
            if prazo <= 0:
                raise ErroCertidao(f"Prazo não definido para o recurso {recurso!r} ({dest}).")
            obs: list[str] = []
            if it.get("prazo_em_dobro"):
                prazo *= 2
                obs.append("Prazo em dobro (Defensoria Pública — LC 80/94).")
            ciencia, desc, o1 = resolver_ciencia(it, cal)
            inicio, termo, o2 = contar_prazo(ciencia, prazo, cal)
            renuncia = parse_data(it["data_renuncia"]) if it.get("data_renuncia") else None
            if renuncia:
                obs.append(f"Renúncia/desistência ao direito de recorrer em {br(renuncia)}.")
            lista.append(Intimacao(dest, it.get("tipo", "pessoal"), recurso, prazo, ciencia,
                                   inicio, termo, renuncia, obs + o1 + o2, desc))
        if not lista:
            raise ErroCertidao(f"Polo {nome!r} sem intimações nem data de trânsito informada.")
        ultimo = max(i.data_limite for i in lista)
        todos_renunciaram = all(i.renuncia for i in lista)
        if todos_renunciaram or criterio == "ultimo_dia":
            transito = ultimo
        else:
            transito = ultimo + timedelta(days=1)
        polos.append(Polo(nome, lista, transito))
    return polos, cal


# ---------------------------------------------------------------------------
# Redação
# ---------------------------------------------------------------------------
def montar_texto(dados: dict, polos: list[Polo]) -> dict:
    proc = dados.get("processo", {})
    dec = dados.get("decisao", {})
    criterio = dados.get("criterio_data_transito", "dia_seguinte")

    cabecalho = [l for l in dados.get("cabecalho", []) if l]
    ident = []
    for rot, chave in (("Autos nº", "numero"), ("Classe", "classe"), ("Autor", "autor"),
                       ("Réu/Executado", "reu"), ("Vara/Juízo", "vara")):
        if proc.get(chave):
            ident.append(f"{rot}: {proc[chave]}")

    tipo_dec = dec.get("tipo", "sentença")
    trecho_dec = f"a {tipo_dec}" if tipo_dec.lower() in ("sentença", "decisão") else f"o {tipo_dec}"
    if dec.get("data"):
        trecho_dec += f" proferid{'a' if trecho_dec.startswith('a ') else 'o'} em {br(parse_data(dec['data']))}"
    if dec.get("movimento"):
        trecho_dec += f" (mov. {dec['movimento']})"

    partes = [f"para {p.nome} em {br(p.transito)}" for p in polos]  # type: ignore[arg-type]
    if len(partes) > 1:
        transitos = ", ".join(partes[:-1]) + " e " + partes[-1]
    else:
        transitos = partes[0]

    corpo = (f"CERTIFICO, para os devidos fins, que {trecho_dec} TRANSITOU EM JULGADO "
             f"{transitos}, tendo decorrido os prazos recursais sem interposição de recurso, "
             "conforme discriminado abaixo.")

    detalhes = []
    for p in polos:
        if p.informado:
            detalhes.append(f"{p.nome}: trânsito em julgado em {br(p.transito)} (data informada).")  # type: ignore[arg-type]
            continue
        for i in p.intimacoes:
            quem = i.destinatario if i.destinatario.lower() in p.nome.lower() else f"{i.destinatario} ({p.nome})"
            if i.renuncia:
                detalhes.append(f"{quem}: {i.descricao_intimacao}; "
                                f"renunciou ao direito de recorrer em {br(i.renuncia)}.")
            else:
                detalhes.append(
                    f"{quem}: {i.descricao_intimacao}; prazo de {i.prazo} dias "
                    f"para {ROTULO_RECURSO.get(i.recurso, i.recurso)}, com início em "
                    f"{br(i.inicio)} e término em {br(i.termo_final)}, sem recurso.")  # type: ignore[arg-type]

    geral = max(p.transito for p in polos)  # type: ignore[type-var]
    fecho_transito = (f"Trânsito em julgado para ambas as partes em {br(geral)}."
                      if len(polos) > 1 else "")
    if criterio == "dia_seguinte":
        nota = "Data do trânsito: dia seguinte ao término do último prazo recursal."
    else:
        nota = "Data do trânsito: último dia do prazo recursal."

    local = dados.get("local", "")
    emissao = parse_data(dados["data_emissao"]) if dados.get("data_emissao") else date.today()
    assin = dados.get("assinatura", {})

    return {
        "cabecalho": cabecalho,
        "titulo": "CERTIDÃO DE TRÂNSITO EM JULGADO",
        "identificacao": ident,
        "corpo": corpo,
        "detalhes": detalhes,
        "fecho_transito": fecho_transito,
        "nota": nota,
        "fe": "O referido é verdade e dou fé.",
        "local_data": f"{local + ', ' if local else ''}{por_extenso(emissao)}.",
        "assinatura": [assin.get("nome", ""), assin.get("cargo", "")],
        "geral": geral,
    }


def memoria_calculo(polos: list[Polo]) -> list[str]:
    linhas = []
    for p in polos:
        linhas.append(f"[{p.nome}]")
        if p.informado:
            linhas.append(f"  Data de trânsito informada manualmente: {br(p.transito)}")  # type: ignore[arg-type]
            continue
        for i in p.intimacoes:
            linhas.append(f"  {i.destinatario} — {i.tipo}; ciência {br(i.data_ciencia)}; "
                          f"prazo {i.prazo} dias; início {br(i.inicio)}; término {br(i.termo_final)}")  # type: ignore[arg-type]
            for o in i.obs:
                linhas.append(f"    • {o}")
        linhas.append(f"  => Trânsito para {p.nome}: {br(p.transito)}")  # type: ignore[arg-type]
    return linhas


def gerar_txt(t: dict, memoria: list[str] | None) -> str:
    out = [*t["cabecalho"], "", t["titulo"].center(70), "", *t["identificacao"], "",
           t["corpo"], ""]
    out += [f"  - {d}" for d in t["detalhes"]]
    if t["fecho_transito"]:
        out += ["", t["fecho_transito"]]
    out += ["", t["fe"], "", t["local_data"], "", "", "_" * 40, *[a for a in t["assinatura"] if a]]
    out += ["", f"({t['nota']})"]
    if memoria:
        out += ["", "=" * 70, "MEMÓRIA DE CÁLCULO (não integra a certidão)", "=" * 70, *memoria]
    return "\n".join(out) + "\n"


def gerar_html(t: dict, memoria: list[str] | None) -> str:
    e = html.escape
    cab = "".join(f"<div>{e(c)}</div>" for c in t["cabecalho"])
    ident = "".join(f"<div>{e(i)}</div>" for i in t["identificacao"])
    det = "".join(f"<li>{e(d)}</li>" for d in t["detalhes"])
    assin = "".join(f"<div>{e(a)}</div>" for a in t["assinatura"] if a)
    mem = ""
    if memoria:
        mem = ('<section class="memoria"><h2>Memória de cálculo (não integra a certidão)</h2><pre>'
               + e("\n".join(memoria)) + "</pre></section>")
    fecho = f"<p>{e(t['fecho_transito'])}</p>" if t["fecho_transito"] else ""
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Certidão de Trânsito em Julgado</title>
<style>
 @page {{ size: A4; margin: 2.5cm 2cm; }}
 body {{ font-family: "Times New Roman", serif; font-size: 12pt; line-height: 1.5; color:#000; background:#fff;
        max-width: 17cm; margin: 1cm auto; padding: 0 16px; }}
 .cab {{ text-align:center; font-weight:bold; text-transform:uppercase; font-size:11pt; }}
 h1 {{ text-align:center; font-size:14pt; margin:28px 0; letter-spacing:1px; }}
 .ident {{ margin-bottom:20px; }}
 p, li {{ text-align: justify; }}
 .assin {{ margin-top:60px; text-align:center; }}
 .assin hr {{ width:60%; border:0; border-top:1px solid #000; }}
 .nota {{ font-size:9pt; color:#444; margin-top:30px; }}
 .memoria {{ page-break-before: always; font-size:10pt; }}
 .memoria pre {{ white-space: pre-wrap; font-family: monospace; }}
 @media print {{ .memoria {{ display: block; }} }}
</style></head><body>
<div class="cab">{cab}</div>
<h1>{e(t['titulo'])}</h1>
<div class="ident">{ident}</div>
<p>{e(t['corpo'])}</p>
<ul>{det}</ul>
{fecho}
<p>{e(t['fe'])}</p>
<p style="text-align:right">{e(t['local_data'])}</p>
<div class="assin"><hr>{assin}</div>
<div class="nota">{e(t['nota'])}</div>
{mem}
</body></html>
"""


def gerar_docx(t: dict, destino: Path) -> bool:
    try:
        from docx import Document
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.shared import Pt
    except ImportError:
        return False
    doc = Document()
    estilo = doc.styles["Normal"]
    estilo.font.name = "Times New Roman"
    estilo.font.size = Pt(12)
    for c in t["cabecalho"]:
        par = doc.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.add_run(c.upper()).bold = True
    tit = doc.add_paragraph()
    tit.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = tit.add_run(t["titulo"])
    run.bold = True
    run.font.size = Pt(14)
    for i in t["identificacao"]:
        doc.add_paragraph(i)
    par = doc.add_paragraph(t["corpo"])
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for d in t["detalhes"]:
        p = doc.add_paragraph(d, style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if t["fecho_transito"]:
        doc.add_paragraph(t["fecho_transito"])
    doc.add_paragraph(t["fe"])
    ld = doc.add_paragraph(t["local_data"])
    ld.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    doc.add_paragraph()
    for linha in ["_" * 40, *[a for a in t["assinatura"] if a]]:
        p = doc.add_paragraph(linha)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    nota = doc.add_paragraph().add_run(t["nota"])
    nota.font.size = Pt(9)
    doc.save(destino)
    return True


# ---------------------------------------------------------------------------
# Modelo de entrada
# ---------------------------------------------------------------------------
MODELO = {
    "cabecalho": [
        "Poder Judiciário do Estado do Paraná",
        "Comarca de ____________",
        "Vara de Execuções Penais",
    ],
    "processo": {
        "numero": "0000000-00.0000.8.16.0000",
        "classe": "Agravo de Execução Penal",
        "autor": "Ministério Público do Estado do Paraná",
        "reu": "[NOME DO EXECUTADO]",
        "vara": "Vara de Execuções Penais",
    },
    "decisao": {"tipo": "decisão", "data": "2026-10-01", "movimento": "123.1"},
    "recurso_cabivel": "agravo_execucao",
    "urgente": True,
    "criterio_data_transito": "dia_seguinte",
    "polos": [
        {
            "nome": "o Ministério Público",
            "intimacoes": [
                {"destinatario": "Ministério Público", "tipo": "eletronica",
                 "data_disponibilizacao": "2026-10-02", "data_consulta": "2026-10-05"}
            ],
        },
        {
            "nome": "a defesa",
            "intimacoes": [
                {"destinatario": "Defensoria Pública", "tipo": "eletronica",
                 "data_disponibilizacao": "2026-10-02", "prazo_em_dobro": True},
                {"destinatario": "Executado", "tipo": "pessoal", "data": "2026-10-08"},
            ],
        },
    ],
    "calendario": {
        "feriados_locais": [{"data": "2026-09-08", "descricao": "Feriado municipal"}],
        "suspensoes": [{"inicio": "2026-10-15", "fim": "2026-10-15",
                        "descricao": "Indisponibilidade do sistema (Decreto Judiciário nº __/2026)"}],
    },
    "local": "Cidade",
    "data_emissao": "2026-12-01",
    "assinatura": {"nome": "[Nome do servidor]", "cargo": "Analista Judiciário"},
}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Expede certidão de trânsito em julgado (processo penal/execução).")
    ap.add_argument("dados", nargs="?", help="arquivo JSON com os dados do processo")
    ap.add_argument("--modelo", metavar="ARQ", help="grava um JSON-modelo para preenchimento e sai")
    ap.add_argument("--saida", default=".", help="pasta de saída (padrão: pasta atual)")
    ap.add_argument("--nome", help="nome-base dos arquivos (padrão: certidao_transito_<processo>)")
    ap.add_argument("--memoria", action="store_true", help="anexa a memória de cálculo (TXT e HTML)")
    ap.add_argument("--sem-docx", action="store_true", help="não gera o arquivo .docx")
    a = ap.parse_args(argv)

    if a.modelo:
        Path(a.modelo).write_text(json.dumps(MODELO, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Modelo gravado em {a.modelo}")
        return 0
    if not a.dados:
        ap.error("informe o arquivo JSON (ou use --modelo para gerar um).")

    try:
        dados = json.loads(Path(a.dados).read_text(encoding="utf-8"))
        polos, _ = processar(dados)
        texto = montar_texto(dados, polos)
    except ErroCertidao as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 2
    except (KeyError, ValueError) as exc:
        print(f"ERRO nos dados de entrada: {exc!r}", file=sys.stderr)
        return 2

    mem = memoria_calculo(polos)
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    num = dados.get("processo", {}).get("numero", "processo")
    base = a.nome or "certidao_transito_" + "".join(c if c.isalnum() else "_" for c in num)

    arquivos = []
    p_txt = saida / f"{base}.txt"
    p_txt.write_text(gerar_txt(texto, mem if a.memoria else None), encoding="utf-8")
    arquivos.append(p_txt)
    p_html = saida / f"{base}.html"
    p_html.write_text(gerar_html(texto, mem if a.memoria else None), encoding="utf-8")
    arquivos.append(p_html)
    if not a.sem_docx:
        p_docx = saida / f"{base}.docx"
        if gerar_docx(texto, p_docx):
            arquivos.append(p_docx)
        else:
            print("Aviso: python-docx não instalado; .docx não gerado (pip install python-docx).")

    print("\n".join(mem))
    print(f"\nTrânsito em julgado (geral): {br(texto['geral'])}")
    print("Arquivos gerados:")
    for f in arquivos:
        print(f"  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
