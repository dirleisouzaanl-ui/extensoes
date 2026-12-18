#!/usr/bin/env python3
"""Identifica o recorrente de cada JUNTADA DE PETIÇÃO DE INTERPOSIÇÃO DE RECURSO.

Uso:  linha_tempo.py DOSSIE | recorrente.py        (ou recorrente.py LINHA_TEMPO.json)

Ordem de prova (a primeira que der resultado vale; as outras confirmam):
  1. Petição: a parte qualificada antes de "vem ... interpor/apresentar RECURSO" (ou "RECORRENTE:").
  2. Intimação cumprida: o complemento "Cumprimento de intimação" aponta a parte intimada.
  3. Advogado que juntou ("Por:") → a parte que ele representa no cadastro. Só indício:
     a parte pode ter vários advogados, e o advogado pode representar mais de uma parte.
"""
import json, re, sys, unicodedata


def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z0-9 ]", " ", re.sub(r"\s+", " ", s)).strip()


GENERICO = {"SA", "S A", "LTDA", "DO", "DA", "DE", "BRASIL", "BANCO", "INSTITUICAO", "PAGAMENTO", "PAGAMENTOS", "SERVICOS", "ME", "EIRELI",
            "SOCIEDADE", "CREDITO", "DIRETO", "FINANCEIRA", "FINANCIAMENTO", "INVESTIMENTO", "INVESTIMENTOS", "CARTAO", "CARTOES",
            "SEGUROS", "COMERCIO", "EMPRESA", "ADMINISTRADORA", "PARTICIPACOES", "CIA", "COMPANHIA"}


def chaves(nome):
    n = norm(nome).split()
    fortes = [w for w in n if len(w) > 2 and w not in GENERICO]
    return n, fortes


def espacado(s):
    """Nome com letras espaçadas pelo PDF ("A C M E S O C I E D A D E"): não serve para comparar."""
    tk = s.split()
    return len(tk) >= 4 and sum(len(x) == 1 for x in tk) > 0.6 * len(tk)


def peca_principal(r):
    """Só a peça N.1 (a petição): guia e comprovante anexos trazem outros rótulos "Recorrente/Recorrido"."""
    txt = r.get("texto_peticao", "")
    fim = [m.end() for m in re.finditer(rf"Ref\. mov\. {r['seq']}\.1\b[^\n]*", txt)]
    return txt[:fim[-1]] if fim else txt


def nome_qualificado(txt):
    """Nome da parte qualificada no início da petição: rótulo "Recorrente:" ou o trecho entre o nº do processo e o
    "vem"/"já qualificada"/"interpor", até a 1ª vírgula/parêntese."""
    t = re.sub(r"\s+", " ", txt)[:10000]
    rot = re.search(r"(?i)recorrente\s*:\s*(.{3,120}?)\s+recorrid[oa]s?\s*:", t[:6000])
    if rot and not espacado(rot.group(1)):
        return rot.group(1).strip(" ,")
    v = re.search(r"\b(v[eê]m|v[eê]em)\b[ ,]|\bj[áa] qualificad|\binterpor\b", t, re.I)
    fim = v.start() if v else len(t)
    procs = list(re.finditer(r"(?i)(processo|autos)\s*(n[º°o.]*|n\.?\s*[º°])?\s*:?\s*\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}", t[:fim]))
    ini = procs[-1].end() if procs else max(0, fim - 400)
    seg = t[ini:fim].strip(" .:-")
    m = re.match(r"([^,(“\"]{3,120})", seg)
    return m.group(1).strip() if m else ""


def casa(nome_pet, partes):
    np = set(norm(nome_pet).split())
    melhor = None
    for p in partes:
        n, fortes = chaves(p["nome"])
        if norm(p["nome"]) and norm(p["nome"]) in norm(nome_pet):
            return p, "nome completo"
        f = [w for w in fortes if w in np]
        if f and len(f) >= max(1, (len(fortes) + 1) // 2) and (melhor is None or len(f) > melhor[1]):
            melhor = (p, len(f))
    return (melhor[0], "nome parcial") if melhor else (None, "")


def pelo_advogado(por, partes):
    alvo = norm(por)
    return [p for p in partes if any(norm(a["nome"]) == alvo or alvo in norm(a["nome"]) or norm(a["nome"]) in alvo for a in p["advogados"])]


def main():
    j = json.load(open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin)
    partes = j["partes"]
    saida = []
    for r in j["marcos"]["recursos"]:
        nome_pet = nome_qualificado(peca_principal(r))
        pet, como = casa(nome_pet, partes) if nome_pet else (None, "")
        adv = pelo_advogado(r["por"], partes)
        # CPF/CNPJ do cadastro citado nos documentos do recurso (petição, guia, comprovante): vale se só uma parte aparece
        por_doc = [p for p in partes if p.get("cpf_cnpj") and p["cpf_cnpj"] in r.get("cpf_cnpj_citados", [])]
        res = {"seq": r["seq"], "data": r["data"], "juntado_por": r["por"], "complemento": r.get("complemento", "")}
        if pet and como == "nome parcial" and len(por_doc) == 1 and por_doc[0] is not pet:
            pet, como = por_doc[0], "CPF/CNPJ dos documentos do recurso; o nome escrito difere do cadastro"
        elif pet and len(por_doc) == 1 and por_doc[0] is pet:
            como += "; mesmo CPF/CNPJ do cadastro"
        elif not pet and len(por_doc) == 1:
            pet, como = por_doc[0], "CPF/CNPJ dos documentos do recurso; o nome escrito difere do cadastro"
        if pet:
            res.update(recorrente=pet["nome"], polo=pet["tipo"], fonte="petição de interposição (" + como + ")")
        elif len(adv) == 1:
            res.update(recorrente=adv[0]["nome"], polo=adv[0]["tipo"], confirmar=True,
                       fonte="pelo advogado que juntou o recurso, porque o nome escrito na petição não é o do cadastro")
        elif nome_pet:
            res.update(recorrente=nome_pet, polo=None, confirmar=True,
                       fonte="nome escrito na petição; o cadastro das partes não confirmou" + ("" if j.get("partes_fonte", "").startswith("capa") else " (a capa do processo não veio no dossiê)"))
        else:
            res.update(recorrente=None, fonte="não identificado", confirmar=True)
        if nome_pet and res.get("recorrente") and not set(norm(res["recorrente"]).split()) <= set(norm(nome_pet).split()):
            res["nome_na_peticao"] = nome_pet
        if adv and res.get("recorrente") and res["recorrente"] not in [a["nome"] for a in adv]:
            res["alerta"] = f"O advogado que juntou ({r['por']}) não consta como procurador de {res['recorrente']} no cadastro: conferir."
            res["confirmar"] = True
        if not r.get("texto_peticao"):
            res["alerta"] = (res.get("alerta", "") + " Texto da petição não veio no dossiê.").strip()
            res["confirmar"] = True
        saida.append(res)
    print(json.dumps(saida, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
