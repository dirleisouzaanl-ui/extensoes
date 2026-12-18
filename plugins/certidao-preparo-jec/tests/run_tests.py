#!/usr/bin/env python3
"""Roda o pipeline nos dossiês de teste e compara com o gabarito.

Uso: run_tests.py PASTA_DOS_DOSSIES [--esperado GABARITO.json] [--prazo CAMINHO/prazo.py]

Gabarito: por padrão tests/esperado.json; o formato está em tests/esperado.exemplo.json.
Os dossiês (texto ou PDF) se chamam pelo nº do processo: 0001234-56.2026.8.16.0048.txt|.pdf
Dossiês e gabarito real têm dados pessoais: ficam na máquina da Secretaria, nunca no repositório."""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(AQUI, "..", "skills", "certidao-preparo", "scripts", "certidao.py")
args = sys.argv[1:]


def opcao(nome):
    if nome in args:
        i = args.index(nome); v = args[i + 1]; del args[i:i + 2]; return v


gab = opcao("--esperado") or os.path.join(AQUI, "esperado.json")
prazo = opcao("--prazo")
if not args:
    print(__doc__); sys.exit(2)
if not os.path.exists(gab):
    sys.exit(f"Gabarito não encontrado: {gab}\nCrie-o no formato de tests/esperado.exemplo.json ou use --esperado CAMINHO.")
extra = ["--prazo", prazo] if prazo else []
esp = {k: v for k, v in json.load(open(gab, encoding="utf-8")).items() if not k.startswith("_")}
pasta = args[0]
falhas = 0
for proc, lista in esp.items():
    arq = next((os.path.join(pasta, proc + e) for e in (".txt", ".pdf") if os.path.exists(os.path.join(pasta, proc + e))), None)
    if not arq:
        print(f"-- {proc}: dossiê não encontrado, pulado"); continue
    out = json.loads(subprocess.run([sys.executable, "-I", CERT, arq, "--json", *extra], capture_output=True, text=True, check=True).stdout)
    got = {c["seq"]: c for c in out["certidoes"] if not c.get("aditamento_de")}
    for e in lista:
        c = got.get(e["seq"], {}); it = c.get("intimacao", {}); pr = c.get("preparo", {})
        real = {"seq": e["seq"], "recorrente": c.get("recorrente"), "modelo": c.get("modelo"),
                "intimacao": f"DJEN {it['disponibilizacao']} → {it['publicacao']}" if it.get("tipo") == "djen" else it.get("data"),
                "dia1": c.get("dia1"), "vencimento": c.get("vencimento"), "tempestivo": c.get("tempestivo"),
                "situacao": pr.get("situacao"), "guia": pr.get("guia"), "data_pagamento": pr.get("data_pagamento"), "valor": pr.get("valor")}
        dif = {k: (v, real[k]) for k, v in e.items() if real.get(k) != v}
        falhas += bool(dif)
        print(("OK  " if not dif else "FALHA ") + f"{proc} mov. {e['seq']} {e['recorrente'][:30]}" + ("" if not dif else f"  esperado→obtido: {dif}"))
print(f"\n{'Tudo certo' if not falhas else str(falhas) + ' falha(s)'}")
sys.exit(1 if falhas else 0)
