#!/usr/bin/env python3
"""Roda o pipeline nos dossiês de teste e compara com o gabarito.

Uso: run_tests.py PASTA_DOS_DOSSIES [--esperado GABARITO.json] [--prazo CAMINHO/prazo.py] [--recortar]

Gabarito: por padrão tests/esperado.json; o formato está em tests/esperado.exemplo.json.
Os dossiês (texto ou PDF) se chamam pelo nº do processo: 0001234-56.2026.8.16.0048.txt|.pdf
--recortar  (só dossiês .txt) repete cada caso com o dossiê cortado, para conferir que o resultado não muda:
            a partir da sentença com a capa; sem a capa; pela opção --a-partir-do-mov; e, havendo embargos,
            a partir da decisão dos embargos (a certidão deve mandar conferir a sentença) e começando DEPOIS da
            sentença (a certidão deve pedir a data e o mov. da sentença e manter as datas da contagem).
Dossiês e gabarito real têm dados pessoais: ficam na máquina da Secretaria, nunca no repositório."""
import json, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(AQUI, "..", "skills", "certidao-preparo", "scripts", "certidao.py")
args = sys.argv[1:]


def opcao(nome, valor=True):
    if nome in args:
        i = args.index(nome)
        if not valor:
            del args[i]; return True
        v = args[i + 1]; del args[i:i + 2]; return v


gab = opcao("--esperado") or os.path.join(AQUI, "esperado.json")
prazo = opcao("--prazo")
recortar = opcao("--recortar", valor=False)
if not args:
    print(__doc__); sys.exit(2)
if not os.path.exists(gab):
    sys.exit(f"Gabarito não encontrado: {gab}\nCrie-o no formato de tests/esperado.exemplo.json ou use --esperado CAMINHO.")
extra = ["--prazo", prazo] if prazo else []
esp = {k: v for k, v in json.load(open(gab, encoding="utf-8")).items() if not k.startswith("_")}
pasta = args[0]
tmp = tempfile.mkdtemp()
BLOCO = re.compile(r"\n(?=Data: \d{2}/\d{2}/\d{4}\nMovimenta|PROJUDI\nCausa: Erro)")


def roda(arq, *mais):
    r = subprocess.run([sys.executable, "-I", CERT, arq, "--json", *extra, *mais], capture_output=True, text=True)
    if r.returncode:
        return {"erro": (r.stderr or r.stdout).strip()[-300:]}
    return json.loads(r.stdout)


def compara(rotulo, proc, out, lista, ignora=()):
    if "erro" in out:
        print(f"FALHA {proc} [{rotulo}] {out['erro']}"); return 1
    got = {c["seq"]: c for c in out["certidoes"] if not c.get("aditamento_de")}
    falhas = 0
    for e in lista:
        c = got.get(e["seq"], {}); it = c.get("intimacao", {}); pr = c.get("preparo", {})
        real = {"seq": e["seq"], "recorrente": c.get("recorrente"), "modelo": c.get("modelo"),
                "intimacao": f"DJEN {it['disponibilizacao']} → {it['publicacao']}" if it.get("tipo") == "djen" else it.get("data"),
                "dia1": c.get("dia1"), "vencimento": c.get("vencimento"), "tempestivo": c.get("tempestivo"),
                "situacao": pr.get("situacao"), "guia": pr.get("guia"), "data_pagamento": pr.get("data_pagamento"), "valor": pr.get("valor")}
        dif = {k: (v, real[k]) for k, v in e.items() if k not in ignora and real.get(k) != v}
        falhas += bool(dif)
        nota = f" (recorrente lido: {real['recorrente']})" if "recorrente" in ignora else ""
        print(("OK  " if not dif else "FALHA ") + f"{proc} [{rotulo}] mov. {e['seq']} {e['recorrente'][:28]}{nota}"
              + ("" if not dif else f"  esperado→obtido: {dif}"))
    return falhas


falhas = 0
for proc, lista in esp.items():
    arq = next((os.path.join(pasta, proc + e) for e in (".txt", ".pdf") if os.path.exists(os.path.join(pasta, proc + e))), None)
    if not arq:
        print(f"-- {proc}: dossiê não encontrado, pulado"); continue
    out = roda(arq)
    falhas += compara("completo", proc, out, lista)
    if not recortar or not arq.endswith(".txt") or "erro" in out or not out.get("sentenca"):
        continue
    txt = open(arq, encoding="utf-8", errors="replace").read()
    s = out["sentenca"]["seq"]
    i = txt.find(f"Ref. mov. {s}.0")
    ini = txt.rfind("\nData: ", 0, i)          # página do movimento da sentença
    depois = BLOCO.search(txt, i).start()       # 1º movimento depois da sentença
    capa = txt[: txt.find("\nData: ")]
    for rot, conteudo, ign in (("a partir da sentença", capa + txt[ini:], ()),
                               ("sem a capa", txt[ini:], ("recorrente",))):
        f = os.path.join(tmp, f"{proc}.{len(rot)}.txt"); open(f, "w", encoding="utf-8").write(conteudo)
        falhas += compara(rot, proc, roda(f), lista, ign)
    falhas += compara(f"--a-partir-do-mov {s}", proc, roda(arq, "--a-partir-do-mov", str(s)), lista)
    if out.get("decisao_embargos"):
        d = out["decisao_embargos"]["seq"]
        o3 = roda(arq, "--a-partir-do-mov", str(d))
        falhas += compara(f"--a-partir-do-mov {d} (decisão dos embargos)", proc, o3, [e for e in lista if e["seq"] > d])
        avisa = "erro" not in o3 and all(any("é mesmo a sentença" in x for x in c.get("confirmar", [])) for c in o3["certidoes"] if not c.get("aditamento_de"))
        falhas += not avisa
        print(("OK  " if avisa else "FALHA ") + f"{proc} [--a-partir-do-mov {d}] a certidão manda conferir se o mov. {d} é a sentença")
        f = os.path.join(tmp, f"{proc}.depois.txt"); open(f, "w", encoding="utf-8").write(capa + txt[depois:])
        o2 = roda(f)
        falhas += compara("depois da sentença", proc, o2, lista)
        pede = "erro" not in o2 and o2.get("sentenca") is None and all(
            any("depois da sentença" in x for x in c.get("confirmar", [])) and "[Data da Sentença]" in c.get("certidao", "")
            for c in o2["certidoes"] if not c.get("aditamento_de"))
        falhas += not pede
        print(("OK  " if pede else "FALHA ") + f"{proc} [depois da sentença] a certidão pede a data e o mov. da sentença")
print(f"\n{'Tudo certo' if not falhas else str(falhas) + ' falha(s)'}")
sys.exit(1 if falhas else 0)
