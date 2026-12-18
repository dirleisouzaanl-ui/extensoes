#!/usr/bin/env python3
"""Prazo — Juizado Especial Cível de Assis Chateaubriand/TJPR, processo eletrônico, 1ª instância.
Mesma regra da skill revisa-certidao-preparo e da extensão (painel "Novo Cálculo de Prazo"):

  Leitura da intimação = SEMPRE a coluna "Data de Leitura" do PROJUDI
    → Começo (= Data da Publicação) = 1º dia útil após a leitura (EXCLUÍDO, não conta)
    → Dia 1 = 1º dia útil após o Começo
    → Dia N = vencimento
  - Dia Não Útil (foro fechado): pula.
  - Prorrogação de Prazo (foro aberto): conta como dia útil; só se cair no Dia N o vencimento passa ao
    próximo dia útil (repete se o seguinte também for prorrogação).
  - Recesso 20/12 a 20/01 (art. 220 CPC): suspende; retomada no 1º dia útil após 20/01.
  Caso de controle: leitura 07/03/2026 → Começo 09/03 → Dia 1 10/03 → vencimento 23/03/2026.

Uso:
  prazo.py --leitura 07/03/2026                       # Data de Leitura do PROJUDI (10 dias úteis)
  prazo.py --publicacao 09/03/2026                    # Data da Publicação (= Começo), como no formulário
  opções: --dias 10 (padrão) · --contagem uteis|corridos (padrão uteis) · --detalhado
"""
import argparse, json, os, sys
from datetime import date, timedelta
from urllib.parse import urlencode

AQUI = os.path.dirname(os.path.abspath(__file__))
TAB = json.load(open(os.path.join(AQUI, "..", "references", "feriados_tjpr.json"), encoding="utf-8"))
DIAS = ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"]
CURTA = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
LINK = "https://claude.ai/artifact/C5dzv1anpXiBJSRzVwhgxC"


def br(d):
    return d.strftime("%d/%m/%Y")


def parse(s):
    dd, mm, aa = map(int, s.strip().split("/"))
    return date(aa, mm, dd)


def situacao(d):
    """(tipo, nome): tipo em 'recesso', 'sabado', 'domingo', 'feriado' ou None (dia útil)."""
    if (d.month == 12 and d.day >= 20) or (d.month == 1 and d.day <= 20):
        return "recesso", "Recesso Forense"
    if d.weekday() == 5:
        return "sabado", "Final de Semana"
    if d.weekday() == 6:
        return "domingo", "Final de Semana"
    f = TAB["fixos"].get(d.strftime("%m-%d"))
    if f:
        return "feriado", f
    a = TAB["nao_uteis"].get(str(d.year), {}).get(d.isoformat())
    if a:
        return "feriado", a
    return None, ""


def util(d):
    return situacao(d)[0] is None


def prorrogacao(d):
    return d.isoformat() in TAB["prorrogacoes"].get(str(d.year), [])


def prox_util(d):
    d += timedelta(1)
    while not util(d):
        d += timedelta(1)
    return d


def calcular(publicacao, dias=10, contagem="uteis", leitura=None):
    corridos = contagem == "corridos"
    linhas, pulados, anos, recesso = [], [], set(), None

    def linha(d, cont, tipo, nome=""):
        anos.add(d.year)
        fds = tipo in ("sabado", "domingo") or (tipo == "recesso" and d.weekday() >= 5)
        rot = "Final de Semana" if fds else nome
        linhas.append({"data": d, "contagem": cont, "tipo": "fds" if fds else tipo, "texto": f"{br(d)} - {CURTA[d.weekday()]}" + (f" ({rot})" if rot else "")})

    def nao_util(d, cont=""):
        nonlocal recesso
        t, nome = situacao(d)
        if t == "recesso":
            recesso = [recesso[0] if recesso else d, d]
        if t == "feriado":
            pulados.append(f"{br(d)} — {nome}")
        linha(d, cont, t, nome)

    d = publicacao
    n, dia1 = 0, None
    while n < dias:
        d += timedelta(1)
        t, _ = situacao(d)
        if t == "recesso" or ((dia1 is None or not corridos) and not util(d)):
            nao_util(d)
            continue
        n += 1
        dia1 = dia1 or d
        if n < dias:
            if util(d):
                linha(d, str(n), "prorrog" if prorrogacao(d) else "dia", "Prorrogação de Prazo" if prorrogacao(d) else "")
            else:
                nao_util(d, str(n))
    venc, deslocou = d, []
    while not util(venc) or prorrogacao(venc):
        deslocou.append(venc)
        venc = prox_util(venc)
    if deslocou:
        t, nome = situacao(d)
        linha(d, str(dias), "prorrog" if prorrogacao(d) else t, ("Prorrogação de Prazo" if prorrogacao(d) else nome) + f" — vencimento desloca para {br(venc)}")
        x = d + timedelta(1)
        while x <= venc:
            if not util(x):
                nao_util(x)
            elif x < venc:
                linha(x, "", "prorrog", "Prorrogação de Prazo")
            x += timedelta(1)
        linha(venc, "→", "venc", "Vencimento")
    else:
        linha(venc, str(dias), "venc", "")
    retomada = None
    if recesso:
        ano = recesso[1].year if recesso[1].month == 1 else recesso[1].year + 1
        retomada = prox_util(date(ano, 1, 20))
        pulados.append(f"{br(recesso[0])} a {br(recesso[1])} — Recesso forense (art. 220 CPC)")
    avisos = []
    for a in sorted(anos | {publicacao.year}):
        if a in TAB["provisorios"]:
            avisos.append(f"A contagem toca {a}: calendário PROVISÓRIO; conferir pontes e prorrogações no decreto do TJPR.")
        elif str(a) not in TAB["nao_uteis"]:
            avisos.append(f"Calendário local não disponível para o período ({a}): aplicados só fins de semana, feriados fixos e recesso.")
    return {"leitura": leitura, "publicacao": publicacao, "dia1": dia1, "vencimento": venc, "deslocou": deslocou,
            "linhas": linhas, "pulados": pulados, "recesso": recesso, "retomada": retomada, "avisos": avisos}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--leitura", help="Data de Leitura do PROJUDI (dd/mm/aaaa)")
    g.add_argument("--publicacao", help="Data da Publicação = Começo (dd/mm/aaaa)")
    ap.add_argument("--dias", type=int, default=10)
    ap.add_argument("--contagem", choices=["uteis", "corridos"], default="uteis")
    ap.add_argument("--detalhado", action="store_true")
    a = ap.parse_args()
    leitura = parse(a.leitura) if a.leitura else None
    pub = prox_util(leitura) if leitura else parse(a.publicacao)
    r = calcular(pub, a.dias, a.contagem, leitura)
    tipo = "ÚTEIS" if a.contagem == "uteis" else "CORRIDOS"
    print(f"PRAZO DE {a.dias} DIAS {tipo} — JEC Assis Chateaubriand/TJPR, processo eletrônico")
    if leitura:
        print(f"Data de Leitura [L]: {br(leitura)}")
    print(f"Data da Publicação / Começo (excluído) [{'C' if leitura else 'L'}]: {br(pub)}")
    print(f"Dia 1 [C]: {br(r['dia1'])}")
    v = r["vencimento"]
    print(f"RESULTADO — Data final [C]: {br(v)} ({DIAS[v.weekday()]})")
    if r["deslocou"]:
        print("Vencimento deslocado: Dia " + str(a.dias) + " em " + ", ".join(br(x) for x in r["deslocou"]) + " (prorrogação ou dia não útil)")
    if r["retomada"]:
        print(f"Recesso: {br(r['recesso'][0])} a {br(r['recesso'][1])} · retomada em {br(r['retomada'])}"
              f" — na certidão: \", observada a suspensão do recesso forense (20/12 a 20/01), com retomada em {br(r['retomada'])}\"")
    if r["pulados"]:
        print("Dias não úteis (além de fins de semana): " + "; ".join(r["pulados"]))
    if leitura and util(leitura):
        alt = calcular(leitura, a.dias, a.contagem, leitura)["vencimento"]
        print(f"PONTO DE ATENÇÃO: leitura em dia útil — pela regra alternativa (art. 224 CPC c/c art. 5º, §1º, Lei 11.419/06: "
              f"Dia 1 = 1º dia útil após a leitura) o prazo terminaria em {br(alt)}. Se a interposição for depois de {br(alt)} "
              f"e até {br(v)}, avisar na entrega da certidão.")
    if a.dias != 10 or a.contagem != "uteis":
        print("ATENÇÃO: Recurso Inominado = 10 dias úteis (arts. 42 e 12-A da Lei 9.099/95).")
    if a.detalhado:
        print("\nCONTAGEM | DATA")
        for l in r["linhas"]:
            print(f"{(l['contagem'] or 'X'):>8} | {l['texto']}")
    q = {"publicacao": br(pub), "dias": a.dias, "contagem": a.contagem}
    if leitura:
        q["leitura"] = br(leitura)
    print(f"LINK: {LINK}?{urlencode(q)}")
    for av in r["avisos"]:
        print("ATENÇÃO: " + av)


if __name__ == "__main__":
    main()
