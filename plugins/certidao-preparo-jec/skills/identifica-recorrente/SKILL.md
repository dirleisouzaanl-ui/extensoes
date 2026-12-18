---
name: identifica-recorrente
description: Identifica a parte recorrente de cada JUNTADA DE PETIÇÃO DE INTERPOSIÇÃO DE RECURSO no PROJUDI (TJPR) — pela qualificação na petição ("X, já qualificada…, vem… interpor"), pelo rótulo "Recorrente:" e, só como indício, pelo advogado que juntou. Etapa 2 da certidao-preparo.
---

# Identifica o recorrente

```bash
python3 -I ../linha-tempo-recursal/scripts/linha_tempo.py DOSSIE > lt.json
python3 -I scripts/recorrente.py lt.json
```

## Ordem de prova

1. **Rótulo** "Recorrente: X  Recorrido: Y" no topo da petição (só a peça principal, N.1: a guia anexa também tem
   "Recorrente"; rótulo com letras espaçadas, "A C M E…", é ignorado).
2. **Qualificação**: a parte nomeada entre o nº do processo e o "vem… interpor/oferecer/apresentar" (ou "já
   qualificada"). Casa com o cadastro pelo nome completo ou pela maioria das palavras fortes.
   **CPF/CNPJ**: se o nome escrito só casa em parte (empresa que mudou de nome) e o CNPJ dos anexos do recurso
   (comprovante, guia) é o de uma parte do cadastro, vale essa parte, com `nome_na_peticao`.
3. **Advogado que juntou** (campo "Por:") → a parte que ele representa no cadastro. **Só indício**: a parte pode
   ter vários advogados e o advogado pode representar mais de uma parte. Sai sempre com `confirmar`.

Sem a capa do processo (dossiê parcial), o cadastro vem das tabelas de intimação. Se o nome da petição não casar com
nenhuma parte, ele é usado como recorrente e vai para `confirmar`.

Nunca deduzir o recorrente por quem perdeu a ação, pela posição de autor/réu ou pelo "Leitor" da intimação.

## Saída

`recorrente` (nome do cadastro), `fonte`, `nome_na_peticao` (quando difere do cadastro — ex.: petição de
"NU PAGAMENTOS S.A." com a parte cadastrada como "NU HOLDINGS LTD."), `alerta` e `confirmar`.
Duas petições da mesma parte = recurso + aditamento (a certidão é uma só).
