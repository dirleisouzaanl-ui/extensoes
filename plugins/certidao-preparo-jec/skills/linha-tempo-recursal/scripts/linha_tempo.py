#!/usr/bin/env python3
"""Linha do tempo recursal — lê o dossiê do PROJUDI (texto do PDF "Navegar/Imprimir autos") e devolve JSON.

Uso:  linha_tempo.py DOSSIE.(pdf|txt) [--a-partir-do-mov N] [--leituras TABELA.txt]... [--todos]   → JSON em stdout
      --a-partir-do-mov N  usa só as movimentações de seq. N em diante (o ideal: N = a sentença)
      --leituras ARQ       tabela de intimações colada do PROJUDI (o + da EXPEDIÇÃO/CONFIRMADA da decisão); pode repetir
      --todos              inclui todos os movimentos; sem ele, só os que importam à certidão de preparo
Aceita dossiê parcial (gerado a partir de uma movimentação): sem a capa do processo, as partes vêm das
tabelas de intimação; se o dossiê começar depois da sentença, isso é detectado e avisado.

Não decide nada que dependa de leitura humana: marca "confirmar" onde a informação foi deduzida.
"""
import json, os, re, subprocess, sys, unicodedata
from datetime import date

DATA = r"\d{2}/\d{2}/\d{4}"
ATO_MERITO = re.compile(r"HOMOLOGADA A DECIS[ÃA]O DO JUIZ LEIGO|^JULGAD[AO]|EXTINT[OA]|HOMOLOGAD[AO] (A |O )?(TRANSA|ACORDO|DESIST|RECONHEC|REN[ÚU]NCIA)|RESOLVIDO O M[ÉE]RITO|SENTEN[ÇC]A")
ATO_EMBARGOS = re.compile(r"HOMOLOGADA A DECIS[ÃA]O DO JUIZ LEIGO|EMBARGOS DE DECLARA[ÇC][ÃA]O (N[ÃA]O )?(ACOLHIDOS|REJEITADOS|CONHECIDOS|PROVIDOS)|^JULGAD|ACOLHIDOS? EM PARTE|^OUTRAS DECIS")
# a petição do recurso relata embargos já opostos/julgados (só como indício; não muda a certidão)
CITA_EMBARGOS = re.compile(r"(?i)op(?:ôs|os|useram|ostos?|ostas)\s+(?:os\s+|presentes\s+)?embargos|embargos\s+de\s+declara[çc][ãa]o[^.]{0,80}?(?:foram|foi)\s+(?:parcialmente\s+)?(?:acolhid|rejeitad|julgad|conhecid|providos)|(?:ap[óo]s|julgamento|acolhimento|rejei[çc][ãa]o|decis[ãa]o)\s+(?:parcial\s+)?(?:d?os|nos)\s+embargos")
# petição que se apresenta como aditamento/ratificação de recurso já interposto (lido no início da peça N.1)
ADITAMENTO = re.compile(r"(?i)aditamento\s+(?:ao|do)\s+recurso|adita(?:-se|r)?\s+o\s+recurso|ratifica(?:r|ndo|-se)?\s+(?:os\s+termos\s+d)?o\s+recurso\s+(?:inominado\s+)?(?:anteriormente|j[áa])")
NAO_ATO = re.compile(r"^CONCLUSOS|^PROFERIDA DECIS[ÃA]O POR JUIZ LEIGO|^JUNTADA|^EXPEDI|^DECORRIDO|^CONFIRMADA|^LEITURA|^ATO ")


def texto(caminho):
    if caminho.lower().endswith(".pdf"):
        t = subprocess.run(["pdftotext", "-raw", caminho, "-"], capture_output=True, text=True).stdout
    else:
        t = open(caminho, encoding="utf-8", errors="replace").read()
    # o pdftotext marca cada página com \f (form feed) no início da linha "Data: …"; texto copiado de PDF pode trazer \r e espaço duro
    return t.replace("\r\n", "\n").replace("\r", "\n").replace("\f", "").replace("\u00a0", " ")


def partes(t):
    cab = t[: t.find("Data: ")] if "Data: " in t else t[:6000]
    out = []
    for m in re.finditer(r"Tipo: (Promovente|Promovido|Requerente|Requerido|Autor|R[ée]u|Exequente|Executado|Terceiro[^\n]*)\n([^\n]+)\n(.*?)(?=\nNome:|\n\d{2}/\d{2}/\d{4} \d{2}:\d{2}\n|\Z)", cab, re.S):
        advs = [{"oab": a, "nome": n.strip()} for a, n in re.findall(r"^(\d+[NA]-[A-Z]{2}) (.+)$", m.group(3), re.M)]
        doc = re.search(r"CPF/CNPJ:\s*(\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}|\d{3}\.\d{3}\.\d{3}-\d{2})", m.group(3))
        out.append({"tipo": m.group(1), "nome": m.group(2).strip(), "advogados": advs, "cpf_cnpj": doc.group(1) if doc else ""})
    return out


def tabela_intimacoes(bloco):
    """Linhas da tabela 'Intimações' de um movimento CONFIRMADA/LEITURA."""
    i = bloco.find("Status Leitor")
    if i < 0:
        return []
    corpo = bloco[i + len("Status Leitor"):]
    corpo = re.split(r"\nPROJUDI - Processo", corpo)[0]
    linhas, atual = [], None
    for ln in corpo.strip().split("\n"):
        if re.fullmatch(r"(Promovente|Promovido|Requerente|Requerido|Autor|R[ée]u|Terceiro.*|Advogado.*|Exequente|Executado)", ln.strip()):
            if atual: linhas.append(atual)
            atual = {"polo": ln.strip(), "txt": ""}
        elif atual is not None:
            atual["txt"] += " " + ln.strip()
    if atual: linhas.append(atual)
    out = []
    for l in linhas:
        s = l["txt"].strip()
        m = re.match(r"(.+?) (\d+ dias?(?: [úu]teis| corridos)?|\d+ de \w+ de \d{4}|-)\s+(Sim|N[ãa]o) (Sim|N[ãa]o) (Sim|N[ãa]o)\s*(.*)", s)
        if not m:
            out.append({"polo": l["polo"], "bruto": s}); continue
        resto = m.group(6)
        dj = re.match(r"Data\s+de\s+veicula[çc][ãa]o\s+no\s+DJEN:?\s*(\d{2}/\d{2}/\d{4})\s*", resto, re.I)
        if dj:
            resto = resto[dj.end():]
        toks = re.findall(rf"{DATA}(?:\s+\d{{2}}:\d{{2}}(?::\d{{2}})?)?|(?<!\S)-(?!\S)", resto)[:4]
        toks += ["-"] * (4 - len(toks))
        pos = 0
        for tk in toks:
            pos = resto.find(tk, pos) + len(tk)
        status = resto[pos:].strip()
        out.append({"polo": l["polo"], "nome": m.group(1).strip(), "prazo": m.group(2), "leitura": toks[0], "cumprimento": toks[1],
                    "decurso": toks[2], "renuncia": toks[3], "status_leitor": status, **({"djen": dj.group(1)} if dj else {})})
    return out


def sem_acento_mapa(s):
    """Texto sem acentos, em maiúsculas, e o mapa de cada posição dele para a posição no texto original."""
    out, mapa = [], []
    for i, ch in enumerate(s):
        for c in unicodedata.normalize("NFKD", ch).encode("ascii", "ignore").decode().upper():
            out.append(c); mapa.append(i)
    return "".join(out), mapa


# Tabela de intimações colada (o + da EXPEDIÇÃO/CONFIRMADA): Nome | Prazo | Urgente | Pessoal | Online | Data de Leitura |
# Data de Cumprimento | Data Decurso | Data de Renúncia de Prazo | Status | Leitor. Vem em tabulações (cópia da tela) ou
# quebrada em linhas (cópia do PDF): é lida sem acentos e com os espaços juntados. Na coluna Online pode vir
# "Data de veiculação no DJEN: dd/mm/aaaa"; no Leitor, "(Leitura automática em dd/mm/aaaa às hh:mm)".
DT_COL = r"\d{2}/\d{2}/\d{4}(?: (?:AS )?\d{2}:\d{2}(?::\d{2})?)?"
NUCLEO_COL = (r" ?(\d+ DIAS?(?: UTEIS| CORRIDOS)?|\d+ DE [A-Z]+ DE \d{4}|-) (SIM|NAO) (SIM|NAO) (SIM|NAO)"
              r"(?: DATA DE VEICULACAO NO DJEN:? (\d{2}/\d{2}/\d{4}))?"
              + "".join(rf" ({DT_COL}|-)" for _ in range(4)))
STATUS_COL = r"LIDA, PRAZO VENCIDO|LIDA, RENUNCIA DE PRAZO|LIDA, CUMPRIDA|CUMPRIDA|AGUARDANDO LEITURA|PRAZO VENCIDO|RENUNCIA DE PRAZO|CANCELADA|LIDA"
POLO_COL = r"PROMOVENTE|PROMOVIDO|REQUERENTE|REQUERIDO|AUTOR|REU|EXEQUENTE|EXECUTADO|TERCEIRO|ADVOGADO|POLO ATIVO|POLO PASSIVO"
# onde o Leitor termina: polo, cabeçalho da tabela, rótulos da lista de movimentações, rodapé, próxima movimentação
FIM_LEITOR = (rf"\b(?:{POLO_COL}|NOME PRAZO|INTIMACOES|ARQUIVOS)\b|PROJUDI - PROCESSO"
              r"|\b\d+ \d{2}/\d{2}/\d{4} \d{2}:\d{2}")
AUTOMATICA = r" ?\(? ?LEITURA AUTOMATICA EM (\d{2}/\d{2}/\d{4})(?: (?:AS )?(\d{2}:\d{2}))?\)?"


def espacos_juntados(txt):
    """Texto com cada sequência de espaços virando um só; devolve também as posições dos espaços que tinham quebra de
    linha e dos que tinham tabulação (a cópia da tela traz uma linha por parte, com as colunas em tabulações)."""
    out, quebras, tabs, pos = [], set(), set(), 0
    for x in re.finditer(r"\s+|\S+", txt):
        v = x.group()
        if v.isspace():
            if "\n" in v: quebras.add(pos)
            if "\t" in v: tabs.add(pos)
            v = " "
        out.append(v); pos += len(v)
    return "".join(out), quebras, tabs


def linhas_coladas(txt, nomes):
    """Uma linha da tabela colada por parte do cadastro: nome, prazo, leitura, cumprimento, decurso, renúncia, status,
    leitor, leitura automática e data do DJEN (quando a tabela as traz)."""
    tw, quebras, tabs = espacos_juntados(txt)
    tn, mapa = sem_acento_mapa(tw)
    norm = lambda x: re.sub(r"\s+", " ", sem_acento_mapa(x)[0]).strip()
    outros = [norm(n) for n in nomes if norm(n)]
    out, vistos = [], set()
    for nome in nomes:
        nn = norm(nome)
        if not nn:
            continue
        achou = list(re.finditer(re.escape(nn) + NUCLEO_COL, tn))
        fortes = [w for w in re.findall(r"[A-Z0-9]+", nn) if len(w) > 2 and w not in ("LTDA", "DOS", "DAS")]
        if not achou and fortes:  # nome escrito de outro jeito: todas as palavras fortes logo antes da linha
            achou = [k for k in re.finditer(NUCLEO_COL, tn)
                     if all(w in tn[max(0, k.start() - len(nn) - 60): k.start()].split() for w in fortes)]
        for k in achou:
            g = k.groups()[-9:]
            dts = [x.replace(" AS ", " ") for x in g[5:9]]
            st = re.match(rf" ?({STATUS_COL})\b", tn[k.end():k.end() + 40])
            ini = k.end() + (st.end() if st else 0)
            corte = 240
            for r in [re.search(FIM_LEITOR, tn[ini:ini + 240])] + [re.search(re.escape(o), tn[ini:ini + 240]) for o in outros]:
                if r and r.start() > 1:
                    corte = min(corte, r.start())
            if any(mapa[k.start()] <= t <= mapa[min(ini, len(mapa) - 1)] for t in tabs):  # cópia da tela: o Leitor acaba na linha
                q = [mapa[ini + j] for j in range(min(corte, len(tn) - ini)) if mapa[ini + j] in quebras]
                if q:
                    corte = min(corte, next(j for j in range(corte) if mapa[ini + j] == q[0]))
            fim = min(ini + corte, len(tn))
            auto = re.search(AUTOMATICA, tn[ini:fim])
            if auto:
                fim_nome = ini + auto.start()
                automatica = auto.group(1) + (" " + auto.group(2) if auto.group(2) else "")
            else:
                fim_nome, automatica = fim, None
            leitor = " ".join(tw[mapa[ini]:mapa[fim_nome - 1] + 1].split()[:7]) if fim_nome > ini else ""
            chave = (nome, dts[0], dts[1])
            if chave in vistos:
                continue
            vistos.add(chave)
            linha = {"nome": nome, "prazo": g[0].lower(), "pessoal": g[2], "online": g[3], "leitura": dts[0], "cumprimento": dts[1],
                     "decurso": dts[2], "renuncia": dts[3], "status": st.group(1) if st else "", "leitor": leitor}
            if automatica: linha["automatica"] = automatica
            if g[4]: linha["djen"] = g[4]
            out.append(linha)
    return out


def tabela_colada(txt, pts, mc, arquivo):
    """Lê a tabela colada e fica com a da intimação da decisão que abre o prazo (o ato-base).
    Se o texto trouxer várias tabelas, cada uma vem depois do seu "Referente ao evento (seq. N)":
    o texto é dividido nesses pontos e as tabelas de outros eventos ficam de fora."""
    nomes = [p["nome"] for p in pts]
    cortes = [x.start() for x in re.finditer(r"\(seq\.\s*\d+\)", txt, re.I)][1:]
    partes = [txt[a:b] for a, b in zip([0] + cortes, cortes + [len(txt)])]
    ab = mc.get("ato_base")
    dt = lambda x: date(int(x[6:10]), int(x[3:5]), int(x[:2]))
    cols, motivos = [], []
    for parte in partes:
        lin = linhas_coladas(parte, nomes)
        if not lin:
            continue
        tn = sem_acento_mapa(parte)[0]
        col = {"arquivo": arquivo, "linhas": lin}
        r = re.search(r"\(SEQ\.\s*(\d+)\)", tn)
        e = re.search(r"EXPEDICAO SEQ\.\s*(\d+)", tn)
        if r: col["ref_seq"] = int(r.group(1))
        if e: col["exp_seq"] = int(e.group(1))
        if ab and col.get("ref_seq") and col["ref_seq"] != ab["seq"]:
            motivos.append(f"ela se refere ao evento seq. {col['ref_seq']}, e não à decisão que abre o prazo (mov. {ab['seq']})")
        elif ab and any(x["leitura"] != "-" and dt(x["leitura"]) < dt(ab["data"]) for x in lin):
            motivos.append(f"tem leitura anterior à decisão de mov. {ab['seq']} ({ab['data']}): é de outra intimação")
        else:
            cols.append(col)
    if not cols:
        motivo = motivos[0] if motivos else ("não achei nela as linhas das partes (Nome, Prazo, Urgente, Pessoal, Online, "
                                             "Data de Leitura…); cole a tabela inteira do + da intimação")
        mc["avisos"].append(f"A tabela de leituras colada ({arquivo}) não foi usada: {motivo}.")
    return cols


def movimentos(t):
    proc = re.search(r"Processo:? (\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4})", t)
    blocos = []
    # blocos normais
    for m in re.finditer(rf"\nData: ({DATA})\nMovimenta[çc][ãa]o: (.+?)\n(.*?)PROJUDI - Processo: [\d.\-]+ - Ref\. mov\. (\d+)\.0", t, re.S):
        blocos.append({"pos": m.start(), "seq": int(m.group(4)), "data": m.group(1), "mov": m.group(2).strip(), "corpo": m.group(3)})
    # blocos com erro de exportação (sem seq)
    for m in re.finditer(rf"Causa: Erro ao adicionar documento\nMovimenta[çc][ãa]o: ({DATA}) - (.+?)\n", t):
        blocos.append({"pos": m.start(), "seq": None, "data": m.group(1), "mov": m.group(2).strip(), "corpo": "", "erro_exportacao": True})
    blocos.sort(key=lambda b: b["pos"])
    # seq dos blocos com erro: anterior + 1
    for i, b in enumerate(blocos):
        if b["seq"] is None:
            ant = next((x["seq"] for x in reversed(blocos[:i]) if x["seq"]), None)
            if ant is not None:
                b["seq"] = ant + 1
            else:  # dossiê parcial que começa num movimento com erro: conta para trás a partir do próximo seq
                j, prox = next(((j, x["seq"]) for j, x in enumerate(blocos[i:], i) if x["seq"]), (None, None))
                b["seq"] = prox - (j - i) if prox else i + 1
            b["seq_deduzido"] = True
    # textos de documentos (páginas "Ref. mov. N.k")
    out = []
    for b in blocos:
        c = b.pop("corpo"); b.pop("pos")
        # o título do movimento pode quebrar linha antes de "Complemento:"
        cont = re.match(r"(.*?)\n(?=Complemento:|Por:|Intima[çc][õo]es|Rela[çc][ãa]o)", c, re.S)
        if cont and cont.group(1).strip() and not cont.group(1).startswith(("Complemento", "Por")):
            b["mov"] += " " + cont.group(1).strip().replace("\n", " ")
        comp = re.search(r"Complemento: (.*?)\n(?=Por:)", c, re.S)
        por = re.search(r"\nPor: (.+)", "\n" + c)
        b["complemento"] = re.sub(r"\s+", " ", comp.group(1)).strip() if comp else ""
        b["por"] = por.group(1).strip() if por else ""
        b["arquivos"] = [x.strip() for x in re.findall(r"^\s*•\s*(.+)$", c, re.M)]
        it = tabela_intimacoes(c)
        if it: b["intimacoes"] = it
        r = re.search(r"\(seq\. (\d+)\)", b["complemento"])
        if r: b["ref_seq"] = int(r.group(1))
        e = re.search(r"evento de expedi[çc][ãa]o seq\. (\d+)", b["complemento"])
        if e: b["ref_expedicao"] = int(e.group(1))
        dj = re.search(rf"Veiculado no DJEN em ({DATA})", b["complemento"])
        if dj: b["djen"] = dj.group(1)
        ref = re.search(rf"Referente ao evento ([A-ZÀ-Ü0-9 ,\-/]+?) \(({DATA})\)", b["complemento"])
        if ref: b["ref_evento"] = {"mov": ref.group(1).strip(), "data": ref.group(2)}
        g = re.search(r"Guia de Recolhimento.*?N[ºo°] Documento: ([\d\-]+).*?Justi[çc]a Gratuita: (\w+).*?Valor da Guia: R\$ ([\d.,]+)(?: \((\w+)\))?(?:.*?Valor Recolhido: R\$ ([\d.,]+)(?: \((\w+)\))?)?", b["complemento"])
        if g:
            b["guia"] = {"numero": g.group(1), "justica_gratuita": g.group(2), "valor_guia": g.group(3),
                         "situacao": g.group(6) or g.group(4) or "", "valor_recolhido": g.group(5) or ""}
        pg = re.search(rf"Informa[çc][ãa]o de Pagamento.*?N[ºo°] Documento: ([\d\-]+).*?Valor da Guia: R\$ ([\d.,]+).*?Valor Recolhido: R\$ ([\d.,]+).*?Data do Pagamento:? ({DATA})(?:\s+(\d{{2}}:\d{{2}}(?::\d{{2}})?))?", b["complemento"])
        if pg:
            b["pagamento_guia"] = {"numero": pg.group(1), "valor_guia": pg.group(2), "valor_recolhido": pg.group(3),
                                   "data_pagamento": pg.group(4), "hora_pagamento": pg.group(5) or ""}
        # leitura informada no complemento (CONFIRMADA ... sem tabela)
        lc = re.findall(rf"\(Pel[oa] (.+?)\((?:Leitura autom[áa]tica em |Lid[oa] em )?({DATA})(?: às (\d{{2}}:\d{{2}}))?\)\) em ({DATA})", b["complemento"])
        if lc:
            b["leituras_complemento"] = [{"leitor": x[0].strip(), "leitura": x[1] + (" " + x[2] if x[2] else ""),
                                          "automatica": "autom" in b["complemento"].lower()} for x in lc]
        md = re.search(rf"Mandado lido\(a\) em ({DATA}).*?Parte: (.+)$", b["complemento"])
        if md:
            b["leituras_complemento"] = [{"leitor": md.group(2).strip(), "leitura": md.group(1), "mandado": True}]
        out.append(b)
    return (proc.group(1) if proc else ""), out


def textos_documento(t, seq, k="[1-9]"):
    """Texto das páginas do documento N.k (k≥1) — petição, sentença etc."""
    pags = re.split(r"\nPágina \d+\n", t)
    return "\n".join(p for p in pags if re.search(rf"Ref\. mov\. {seq}\.{k}\b", p))


PEDE_AJG = re.compile(r"(?is)(requer\w*|pleite\w*|pugna\w*|postula\w*|concess[ãa]o|deferimento|conceder|seja[mn]? (?:deferid|concedid)\w*)[^.;]{0,160}?(gratuidade|justi[çc]a gratuita|assist[êe]ncia judici[áa]ria gratuita|benef[íi]cios? da (?:justi[çc]a|assist))")


def partes_das_intimacoes(movs):
    """Partes quando a capa do processo não veio no dossiê: nomes das tabelas de intimação e dos decursos."""
    vistos = {}
    for m in movs:
        for r in m.get("intimacoes", []):
            if r.get("nome"):
                vistos.setdefault(r["nome"], {"tipo": r["polo"], "nome": r["nome"], "advogados": []})
        dp = re.match(r"DECORRIDO PRAZO DE (.+)", m["mov"])
        if dp and "JUIZ" not in dp.group(1):
            n = dp.group(1).strip(" .")
            vistos.setdefault(n, {"tipo": "", "nome": n, "advogados": []})
    return list(vistos.values())


def marcos(movs, parcial=False):
    def eh(m, rx): return bool(rx.search(m["mov"])) and not NAO_ATO.search(m["mov"])
    avisos, fora = [], False
    rec = [m for m in movs if "INTERPOSI" in m["mov"] and "RECURSO" in m["mov"]]
    sent = next((m for m in movs if eh(m, ATO_MERITO)), None)
    emb, dec = [], None
    ini = movs[0]["seq"] if movs else None
    if sent and parcial:
        # dossiê parcial: embargos contra ato de mérito ANTES do 1º ato de mérito = o dossiê começou depois da sentença
        sinais = [m for m in movs if m["seq"] < sent["seq"] and (
            ("CONCLUSOS PARA SENTEN" in m["mov"] and "EMBARGOS" in m["mov"]) or
            (m["mov"].startswith("JUNTADA") and "EMBARGOS DE DECLARA" in m["mov"]
             and ATO_MERITO.search((m.get("ref_evento") or {}).get("mov", ""))))]
        if sinais:
            fora = True
            emb = [m for m in movs if m["seq"] < sent["seq"] and m["mov"].startswith("JUNTADA") and "EMBARGOS DE DECLARA" in m["mov"]]
            dec, sent = sent, None
            avisos.append(f"O dossiê começa no mov. {ini}, depois da sentença: o mov. {dec['seq']} ({dec['data']}) foi tomado como decisão "
                          f"dos embargos. Informe a data e o mov. da sentença" + ("" if emb else " e dos embargos")
                          + ", ou gere o dossiê a partir da sentença.")
    if sent:
        emb = [m for m in movs if "EMBARGOS DE DECLARA" in m["mov"] and m["mov"].startswith("JUNTADA") and m["seq"] > sent["seq"]]
        if emb:
            dec = next((m for m in movs if m["seq"] > emb[-1]["seq"] and eh(m, ATO_EMBARGOS)), None)
        if parcial:
            avisos.append(f"Dossiê a partir do mov. {ini}: confira se o mov. {sent['seq']} ({sent['data']}, {sent['mov']}) é mesmo a sentença"
                          + ("." if emb else " e se não houve embargos de declaração antes do início do dossiê."))
    elif not fora and movs:
        avisos.append(f"O dossiê (mov. {ini} em diante) não traz a sentença: gere-o a partir da sentença.")
    base = dec or sent
    rel = lambda m: base and m["seq"] > base["seq"] and (
        m.get("ref_seq") == base["seq"] or m.get("erro_exportacao") or
        (m.get("ref_evento") or {}).get("data") == base["data"] and (m.get("ref_evento") or {}).get("mov", "")[:20] == base["mov"][:20])
    intim = [m for m in movs if rel(m) and re.search(r"EXPEDI[ÇC][ÃA]O DE INTIMA|CONFIRMADA A INTIMA|LEITURA DE INTIMA|DECORRIDO PRAZO|RENÚNCIA|Ren[úu]ncia", m["mov"] + " " + m["complemento"])]
    guias = [m for m in movs if m.get("guia") or m.get("pagamento_guia")]
    return {"sentenca": sent, "sentenca_fora_do_dossie": fora, "embargos": emb, "decisao_embargos": dec, "ato_base": base,
            "intimacoes_ato_base": intim, "recursos": rec, "guias": guias, "avisos": avisos}


def main():
    args = sys.argv[1:]
    corte = None
    if "--a-partir-do-mov" in args:
        i = args.index("--a-partir-do-mov")
        if i + 1 >= len(args) or not args[i + 1].isdigit():
            sys.exit("Informe o número da movimentação: --a-partir-do-mov N (ex.: o seq. da sentença).")
        corte = int(args[i + 1]); del args[i:i + 2]
    leituras = []
    while "--leituras" in args:
        i = args.index("--leituras")
        if i + 1 >= len(args) or args[i + 1].startswith("--"):
            sys.exit("Informe o arquivo com a tabela colada: --leituras TABELA.txt")
        leituras.append(args[i + 1]); del args[i:i + 2]
    arqs = [a for a in args if not a.startswith("--")]
    if not arqs:
        print(__doc__); sys.exit(1)
    t = "\n" + texto(arqs[0])
    proc, movs = movimentos(t)
    if corte:
        movs = [m for m in movs if m["seq"] >= corte]
    if not movs:
        sys.exit("Nenhuma movimentação reconhecida no dossiê" + (f" a partir do mov. {corte}" if corte else "") + ".")
    parcial = movs[0]["seq"] > 1
    pts, fonte = partes(t), "capa do processo"
    if not pts:
        pts, fonte = partes_das_intimacoes(movs), "tabelas de intimação (a capa do processo não veio no dossiê)"
    res = {"processo": proc, "recorte": {"inicio": movs[0]["seq"], "fim": movs[-1]["seq"], "parcial": parcial},
           "partes": pts, "partes_fonte": fonte, "marcos": marcos(movs, parcial)}
    for r in res["marcos"]["recursos"]:
        doc = textos_documento(t, r["seq"])
        r["texto_peticao"] = doc[:20000]
        r["pagamentos_anexos"] = [{"data": d, "trecho": re.sub(r"\s+", " ", doc[max(0, k.start() - 80): k.end() + 40])}
                                  for k in re.finditer(r"(?i)(?:data d[oe] pagamento|pago em|pagamento (?:realizado|efetuado) em|data da (?:transa[çc][ãa]o|opera[çc][ãa]o)|data do d[ée]bito|debitado em)\s*:?\s*(\d{2}/\d{2}/\d{4}(?:\s*(?:-|às)?\s*\d{2}:\d{2}(?::\d{2})?)?)", doc)
                                  for d in [k.group(1)]]
        r["guias_citadas"] = sorted(set(re.findall(r"\b0*(\d{8}-\d)\b", doc)))
        r["cpf_cnpj_citados"] = sorted(set(re.findall(r"\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}|\d{3}\.\d{3}\.\d{3}-\d{2}", doc)))
        pet = textos_documento(t, r["seq"], "1")
        r["pede_gratuidade"] = [re.sub(r"\s+", " ", pet[max(0, k.start() - 60): k.end() + 60]) for k in PEDE_AJG.finditer(pet)][:3]
        r["aditamento"] = bool(ADITAMENTO.search(re.sub(r"\s+", " ", pet[:4000])))
    mc = res["marcos"]
    if parcial and mc["sentenca"] and not mc["embargos"]:
        for r in mc["recursos"]:
            pet = re.sub(r"\s+", " ", textos_documento(t, r["seq"], "1"))
            k = CITA_EMBARGOS.search(pet)
            if not k:
                continue
            mc["avisos"].append(f"Atenção: a petição do recurso (mov. {r['seq']}) fala em embargos de declaração (\"…{pet[max(0, k.start() - 50): k.end() + 40].strip()}…\"). "
                                f"O mov. {mc['sentenca']['seq']} pode ser a decisão dos embargos, e não a sentença: confira antes de assinar.")
            break
    for arq in leituras:
        mc.setdefault("leituras_coladas", []).extend(tabela_colada(texto(arq), pts, mc, os.path.basename(arq)))
    if "--todos" in sys.argv:
        res["movimentos"] = movs
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
