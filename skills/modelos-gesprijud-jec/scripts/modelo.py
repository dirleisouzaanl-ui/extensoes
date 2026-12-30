#!/usr/bin/env python3
"""Mostra o texto integral de um ou mais modelos GESPRIJUD do Juizado Especial Cível.

Uso:
  python3 scripts/modelo.py 07.214            # um modelo pelo código
  python3 scripts/modelo.py 02.226 09.235     # vários
  python3 scripts/modelo.py --busca "rosto dos autos"   # lista os modelos cujo título ou texto contém a expressão
  python3 scripts/modelo.py --lista 08        # títulos de uma categoria

O texto vem dos arquivos de consulta do GESPRIJUD (coleta em 30/12/2026); a versão
vigente é sempre a do modelo de mesmo nome no PROJUDI.
"""
import glob
import os
import re
import sys
import unicodedata

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "modelos")


def secoes():
    for caminho in sorted(glob.glob(os.path.join(BASE, "*.md"))):
        texto = open(caminho, encoding="utf-8").read()
        for bloco in re.split(r"\n---\n\n(?=## )", texto)[1:]:
            titulo = bloco.split("\n", 1)[0][3:].strip()
            m = re.match(r"(\d\d\.\d{3}(?:\.\d{3})?)\s+(.*)", titulo)
            codigo = m.group(1) if m else ""
            yield codigo, titulo, bloco.rstrip(), os.path.basename(caminho)


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def main(args):
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    todas = list(secoes())
    if args[0] == "--busca":
        alvo = sem_acento(" ".join(args[1:]))
        achou = [(c, t, a) for c, t, b, a in todas if alvo in sem_acento(b)]
        for c, t, a in achou:
            print(f"{t}   [{a}]")
        print(f"\n{len(achou)} modelo(s) com a expressão.")
        return 0
    if args[0] == "--lista":
        pref = args[1] if len(args) > 1 else ""
        for c, t, b, a in todas:
            if a.startswith(pref):
                print(t)
        return 0
    falhou = 0
    for cod in args:
        cod = cod.strip().rstrip(".")
        hits = [b for c, t, b, a in todas if c == cod]
        if not hits:  # aceita código sem a variação (ex.: 02.202 -> 02.202.001 e .002)
            hits = [b for c, t, b, a in todas if c.startswith(cod + ".")]
        if not hits:
            print(f"Código {cod} não encontrado no quadro do Juizado Especial Cível "
                  f"(pode ser 'Modelo indisponível', de outra competência ou posterior à coleta).")
            falhou = 1
        for b in hits:
            print(b + "\n")
    return falhou


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
