# certidao-preparo-jec

Plugin com skills do Claude que lavram a certidão de tempestividade e preparo do Recurso Inominado no
Juizado Especial Cível de Assis Chateaubriand (PROJUDI/TJPR), nos Modelos A, B e C, em etapas que podem
ser conferidas uma a uma.

| Skill | Faz |
|---|---|
| `certidao-preparo` | Entrada: recebe o dossiê, chama as etapas em ordem e entrega a certidão, o que deve ser confirmado e os pontos de atenção |
| `linha-tempo-recursal` | Sentença, embargos e sua decisão, intimações com Data de Leitura, DJEN, recursos e guias |
| `identifica-recorrente` | A parte de cada recurso, pela petição (rótulo ou qualificação antes de "vem… interpor") |
| `verifica-preparo` | Modelo A/B/C, guia, data do pagamento, valor e prazo de 48 h |

A contagem em dias úteis usa a regra e o calendário da skill `prazo-juizado-tjpr`, com uma cópia embutida em
`skills/certidao-preparo/calendario/`.

## Instalar

Instale `plugins/certidao-preparo-jec-1.2.1.zip` como os plugins anteriores.

## O que enviar

1. O **PDF do processo gerado a partir da sentença**.
2. Se a tabela da intimação não veio no PDF ("Erro ao adicionar documento"), **cole junto a tabela do +** da
   EXPEDIÇÃO ou da CONFIRMADA da decisão que abre o prazo (a sentença ou, havendo embargos, a decisão deles). Pode
   copiar do navegador ou do PDF, ou copiar a lista de movimentações da tela com os + abertos: o plugin fica com a
   tabela da decisão certa. Com ela, a certidão usa a Data de Leitura real, e não a ciência tácita.

## Dossiê parcial

O dossiê pode começar numa movimentação (gerado assim no PROJUDI, ou cortado com `--a-partir-do-mov N`). Comece pela
**sentença**. Se o dossiê começar depois dela, ou sem a capa, a certidão sai com o que falta marcado em
**CONFIRMAR ANTES DE ASSINAR** (detalhes em `skills/certidao-preparo/SKILL.md`).

## Testes

```
python3 tests/run_tests.py PASTA_DOS_DOSSIES --esperado PASTA_DOS_DOSSIES/esperado.json [--recortar]
```

`--recortar` repete cada caso com o dossiê cortado de várias formas e confere que o resultado não muda.

```
python3 tests/test_tabela_colada.py
```

Testa a tabela de intimações colada só com dados fictícios.

Os dossiês e o gabarito real têm dados pessoais e não entram no repositório. O formato do gabarito está em
`tests/esperado.exemplo.json`.
