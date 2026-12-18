---
name: certidao-preparo
description: Lavra a certidão de tempestividade e preparo do Recurso Inominado (JEC Assis Chateaubriand/TJPR, PROJUDI) a partir do dossiê do processo (PDF ou texto colado), nos Modelos A, B ou C. Acionar quando o usuário colar ou anexar um dossiê com recurso inominado, ou pedir "certidão de preparo", "certifique o preparo", "tempestividade do recurso". Orquestra as skills linha-tempo-recursal, identifica-recorrente, prazo-juizado-tjpr e verifica-preparo, e entrega o texto só no chat.
---

# Certidão de preparo — entrada

Entrega **só o texto** da certidão no chat (nunca lança no PROJUDI). Uma certidão por recorrente.

## Como rodar

```bash
python3 -I scripts/certidao.py DOSSIE.pdf            # ou .txt com o texto colado
python3 -I scripts/certidao.py DOSSIE.txt --json     # tudo estruturado, para conferir etapa a etapa
python3 -I scripts/certidao.py DOSSIE.pdf --a-partir-do-mov 38   # lê só da movimentação 38 (a sentença) em diante
python3 -I scripts/certidao.py DOSSIE.pdf --leituras TABELA.txt   # + a tabela de intimações colada (pode repetir)
```
Texto colado no chat: salve-o num .txt no scratchpad e passe o caminho. Prefira o PDF anexado: o texto colado de um
dossiê inteiro ocupa muito espaço na conversa.

**Tabela de intimações colada.** Quando o usuário colar, junto com o PDF, a tabela do **+** da intimação (Nome,
Prazo, Urgente, Pessoal, Online, Data de Leitura, Data de Cumprimento, Data Decurso, Data de Renúncia de Prazo,
Status, Leitor) — ou a lista de movimentações copiada da tela com os + abertos —, salve o trecho num .txt numa
pasta própria do scratchpad e passe com `--leituras`. Serve
para o caso mais comum de erro: o PDF não traz a tabela ("Erro ao adicionar documento") e a leitura ficaria pela
ciência tácita. Aceita a cópia do navegador (colunas com tabulação) e a do PDF (células quebradas em linhas), com
ou sem a linha do movimento ("Referente ao evento (seq. N)… expedição seq. N"), com "Polo Ativo/Passivo" ou
"Promovente/Promovido", com a "Data de veiculação no DJEN" na coluna Online e a "(Leitura automática em…)" no Leitor
(a nota da certidão explica quando a leitura automática caiu em dia não útil). Se ela não for colada e a tabela
faltar no PDF, peça ao usuário só essa tabela (do + da EXPEDIÇÃO ou da CONFIRMADA da decisão que abre o prazo),
não o dossiê inteiro.

Contagem: o plugin traz uma cópia da **prazo-juizado-tjpr** em `calendario/` (mesma regra e mesmo calendário do
TJPR, com 16/07, 20/08 e 18/12/2026). Se houver uma prazo-juizado-tjpr instalada, compatível e com calendário
mais completo, ela é usada. Para forçar uma: `--prazo CAMINHO/prazo.py`. Ao atualizar o calendário, atualize
também `calendario/references/feriados_tjpr.json`.

## Etapas (cada uma é uma skill e pode ser rodada sozinha)

| # | Skill | Saída que você confere |
|---|---|---|
| 1 | linha-tempo-recursal | sentença, embargos, decisão dos embargos (= ato-base), intimações do ato-base, recursos, guias |
| 2 | identifica-recorrente | a parte de cada recurso e a fonte (petição > advogado) |
| 3 | prazo-juizado-tjpr | intimação do recorrente → Começo → Dia 1 → Dia 10 |
| 4 | verifica-preparo | Modelo A/B/C, guia, data do pagamento, valor, 48 h |
| 5 | (este script) | texto do modelo de `references/modelos.md`, sem mudar nenhuma palavra fixa |

## Intimação do recorrente (etapa 3)

1. **Data de Leitura** na tabela da intimação do ato-base (inclui leitura automática). mov. seq. = a CONFIRMADA/LEITURA
   (a mesma tabela aparece no + da expedição e no + da confirmação; cita-se a confirmação).
   - **Tabela do PDF** primeiro. Se a colada der outra data, vale a do PDF e vai para CONFIRMAR.
   - **Tabela colada** (`--leituras`) quando o PDF não a tem. Só entra a da intimação do ato-base: a que se refere a
     outro evento (seq. N ≠ ato-base) ou tem leitura anterior à decisão é descartada com aviso; se o texto trouxer
     várias tabelas, fica a do ato-base. A leitura do recorrente precisa cair entre a expedição e a ciência tácita
     dela (intimação pelo portal); fora disso, não é usada e vai para CONFIRMAR. A certidão cita a CONFIRMADA da
     expedição. Se o PROJUDI lançou o "DECORRIDO PRAZO" do recorrente, confere a leitura por ele (item 2).
   - Linha do recorrente sem Data de Leitura ("AGUARDANDO LEITURA") ou ausente: segue para o item 2, com nota.
2. **Tabela não exportada** ("Erro ao adicionar documento"): ciência tácita = expedição + 10 dias corridos; se cair
   em dia não útil, o 1º dia útil seguinte (art. 5º, §§ 2º e 3º, Lei 11.419/06). Sempre vai para **CONFIRMAR**, com:
   - **conferência pelo decurso**: o "DECORRIDO PRAZO DE [recorrente]" sai no dia seguinte ao fim do prazo contado
     pelo PROJUDI (Dia 1 = 1º dia útil após a ciência). Se bate com a ciência tácita, diz isso (e quando sairia se a
     leitura fosse na data da confirmação); se não bate, **ATENÇÃO** com a ciência que corresponde ao decurso;
   - **confirmação anterior à data tácita, sem decurso do recorrente**: a confirmação pode ser de outra parte; se uma
     leitura nessa data mudar o resultado, sai "o RESULTADO MUDA" com o termo final alternativo.
3. **Recorrente fora da intimação pelo portal**: DJEN (Tema 1.180/STJ) — publicação = 1º dia útil após a
   disponibilização; usa a linha "deu-se pela publicação… no DJEN".
4. Embargos julgados: conta da intimação da decisão dos embargos (art. 50). Embargos pendentes: não há contagem.

## Dossiê parcial (a partir de uma movimentação)

O dossiê pode começar numa movimentação — gerado assim no PROJUDI, ou cortado com `--a-partir-do-mov N`.
**Comece pela sentença**, nunca pela decisão dos embargos: o que vem antes do início não é lido.

| O dossiê começa… | O que o script faz |
|---|---|
| sem a capa do processo | partes tiradas das tabelas de intimação e do "DECORRIDO PRAZO DE…"; recorrente pelo nome da petição vai para CONFIRMAR |
| na sentença | CONFIRMAR: "confira se o mov. N é mesmo a sentença e se não houve embargos antes do início do dossiê" |
| na decisão dos embargos | não há como saber pelo PROJUDI (a homologação é igual à da sentença): mesmo aviso; se a petição do recurso falar em embargos já julgados, sai um aviso **Atenção** com o trecho |
| depois da sentença (há embargos ou "CONCLUSOS… EMBARGOS" antes do 1º ato) | o ato é tomado como decisão dos embargos; a linha da sentença fica com `[Data da Sentença]`/`[N]` e CONFIRMAR pede a data e o mov. da sentença |
| depois de um recurso | o recurso não aparece; se a parte aditou o recurso dentro do dossiê, sai **SEM CERTIDÃO** para ela, pedindo o dossiê a partir da sentença |

Nesses casos, a certidão só vale depois de respondido o CONFIRMAR.

## Como entregar

1. Rode o script. Leia os blocos **CONFIRMAR ANTES DE ASSINAR** — são deduções. Se o usuário puder conferir
   (Data de Leitura no "+", recorrente), pergunte antes de dar a certidão por final.
2. Copie a certidão como saiu, sem reescrever. Não sobra colchete.
3. Liste os **pontos de atenção** em poucas linhas, os que mudam o resultado primeiro.
4. Se algo parecer errado, rode a etapa isolada (seção acima) para achar qual errou; não corrija o texto à mão
   sem dizer o que mudou e por quê.
5. Ao final, a skill **revisa-certidao-preparo** pode conferir o texto.

## Testes

`tests/test_tabela_colada.py` testa a tabela colada (leitura nos dois formatos, descarte da tabela errada, leitura
fora do período, contagem) só com dados fictícios: roda em qualquer máquina.

`tests/run_tests.py PASTA_DOS_DOSSIES [--esperado GABARITO.json] [--recortar]` roda o pipeline nos dossiês e compara
com o gabarito (formato em `tests/esperado.exemplo.json`). Com `--recortar`, repete cada caso com o dossiê cortado
(a partir da sentença, sem a capa, pela opção `--a-partir-do-mov`, a partir da decisão dos embargos e depois da
sentença) e confere que as datas e o preparo não mudam. Dossiês e gabarito real têm dados pessoais e ficam fora do
repositório, na máquina da Secretaria. Rodar depois de qualquer mudança nas regras.
