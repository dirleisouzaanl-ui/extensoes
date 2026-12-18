#!/usr/bin/env python3
"""Verifica o preparo de cada recurso e escolhe o Modelo (A, B ou C).

Uso:  preparo.py LINHA_TEMPO.json RECORRENTES.json     → JSON em stdout

  C  ente público (União, Estado, Município, autarquia, fundação pública) → isento (art. 1.007, § 1º, CPC)
  B  sem guia e AJG requerida na petição do recurso → só tempestividade
  A  pessoa privada → guia paga e comprovada em até 48 h corridas da interposição (art. 42, § 1º, Lei 9.099/95)
O dossiê traz só a DATA dos movimentos: quando a comprovação cai no 2º dia após a interposição, a conferência
hora a hora fica como ponto de atenção.
"""
import json, re, sys
from datetime import date, timedelta

PUBLICO = re.compile(r"(?i)\b(MUNIC[IÍ]PIO|ESTADO D[OEA]|UNI[ÃA]O FEDERAL|FAZENDA P[ÚU]BLICA|AUTARQUIA|FUNDA[ÇC][ÃA]O (P[ÚU]BLICA|MUNICIPAL|ESTADUAL)|INSTITUTO NACIONAL DO SEGURO|\bINSS\b|DETRAN|DEPARTAMENTO DE|PREFEITURA|C[ÂA]MARA MUNICIPAL|INSTITUTO DE PREVID[ÊE]NCIA|SERVI[ÇC]O AUT[ÔO]NOMO)")
COMPROVANTE = re.compile(r"(?i)guia|comprovante|custas|preparo|pagamento|recolhimento")


def d(s):
    a, b, c = map(int, s[:10].split("/")); return date(c, b, a)


def br(x): return x.strftime("%d/%m/%Y")


def valor(s):
    return float(s.replace(".", "").replace(",", ".")) if s else 0.0


def main():
    lt = json.load(open(sys.argv[1])); recs = json.load(open(sys.argv[2]))
    m = lt["marcos"]
    guias = {}
    for g in m["guias"]:
        if g.get("guia"):
            x = guias.setdefault(g["guia"]["numero"], {"numero": g["guia"]["numero"]})
            x.update(vinculacao_seq=g["seq"], vinculacao_data=g["data"], valor_guia=g["guia"]["valor_guia"],
                     justica_gratuita=g["guia"]["justica_gratuita"], vinculado_por=g["por"])
            if g["guia"].get("situacao") == "PAGO":
                x.update(situacao="PAGO", valor_recolhido=g["guia"]["valor_recolhido"] or x.get("valor_recolhido", ""))
        if g.get("pagamento_guia"):
            p = g["pagamento_guia"]; x = guias.setdefault(p["numero"], {"numero": p["numero"]})
            x.update(info_pagamento_seq=g["seq"], info_pagamento_data=g["data"], data_pagamento=p["data_pagamento"],
                     hora_pagamento=p["hora_pagamento"], valor_recolhido=p["valor_recolhido"], valor_guia=p["valor_guia"], situacao="PAGO")
    usadas, saida = set(), []
    recursos = {r["seq"]: r for r in m["recursos"]}
    citada_por = {}  # guia citada nos documentos de um recurso fica reservada a ele
    for r in m["recursos"]:
        for n in r.get("guias_citadas", []):
            citada_por.setdefault(n, set()).add(r["seq"])
    vistos = {}
    for rc in recs:
        r = recursos[rc["seq"]]
        nome = rc.get("recorrente") or ""
        res = {"seq": rc["seq"], "recorrente": nome, "interposicao": r["data"], "pontos": []}
        if nome in vistos:  # 2ª petição da mesma parte: aditamento/razões
            res.update(modelo=vistos[nome]["modelo"], aditamento_de=vistos[nome]["seq"])
            res["pontos"].append(f"Mov. {rc['seq']} é nova petição de {nome} (aditamento/complemento do recurso do mov. {vistos[nome]['seq']}).")
            saida.append(res); continue
        if r.get("aditamento"):  # aditamento cujo recurso original ficou fora do dossiê
            res.update(modelo=None, aditamento_de="anterior ao dossiê")
            res["pontos"].append(f"Mov. {rc['seq']} é aditamento de recurso de {nome or 'parte não identificada'} interposto antes do início do dossiê "
                                 f"(mov. {lt.get('recorte', {}).get('inicio', '?')}): gere o dossiê a partir da sentença para certificar esse recurso.")
            saida.append(res); continue
        vistos[nome] = res
        interp = d(r["data"])
        if PUBLICO.search(nome):
            res.update(modelo="C", preparo="ISENTO (art. 1.007, § 1º, CPC)", situacao="REGULAR")
        else:
            # guia: citada na petição > vinculada antes/até 48 h da interposição > vinculada depois (Secretaria)
            cand = [g for n, g in guias.items() if n not in usadas and rc["seq"] in citada_por.get(n, {rc["seq"]})]
            cit = [g for g in cand if g["numero"] in r.get("guias_citadas", [])]
            def seqg(g): return g.get("vinculacao_seq") or g.get("info_pagamento_seq") or 0
            antes = sorted([g for g in cand if seqg(g) < rc["seq"]], key=seqg)
            depois = sorted([g for g in cand if seqg(g) > rc["seq"]], key=seqg)
            # só serve guia "antes" se for posterior à decisão recorrida (ou à sentença)
            base = (m.get("ato_base") or m.get("sentenca") or {}).get("seq", 0)
            sent = (m.get("sentenca") or {}).get("seq", 0)
            antes = [g for g in antes if seqg(g) > min(base, sent)]
            g = (cit or antes[-1:] or depois[:1] or [None])[0]
            if g is None:
                if r.get("pede_gratuidade"):
                    res.update(modelo="B", preparo="AJG requerida no recurso, pendente de análise", situacao=None,
                               trecho_ajg=r["pede_gratuidade"][0])
                else:
                    res.update(modelo="A", situacao="IRREGULAR", preparo="sem guia de preparo vinculada nem comprovante")
                    res["pontos"].append("Nenhuma guia nem pedido de AJG encontrados: conferir os anexos do recurso antes de certificar IRREGULAR.")
            else:
                usadas.add(g["numero"])
                if r.get("pede_gratuidade"):
                    res["pontos"].append("A petição pede AJG, mas há guia vinculada: conferir.")
                pag = g.get("data_pagamento") or next((p["data"][:10] for p in r.get("pagamentos_anexos", [])), "")
                if not g.get("data_pagamento") and pag:
                    res["pontos"].append(f"Data do pagamento ({pag}) lida no comprovante anexado ao recurso; o PROJUDI não informou.")
                outras = sorted({p["data"][:10] for p in r.get("pagamentos_anexos", [])} - {pag}, key=d)
                if g.get("data_pagamento") and outras:
                    ok = all(d(x) <= interp + timedelta(days=2) for x in outras + [pag])
                    res["pontos"].append(f"O PROJUDI informa o pagamento em {pag}; o comprovante anexado ao recurso diz {', '.join(outras)}. "
                                         + ("As duas datas cabem no prazo de 48 h: o resultado não muda." if ok else "Conferir: uma das datas passa das 48 h."))
                res.update(modelo="A", guia=g["numero"], data_pagamento=pag, valor=g.get("valor_recolhido") or g.get("valor_guia", ""),
                           valor_guia=g.get("valor_guia", ""), guia_detalhe=g)
                # comprovação: anexos do recurso ou informação de pagamento no PROJUDI
                comp_rec = any(COMPROVANTE.search(a) for a in r.get("arquivos", [])[1:]) or bool(r.get("pagamentos_anexos"))
                datas_comp = [interp] if comp_rec else []
                for k in ("info_pagamento_data", "vinculacao_data"):
                    if g.get(k) and g.get("situacao") == "PAGO":
                        datas_comp.append(d(g[k]))
                comp = min(datas_comp) if datas_comp else None
                lim = interp + timedelta(days=2)
                if not pag:
                    res["situacao"] = "IRREGULAR"; res["pontos"].append(f"Guia {g['numero']} vinculada, sem informação de pagamento: conferir.")
                elif d(pag) > lim:
                    res["situacao"] = "IRREGULAR"; res["pontos"].append(f"Pagamento em {pag}, após as 48 h da interposição ({br(interp)}).")
                elif comp is None or comp > lim:
                    res["situacao"] = "IRREGULAR"; res["pontos"].append("Comprovante não juntado em até 48 h da interposição.")
                else:
                    res["situacao"] = "REGULAR"
                    if comp == lim or d(pag) == lim:
                        res["pontos"].append("Pagamento/comprovação no 2º dia após a interposição: conferir hora a hora (48 h corridas).")
                if comp_rec:
                    res["comprovacao"] = f"comprovante juntado com o recurso (mov. {rc['seq']}, {r['data']})"
                elif comp:
                    res["comprovacao"] = f"informação de pagamento no PROJUDI em {br(comp)}"
                if g.get("vinculado_por") and "SISTEMA" not in g["vinculado_por"].upper():
                    res["pontos"].append(f"Guia vinculada em {g['vinculacao_data']} por {g['vinculado_por']} (mov. {g['vinculacao_seq']}), após o recurso.")
                vr, vg = valor(g.get("valor_recolhido", "")), valor(g.get("valor_guia", ""))
                if vr and vg and vr + 0.004 < vg:
                    res["situacao"] = "IRREGULAR"; res["pontos"].append(f"Recolhido R$ {g['valor_recolhido']}, menor que a guia (R$ {g['valor_guia']}). FONAJE 80: sem complementação.")
                res["pontos"].append(f"Conferir se a guia (R$ {res['valor_guia'] or res['valor']}) inclui as custas de 1º grau (art. 54, p. ún., Lei 9.099/95).")
        saida.append(res)
    print(json.dumps(saida, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
