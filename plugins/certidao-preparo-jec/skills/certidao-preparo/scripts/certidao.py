#!/usr/bin/env python3
"""Certidão de preparo do Recurso Inominado — JEC Assis Chateaubriand/TJPR. Orquestra as etapas:

  1 linha-tempo-recursal  → sentença, embargos, decisão dos embargos, intimações, recursos, guias
  2 identifica-recorrente → parte de cada recurso (petição > intimação cumprida > advogado)
  3 intimação do recorrente (Data de Leitura | ciência tácita | DJEN) + contagem (prazo-juizado-tjpr)
  4 verifica-preparo      → Modelo A/B/C, guia, 48 h
  5 redige o texto do modelo (references/modelos.md), sem alterar nenhuma palavra fixa

Uso:  certidao.py DOSSIE.(pdf|txt) [--a-partir-do-mov N] [--leituras TABELA.txt]... [--json] [--prazo CAMINHO/prazo.py]
      --a-partir-do-mov N  lê só da movimentação N em diante (o ideal: N = a sentença). Dossiê gerado no PROJUDI
                           já a partir de uma movimentação também é aceito, sem essa opção.
      --leituras ARQ       tabela de intimações colada do PROJUDI (o + da EXPEDIÇÃO/CONFIRMADA da decisão que abre o
                           prazo), salva em .txt. Vale quando o PDF traz "Erro ao adicionar documento" no lugar dela.
Saída: uma certidão por recorrente + "CONFIRMAR" (o que foi deduzido) + pontos de atenção.
"""
import argparse, glob, importlib.util, json, os, re, subprocess, sys, tempfile, unicodedata
from datetime import date, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
SK = os.path.normpath(os.path.join(AQUI, "..", ".."))
PY = sys.executable


def etapa(script, *args):
    r = subprocess.run([PY, "-I", os.path.join(SK, script), *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Falha em {script}:\n{r.stderr}")
    return json.loads(r.stdout)


def acha_prazo(explicito=None):
    cands = [explicito, os.environ.get("PRAZO_TJPR"), os.path.join(AQUI, "..", "calendario", "scripts", "prazo.py")]
    for raiz in [os.path.join(SK, ".."), os.path.expanduser("~/.claude"), os.getcwd()]:
        cands += glob.glob(os.path.join(raiz, "**", "prazo-juizado-tjpr", "scripts", "prazo.py"), recursive=True)
    def carrega(c):
        try:
            spec = importlib.util.spec_from_file_location("prazo", c); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            return mod if all(hasattr(mod, f) for f in ("calcular", "util", "prox_util", "parse")) else None
        except Exception:
            return None
    if explicito:
        mod = carrega(explicito)
        if not mod: sys.exit(f"{explicito} não é um prazo.py compatível (versão antiga?).")
        return mod, explicito
    def tam(c):  # entre as versões compatíveis, a de calendário mais completo
        try: return os.path.getsize(os.path.join(os.path.dirname(c), "..", "references", "feriados_tjpr.json"))
        except OSError: return 0
    ok = sorted({c for c in cands if c and os.path.isfile(c)}, key=tam, reverse=True)
    for c in ok:
        mod = carrega(c)
        if mod:
            return mod, c
    sys.exit("Não achei um prazo.py compatível da skill prazo-juizado-tjpr (atualize-a ou use --prazo CAMINHO).")


def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z0-9 ]", " ", s).split()


def mesma(a, b):
    A, B = [w for w in norm(a) if len(w) > 2], [w for w in norm(b) if len(w) > 2]
    return bool(A) and bool(B) and (set(A) <= set(B) or set(B) <= set(A) or len(set(A) & set(B)) >= max(2, min(len(A), len(B)) - 1))


def d(s):
    a, b, c = map(int, s[:10].split("/")); return date(c, b, a)


def br(x): return x.strftime("%d/%m/%Y")


def seq_confirmacao(ints, exp_seq=None):
    """mov. seq. a citar para a leitura: a CONFIRMADA da expedição; sem ela, a própria expedição."""
    conf = [i for i in ints if "CONFIRMADA" in i["mov"] or "LEITURA" in i["mov"]]
    if exp_seq:
        c = next((i for i in conf if i.get("ref_expedicao") == exp_seq), None) or next((i for i in conf if i["seq"] > exp_seq), None)
        return c["seq"] if c else exp_seq
    if conf:
        return conf[0]["seq"]
    exp = next((i for i in ints if "EXPEDI" in i["mov"]), None)
    return exp["seq"] if exp else None


def dias_intimacao(it):
    """Prazo, em dias úteis, com que a intimação foi expedida no PROJUDI (coluna Prazo da tabela); None se não houver."""
    x = re.match(r"(\d+) dias? [úu]teis", (it.get("prazo_intimacao") or "").lower())
    return int(x.group(1)) if x else None


def nota_leitura(row, P):
    """Como a tabela colada registra a leitura: leitura automática (com a regra do dia não útil), leitor e DJEN."""
    t = ""
    if row.get("automatica"):
        a = row["automatica"]
        t = f"leitura automática em {a[:10]}" + (f" às {a[11:]}" if len(a) > 10 else "")
        if a[:10] != row["leitura"][:10]:
            t += (", dia não útil: vale o 1º dia útil seguinte, art. 5º, §§ 2º e 3º, da Lei 11.419/06" if not P.util(d(a[:10]))
                  else f", e não em {row['leitura'][:10]}: conferir")
    elif row.get("leitor") not in (None, "", "-"):
        t = f"leitor: {row['leitor']}"
    if row.get("djen"):
        t += ("; " if t else "") + f"veiculada também no DJEN em {row['djen']}"
    return f" ({t})" if t else ""


def janela_leitura(ints, P):
    """Período em que pode cair a leitura da intimação do ato-base pelo portal: da 1ª expedição
    até a ciência tácita da última (expedição + 10 dias corridos, ou o 1º dia útil seguinte)."""
    exps = sorted(d(i["data"]) for i in ints if "EXPEDI" in i["mov"])
    if not exps:
        return None
    dez = exps[-1] + timedelta(days=10)
    return exps[0], (dez if P.util(dez) else P.prox_util(dez))


def intimacao(m, nome, P):
    """Data de leitura do recorrente quanto ao ato-base. Devolve dict com tipo leitura|tacita|djen."""
    ints = m["intimacoes_ato_base"]
    usadas = m.get("leituras_coladas", [])  # só as tabelas da intimação do ato-base (as outras o linha_tempo descarta)
    coladas = [(c, row) for c in usadas for row in c["linhas"] if mesma(row["nome"], nome)]
    lidas = [(c, row) for c, row in coladas if row["leitura"] != "-"]
    jan = janela_leitura(ints, P)
    fora = [(c, row) for c, row in lidas if jan and row.get("online") != "NAO" and not jan[0] <= d(row["leitura"][:10]) <= jan[1]]
    lidas = [x for x in lidas if x not in fora]
    aviso_fora = (f"A tabela colada dá a leitura de {nome} em {', '.join(sorted({r['leitura'][:10] for _, r in fora}, key=d))}, "
                  f"fora do período da intimação da decisão (expedição em {br(jan[0])}; ciência tácita até {br(jan[1])}): "
                  f"não usei essa data; conferir se a tabela é a do + da intimação certa.") if fora else ""
    achou = [(i, row) for i in ints for row in i.get("intimacoes", [])
             if mesma(row.get("nome", ""), nome) and row.get("leitura", "-") != "-"]
    if achou:
        i, row = next((x for x in achou if "CONFIRMADA" in x[0]["mov"] or "LEITURA" in x[0]["mov"]), achou[0])
        r = {"tipo": "leitura", "data": row["leitura"][:10], "seq": i["seq"], "leitor": row.get("status_leitor", ""),
             "prazo_intimacao": row.get("prazo")}
        outra = sorted({x[1]["leitura"][:10] for x in lidas} - {r["data"]}, key=d)
        if outra:
            r.update(confirmar=True, obs=f"A tabela do PDF dá a leitura de {nome} em {r['data']}; a tabela colada, em {', '.join(outra)}. Usei a do PDF: conferir.")
        return r
    if lidas:
        c, row = min(lidas, key=lambda x: d(x[1]["leitura"][:10]))
        datas = sorted({x[1]["leitura"][:10] for x in lidas}, key=d)
        seq = seq_confirmacao(ints, c.get("exp_seq"))
        r = {"tipo": "leitura", "data": row["leitura"][:10], "seq": seq, "fonte": "tabela colada", "leitor": row.get("leitor", ""),
             "prazo_intimacao": row.get("prazo"),
             "obs": f"Data de Leitura da tabela colada: {row['leitura']}{nota_leitura(row, P)}."}
        if len(datas) > 1:
            r["confirmar"] = True
            r["obs"] += f" A tabela colada tem mais de uma leitura para {nome} ({', '.join(datas)}): usei {r['data']}; conferir."
        if seq is None:
            r["confirmar"] = True
            r["obs"] += " Não achei no dossiê o movimento da confirmação: informe o mov. seq."
        if aviso_fora:
            r["obs"] += " " + aviso_fora
        return r
    r = sem_tabela(m, nome, P)
    if aviso_fora:
        r["confirmar"] = True
        r["obs"] = (aviso_fora + " " + r.get("obs", "")).strip()
    elif coladas:
        st = coladas[0][1].get("status")
        r["obs"] = (r.get("obs", "") + f" Na tabela colada, {nome} ainda não tem Data de Leitura" + (f" ({st})." if st else ".")).strip()
    elif usadas:
        r["obs"] = (r.get("obs", "") + f" A tabela colada não tem a linha de {nome}.").strip()
    return r


def sem_tabela(m, nome, P):
    """Sem a Data de Leitura numa tabela: leitura do complemento, ciência tácita ou DJEN."""
    base = m["ato_base"]
    ints = m["intimacoes_ato_base"]
    for i in ints:
        for lc in i.get("leituras_complemento", []):
            if mesma(lc["leitor"], nome):
                return {"tipo": "leitura", "data": lc["leitura"][:10], "seq": i["seq"]}
    erros = [i for i in ints if i.get("erro_exportacao")]
    nas_tabelas = any(i.get("intimacoes") for i in ints)
    if erros:
        exp = next((i for i in erros if "EXPEDI" in i["mov"]), erros[0])
        conf = next((i for i in erros if "CONFIRMADA" in i["mov"] or "LEITURA" in i["mov"]), None)
        dez = d(exp["data"]) + timedelta(days=10)
        tac = dez if P.util(dez) else P.prox_util(dez)
        mov_dia = "" if tac == dez else f"; como não é dia útil, vale o 1º dia útil seguinte, {br(tac)}"
        r = {"tipo": "tacita", "data": br(tac), "seq": (conf or exp)["seq"], "confirmar": True,
             "expedicao": exp["data"], "confirmacao": conf["data"] if conf else None,
             "obs": f"A tabela de intimações (mov. {', '.join(str(e['seq']) for e in erros)}) não foi exportada (\"Erro ao adicionar documento\"). "
                    f"Usei a ciência tácita: expedição em {exp['data']} + 10 dias corridos = {br(dez)}{mov_dia} (art. 5º, §§ 2º e 3º, Lei 11.419/06). "
                    f"Conferir a \"Data de Leitura\" no + do mov. {(conf or exp)['seq']}."}
        if conf and d(conf["data"]) < tac:
            r["obs"] += f" A confirmação foi lançada em {conf['data']}: se houve leitura nesse dia, a data muda."
        return r
    if base.get("djen") and not any(mesma(row.get("nome", ""), nome) for i in ints for row in i.get("intimacoes", [])):
        disp = d(base["djen"]); pub = P.prox_util(disp)
        return {"tipo": "djen", "disponibilizacao": br(disp), "publicacao": br(pub), "seq": base["seq"],
                "obs": f"{nome} não consta da intimação pelo portal: vale a publicação no DJEN (Tema 1.180/STJ). Conferir se saiu em nome do advogado."}
    return {"tipo": None, "confirmar": True, "obs": "Não achei a intimação do recorrente: informar a Data de Leitura."}


def fim_sistema(P, ciencia):
    """Último dia do prazo pela contagem do PROJUDI (Dia 1 = 1º dia útil após a ciência); o decurso sai no dia seguinte."""
    return P.calcular(ciencia, 10)["vencimento"]


def confere_decurso(P, it, x, fim, interp=None, tempest=None, ini=None):
    """Confronta a ciência (tácita ou lida) com o decurso que o próprio PROJUDI lançou."""
    tac = P.parse(it["data"])
    if fim_sistema(P, tac) == fim:
        t = f"O decurso que o PROJUDI lançou em {x['data']} (mov. {x['seq']}) bate com a ciência em {it['data']}"
        if it.get("confirmacao") and P.parse(it["confirmacao"]) < tac:
            alt = fim_sistema(P, P.parse(it["confirmacao"])) + timedelta(days=1)
            t += f"; se a leitura tivesse ocorrido em {it['confirmacao']}, o decurso sairia em {br(alt)}"
        return t + "."
    ini = ini or (P.parse(it["expedicao"]) if it.get("expedicao") else tac - timedelta(days=10))
    ate = tac if it.get("tipo") == "tacita" else max(tac, ini + timedelta(days=30))
    cand = [ini + timedelta(days=k) for k in range((ate - ini).days + 1) if fim_sistema(P, ini + timedelta(days=k)) == fim]
    t = f"ATENÇÃO: o decurso que o PROJUDI lançou em {x['data']} (mov. {x['seq']}) NÃO bate com a ciência em {it['data']}"
    if cand:
        t += f": corresponde a ciência em {br(cand[0])}" + (f" (ou até {br(cand[-1])})" if len(cand) > 1 else "")
        if interp and tempest:
            alt = contar(P, {"tipo": "leitura", "data": br(cand[0])})["vencimento"]
            if (interp <= alt) != (tempest == "TEMPESTIVO"):
                t += f", com termo final em {br(alt)}, e com essa data o RESULTADO MUDA"
    return t + ". Conferir a Data de Leitura antes de assinar."


def contar(P, it):
    if it["tipo"] == "djen":
        r = P.calcular(P.parse(it["publicacao"]))
    elif it.get("data"):
        lei = P.parse(it["data"]); r = P.calcular(P.prox_util(lei), leitura=lei)
    else:
        return None
    return r


MODELOS = open(os.path.join(AQUI, "..", "references", "modelos.md"), encoding="utf-8").read()


def modelo(letra):
    t = re.search(rf"<!-- MODELO {letra} -->\n```\n(.*?)```", MODELOS, re.S).group(1)
    return t


def redige(proc, m, rc, pr, it, cont, recursos):
    L = pr["modelo"]; nome = rc["recorrente"]
    sent, dec, emb = m["sentenca"] or {}, m["decisao_embargos"], m["embargos"]
    seqs = lambda xs: " e ".join(str(x["seq"]) for x in xs) if len(xs) < 3 else ", ".join(str(x["seq"]) for x in xs[:-1]) + " e " + str(xs[-1]["seq"])
    venc = br(cont["vencimento"]); dia1 = br(cont["dia1"])
    if cont.get("retomada"):
        venc += f", observada a suspensão do recesso forense (20/12 a 20/01), com retomada em {br(cont['retomada'])}"
    interp = d(pr["interposicao"]); tempest = "TEMPESTIVO" if interp <= cont["vencimento"] else "INTEMPESTIVO"
    r = recursos[rc["seq"]]
    txt = modelo(L)
    rep = {"[Número do Processo]": proc, "[Nome do Recorrente]": nome, "[Data da Sentença]": sent.get("data", "[Data da Sentença]"),
           "[Data da decisão dos embargos]": dec["data"] if dec else "", "[Dia 1]": dia1, "[Dia 10]": venc,
           "[Data da Interposição]": pr["interposicao"], "[TEMPESTIVO/INTEMPESTIVO]": tempest,
           "[Guia FUNJUS]": pr.get("guia", ""), "[Data do Pagamento]": pr.get("data_pagamento", ""), "[Valor]": pr.get("valor", ""),
           "[REGULAR/IRREGULAR]": pr.get("situacao") or "", "[Data da Intimação]": it.get("data", ""),
           "[Data da disponibilização]": it.get("disponibilizacao", ""), "[Data da publicação]": it.get("publicacao", ""),
           "[Sentença/Decisão]": "Sentença", "[Data]": sent.get("data", "[Data]")}
    linhas = txt.split("\n"); out = []
    for ln in linhas:
        if ln.startswith("Opostos embargos") and not dec:
            continue
        if "deu-se pela publicação" in ln and it["tipo"] != "djen":
            continue
        if ("foi confirmada em" in ln or "ocorreu em" in ln) and it["tipo"] == "djen":
            continue
        # mov. seq. [N] na ordem em que aparecem
        if "[N]" in ln:
            if ln.startswith("CERTIFICO") and ("Sentença" in ln or "[Sentença" in ln) and "interpos" not in ln:
                if sent: ln = ln.replace("[N]", str(sent["seq"]), 1)
            elif ln.startswith("Opostos"):
                pe = ln.split("[N]")  # 1º [N] = embargos (podem estar fora do dossiê), 2º = decisão
                if len(pe) == 3:
                    ln = pe[0] + (seqs(emb) if emb else "[N]") + pe[1] + str(dec["seq"]) + pe[2]
            elif "intimação do" in ln.lower():
                if it.get("seq"): ln = ln.replace("[N]", str(it["seq"]), 1)
            elif "interpos" in ln:
                ln = ln.replace("[N]", str(rc["seq"]), 1)
        if "deu-se pela publicação da Sentença" in ln and dec:
            ln = ln.replace("da Sentença", "da decisão dos embargos")
        for k, v in rep.items():
            ln = ln.replace(k, v)
        out.append(ln)
    texto = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    sobra = re.findall(r"\[[^\]]+\]", texto)
    return texto, tempest, sobra


def main():
    ap = argparse.ArgumentParser(description="Certidão de preparo do Recurso Inominado (JEC Assis Chateaubriand/TJPR)")
    ap.add_argument("dossie")
    ap.add_argument("--a-partir-do-mov", type=int, dest="corte")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--prazo")
    ap.add_argument("--leituras", action="append", default=[],
                    help="tabela de intimações colada do PROJUDI (o + da EXPEDIÇÃO/CONFIRMADA da decisão), salva em .txt; pode repetir")
    a = ap.parse_args()
    P, caminho_prazo = acha_prazo(a.prazo)
    tmp = tempfile.mkdtemp()
    lt = etapa("linha-tempo-recursal/scripts/linha_tempo.py", a.dossie, *(["--a-partir-do-mov", str(a.corte)] if a.corte else []),
               *[x for arq in a.leituras for x in ("--leituras", arq)])
    json.dump(lt, open(f"{tmp}/lt.json", "w"), ensure_ascii=False)
    rcs = etapa("identifica-recorrente/scripts/recorrente.py", f"{tmp}/lt.json")
    json.dump(rcs, open(f"{tmp}/rc.json", "w"), ensure_ascii=False)
    prs = {p["seq"]: p for p in etapa("verifica-preparo/scripts/preparo.py", f"{tmp}/lt.json", f"{tmp}/rc.json")}
    m = lt["marcos"]; recursos = {r["seq"]: r for r in m["recursos"]}
    res = []
    if not m["ato_base"]:
        sys.exit("Não achei a sentença no dossiê." + (" " + " ".join(m["avisos"]) if m.get("avisos") else ""))
    if m["embargos"] and not m["decisao_embargos"]:
        print("Há embargos de declaração ainda não julgados: não há contagem do prazo recursal."); return
    for rc in rcs:
        pr = prs[rc["seq"]]
        if pr.get("aditamento_de"):
            res.append({"seq": rc["seq"], "aditamento_de": pr["aditamento_de"], "pontos": pr["pontos"]}); continue
        it = intimacao(m, rc["recorrente"] or "", P)
        cont = contar(P, it)
        item = {"seq": rc["seq"], "recorrente": rc["recorrente"], "modelo": pr["modelo"], "intimacao": it, "recorrente_info": rc,
                "preparo": pr, "confirmar": list(m.get("avisos", [])), "pontos": list(pr["pontos"])}
        if rc.get("confirmar"): item["confirmar"].append(f"Recorrente: {rc['fonte']}. {rc.get('alerta', '')}".strip())
        if rc.get("nome_na_peticao"): item["pontos"].append(f"Na petição a parte se qualifica como \"{rc['nome_na_peticao']}\"; no cadastro do PROJUDI, \"{rc['recorrente']}\". A certidão usa o cadastro; acrescente o nome da petição se preferir.")
        if it.get("confirmar"): item["confirmar"].append(it["obs"])
        elif it.get("obs"): item["pontos"].append(it["obs"])
        if cont:
            texto, tempest, sobra = redige(lt["processo"], m, rc, pr, it, cont, recursos)
            item.update(certidao=texto, tempestivo=tempest, dia1=br(cont["dia1"]), vencimento=br(cont["vencimento"]),
                        contagem=[x["texto"] + (f"  [{x['contagem']}]" if x["contagem"] else "") for x in cont["linhas"]])
            if sobra: item["confirmar"].append("Campos sem preenchimento: " + ", ".join(sobra))
            item["pontos"] += [f"Dias não úteis no prazo: {'; '.join(cont['pulados'])}."] if cont["pulados"] else []
            item["pontos"] += cont["avisos"]
            if d(pr["interposicao"]) < d(m["ato_base"]["data"]):
                item["pontos"].append(f"Recurso interposto em {pr['interposicao']}, antes da decisão que encerrou o prazo ({m['ato_base']['data']}): tempestivo mesmo antecipado (art. 218, § 4º, CPC).")
            dec = [i for i in m["intimacoes_ato_base"] if i["mov"].startswith("DECORRIDO PRAZO") and mesma(i["mov"].replace("DECORRIDO PRAZO DE", ""), rc["recorrente"] or "")]
            n_int = dias_intimacao(it)
            if n_int and n_int != 10:  # o decurso do sistema segue o prazo da intimação, não o do recurso
                item["pontos"].append(f"A intimação da decisão foi expedida no PROJUDI com prazo de {n_int} dias úteis; o do recurso "
                                      f"inominado é de 10 dias úteis (art. 42 da Lei 9.099/95), e é o que a certidão conta."
                                      + (f" O decurso lançado pelo sistema (mov. {', '.join(str(x['seq']) for x in dec)}) segue o prazo"
                                         f" da intimação e não serve de conferência." if dec else ""))
                dec = []
            for x in dec:
                fim = P.parse(x["data"]) - timedelta(days=1)
                while not P.util(fim): fim -= timedelta(days=1)
                bate = None  # decurso conferido com a leitura: vai numa frase só com a diferença de contagem
                if it.get("tipo") == "tacita" and it["obs"] in item["confirmar"]:
                    item["confirmar"][item["confirmar"].index(it["obs"])] += " " + confere_decurso(P, it, x, fim, d(pr["interposicao"]), item["tempestivo"])
                elif it.get("tipo") == "leitura":
                    nota = confere_decurso(P, it, x, fim, d(pr["interposicao"]), item["tempestivo"], ini=d(m["ato_base"]["data"]))
                    if nota.startswith("ATENÇÃO"): item["confirmar"].append(nota)
                    else: bate = nota[:-1]
                if fim != cont["vencimento"]:
                    muda = (d(pr["interposicao"]) <= fim) != (item["tempestivo"] == "TEMPESTIVO")
                    dif = f"pela contagem do sistema o prazo acabou em {br(fim)}; pela regra da certidão, em {br(cont['vencimento'])}."
                    if bate and not muda:
                        item["pontos"].append(f"{bate}: {dif} O resultado é o mesmo.")
                        bate = None
                    else:
                        item["confirmar" if muda else "pontos"].append(
                            f"O PROJUDI lançou o decurso em {x['data']} (mov. {x['seq']}): {dif}"
                            + (" O RESULTADO MUDA conforme a regra: conferir." if muda else " O resultado é o mesmo."))
                if bate: item["pontos"].append(bate + ".")
            if cont and not dec and it.get("tipo") == "tacita" and it.get("confirmacao") and it["obs"] in item["confirmar"] \
                    and d(it["confirmacao"]) < P.parse(it["data"]):
                alt = contar(P, {"tipo": "leitura", "data": it["confirmacao"]})
                novo = "TEMPESTIVO" if d(pr["interposicao"]) <= alt["vencimento"] else "INTEMPESTIVO"
                if novo != item["tempestivo"]:
                    k = item["confirmar"].index(it["obs"])
                    item["confirmar"][k] += (f" Se essa leitura for de {rc['recorrente']}, o termo final passa a {br(alt['vencimento'])} "
                                             f"e o recurso fica {novo}: o RESULTADO MUDA.")
        for e in m["embargos"]:
            item.setdefault("embargos", []).append({"seq": e["seq"], "data": e["data"], "por": e["por"]})
        res.append(item)
    out = {"processo": lt["processo"], "prazo_py": caminho_prazo,
           "recorte": lt.get("recorte"), "partes_fonte": lt.get("partes_fonte"), "avisos": m.get("avisos", []),
           "sentenca": {k: m["sentenca"][k] for k in ("seq", "data", "mov")} if m["sentenca"] else None,
           "decisao_embargos": {k: m["decisao_embargos"][k] for k in ("seq", "data", "mov")} if m["decisao_embargos"] else None,
           "certidoes": res}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1, default=str)); return
    for c in res:
        if c.get("aditamento_de"):
            if isinstance(c["aditamento_de"], int):
                print(f"\n(Mov. {c['seq']}: aditamento do recurso do mov. {c['aditamento_de']}; vai na mesma certidão.)")
            else:  # aditamento cujo recurso original ficou fora do dossiê
                print("\n" + "=" * 70 + f"\nSEM CERTIDÃO — mov. {c['seq']} (aditamento)\n" + "=" * 70)
                [print(" -", x) for x in c["pontos"]]
            continue
        print("\n" + "=" * 70 + f"\nRECORRENTE: {c['recorrente']} — Modelo {c['modelo']} — mov. {c['seq']}\n" + "=" * 70)
        print(c.get("certidao", "(sem certidão: falta a data da intimação)"))
        if c["confirmar"]: print("\nCONFIRMAR ANTES DE ASSINAR:"); [print(" -", x) for x in c["confirmar"]]
        if c["pontos"]: print("\nPontos de atenção:"); [print(" -", x) for x in c["pontos"]]


if __name__ == "__main__":
    main()
